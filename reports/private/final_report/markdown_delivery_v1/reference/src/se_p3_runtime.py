"""只由使用者GPU入口載入：保留既有層名，在P3輸出接上SE。"""
from copy import deepcopy
import torch
from torch import nn


class SEChannelAttention(nn.Module):
    """全域平均摘要→兩層通道轉換→sigmoid→逐通道乘回。"""
    def __init__(self, channels=256, reduction=16):
        super().__init__()
        assert channels == 256 and reduction == 16
        self.fc = nn.Sequential(nn.Linear(channels, channels//reduction, bias=False),
                                nn.ReLU(), nn.Linear(channels//reduction, channels, bias=False), nn.Sigmoid())

    def forward(self, x):
        weights = self.fc(x.mean((2, 3)))[:, :, None, None]
        return x * weights


def apply_se(module, inputs, output):
    """頂層具名函式可隨checkpoint存讀；不捕捉另一個模型的closure。"""
    return module.se(output)


def attach_se(model, seed):
    """共同層先載官方權重後才呼叫；只新增SE，不改共同權重／層編號。"""
    layer = model.model[102]
    assert type(layer).__name__ == 'RepConv' and layer.rbr_dense[0].out_channels == 256
    assert model.model[-1].f == [102, 103, 104] and len(model.model) == 106
    assert not hasattr(layer, 'se') and not layer._forward_hooks
    # 隔離新增模組的CPU初始化亂數，不改動後續資料／增強的CPU亂數狀態。
    generator = torch.Generator(device='cpu').manual_seed(seed + 102)
    with torch.random.fork_rng(devices=[]):
        torch.set_rng_state(generator.get_state())
        attention = SEChannelAttention()
    layer.add_module('se', attention)
    layer.register_forward_hook(apply_se)
    layer.np = sum(p.numel() for p in layer.parameters())
    model.yaml = deepcopy(model.yaml)
    model.yaml['se_attachment'] = dict(layer=102, channels=256, reduction=16,
                                       hook='se_p3_runtime.apply_se', placement='RepConv output before P3 IDetect')
    assert sum(p.numel() for p in attention.parameters()) == 8192
    return model


def verify_attachment(model):
    layer = model.model[102]
    assert isinstance(layer.se, SEChannelAttention)
    assert list(layer._forward_hooks.values()) == [apply_se]
    assert model.model[-1].f == [102, 103, 104]
    assert [k for k in model.state_dict() if '.se.' in k] == ['model.102.se.fc.0.weight', 'model.102.se.fc.2.weight']
