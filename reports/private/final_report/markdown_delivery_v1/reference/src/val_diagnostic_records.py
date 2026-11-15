"""逐圖診斷紀錄；只做座標與匹配，不建立模型、不更新權重。"""


def match_records(predictions, truths):
    """沿用既有矩陣的信心／IoU與一對一排序規則，另回傳可追溯索引。"""
    import numpy as np
    import torch
    from utils.general import box_iou

    selected = torch.where(predictions[:, 4] > .25)[0]
    detections = predictions[selected]
    iou = box_iou(truths[:, 1:], detections[:, :4])
    x = torch.where(iou > .45)
    if x[0].shape[0]:
        matches = torch.cat((torch.stack(x, 1), iou[x[0], x[1]][:, None]), 1).cpu().numpy()
        if x[0].shape[0] > 1:
            matches = matches[matches[:, 2].argsort()[::-1]]
            matches = matches[np.unique(matches[:, 1], return_index=True)[1]]
            matches = matches[matches[:, 2].argsort()[::-1]]
            matches = matches[np.unique(matches[:, 0], return_index=True)[1]]
    else:
        matches = np.zeros((0, 3))
    indices = selected.cpu().tolist()
    by_truth = {int(t): (indices[int(p)], float(overlap)) for t, p, overlap in matches}
    by_prediction = {p: t for t, (p, _) in by_truth.items()}
    pred = predictions.detach().cpu().tolist()
    actual = truths.detach().cpu().tolist()
    all_iou = box_iou(truths[:, 1:], predictions[:, :4]).cpu().tolist()
    matrix = [[0] * 6 for _ in range(6)]
    truth_rows, prediction_rows = [], []
    for index, row in enumerate(actual):
        target_class = int(row[0])
        matched, overlap = by_truth.get(index, (None, None))
        predicted_class = int(pred[matched][5]) if matched is not None else 5
        matrix[predicted_class][target_class] += 1
        status = 'unmatched' if matched is None else 'correct' if predicted_class == target_class else 'wrong_class'
        same = [p for p, detection in enumerate(pred) if int(detection[5]) == target_class]
        low_conf = [p for p in same if all_iou[index][p] > .45 and pred[p][4] <= .25]
        high_overlap = [p for p in same if all_iou[index][p] > .45 and pred[p][4] > .25]
        hint = None
        if status == 'unmatched':
            if high_overlap:
                hint = 'unmatched_after_one_to_one_assignment'
            elif low_conf:
                hint = 'same_class_overlap_candidate_below_matrix_conf'
            elif any(pred[p][4] > .25 and all_iou[index][p] > 0 for p in same):
                hint = 'same_class_high_conf_overlap_below_matrix_iou'
            else:
                hint = 'no_same_class_overlap_candidate_at_ap_conf'
        truth_rows.append({'truth_index': index, 'label_row': index + 1, 'class_id': target_class,
                           'xyxy': row[1:], 'matrix_status': status, 'prediction_index': matched,
                           'matched_iou': overlap, 'best_same_class_iou': max((all_iou[index][p] for p in same), default=0.),
                           'candidate_hint': hint})
    for index, row in enumerate(pred):
        target = by_prediction.get(index)
        if row[4] <= .25:
            status = 'below_matrix_conf'
        elif target is None:
            status = 'background_false_positive'
            matrix[int(row[5])][5] += 1
        else:
            status = 'matched_correct' if int(row[5]) == int(actual[target][0]) else 'matched_wrong_class'
        prediction_rows.append({'prediction_index': index, 'class_id': int(row[5]), 'confidence': row[4],
                                'xyxy': row[:4], 'matrix_status': status, 'truth_index': target})
    return {'truths': truth_rows, 'predictions': prediction_rows, 'matrix_counts': matrix}


class RecordingLoader:
    """只保留目前批次的CPU中繼資料；資料順序與張量原樣交給既有驗證。"""
    def __init__(self, loader):
        self.loader = loader
        self.batch = None

    def __len__(self):
        return len(self.loader)

    def __iter__(self):
        for batch in self.loader:
            images, targets, paths, shapes = batch
            # CPU測試的.to(cpu)可能回傳同一物件，因此必須先複製。
            self.batch = (images.shape, targets.clone(), list(paths), shapes)
            yield batch


def capture_validation(validation, loader, model, data, run, metadata, synthetic=False):
    """旁錄原NMS輸出，不修改上游檔案、預測或AP評估流程。"""
    import json
    import torch
    from utils.general import scale_coords, xywh2xyxy

    recording = RecordingLoader(loader)
    original_nms = validation.non_max_suppression
    records = []
    with (run / 'per_image.jsonl').open('x') as stream:
        def nms_with_records(*args, **kwargs):
            assert torch.isfinite(args[0]).all().item(), '模型輸出含非有限值，停止診斷。'
            output = original_nms(*args, **kwargs)
            shape, targets, paths, shapes = recording.batch
            height, width = shape[2:]
            assert len(output) == len(paths)
            for i, detections in enumerate(output):
                native = detections.detach().clone()
                scale_coords((height, width), native[:, :4], shapes[i][0], shapes[i][1])
                labels = targets[targets[:, 0] == i, 1:].to(detections.device).clone()
                labels[:, 1:] *= labels.new_tensor([width, height, width, height])
                boxes = xywh2xyxy(labels[:, 1:])
                scale_coords((height, width), boxes, shapes[i][0], shapes[i][1])
                truths = torch.cat((labels[:, :1], boxes), 1)
                record = {**metadata[str(paths[i])], 'original_shape_hw': list(shapes[i][0]),
                          'input_shape_hw': [height, width], 'synthetic': synthetic,
                          **match_records(native, truths)}
                records.append(record)
                stream.write(json.dumps(record, ensure_ascii=False, allow_nan=False) + '\n')
                stream.flush()
            return output

        validation.non_max_suppression = nms_with_records
        try:
            validation.test(data, model=model, dataloader=recording, batch_size=2, imgsz=64 if synthetic else 640,
                            conf_thres=.001, iou_thres=.6, plots=False, half_precision=False,
                            compute_loss=None, v5_metric=False, save_dir=run,
                            metrics_file=run / 'validation_metrics.json', model_role='ema')
        finally:
            validation.non_max_suppression = original_nms
    metrics = json.loads((run / 'validation_metrics.json').read_text())
    matrix = [[sum(record['matrix_counts'][i][j] for record in records) for j in range(6)] for i in range(6)]
    assert matrix == metrics['matrix_counts'], '旁錄匹配與上游矩陣不一致，停止判讀。'
    assert len(records) == metrics['images']
    return metrics, records
