from pathlib import Path
import os
os.environ['MPLCONFIGDIR']='/private/tmp/yolov7-analysis-mpl'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch
D=Path('/Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons/reports/private/final_report/markdown_delivery_v1/supplements/YOLOv7_architecture_2026-11-15_v1')
font='/System/Library/Fonts/STHeiti Medium.ttc';font_manager.fontManager.addfont(font)
plt.rcParams.update({'font.family':font_manager.FontProperties(fname=font).get_name(),'svg.fonttype':'none','axes.unicode_minus':False})
fig,ax=plt.subplots(figsize=(19,10));ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off')
ax.set_title('F01 v2｜標準YOLOv7：Backbone → Neck → 預測前轉換 → 偵測頭',fontsize=23,pad=20)
def box(x,y,text,w=.15,h=.11,color='#fff',fs=12):
 ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=0.003',facecolor=color,edgecolor='#345875',lw=1.5,zorder=2));ax.text(x,y,text,ha='center',va='center',fontsize=fs,zorder=3)
def arrow(a,b,label=''):
 ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='->',color='#394857',lw=1.7),zorder=3)
 if label:ax.text((a[0]+b[0])/2,(a[1]+b[1])/2+.022,label,ha='center',va='center',fontsize=10,bbox=dict(facecolor='white',edgecolor='none',pad=.8),zorder=4)
# 功能區分界不等於YAML只有backbone/head兩個頂層欄位。
for left,w,color in [(.012,.175,'#eaf1f8'),(.21,.407,'#edf6ed'),(.64,.15,'#fff3e6')]:
 ax.add_patch(FancyBboxPatch((left,.17),w,.68,boxstyle='round,pad=0.006',facecolor=color,edgecolor='#a5b2b9',lw=1,zorder=0))
for x,t,sub in [(.10,'Backbone','節點0–50｜擷取特徵'),(.414,'Neck','節點51–101｜融合特徵'),(.715,'RepConv','102–104｜預測前轉換'),(.909,'Head：IDetect','105｜三尺度預測')]:
 ax.text(x,.96,t,ha='center',fontsize=17,weight='bold');ax.text(x,.91,sub,ha='center',fontsize=11)
ax.text(.32,.81,'自頂向下',ha='center',fontsize=12,color='#36613a');ax.text(.53,.81,'自底向上',ha='center',fontsize=12,color='#36613a')
rows=[.70,.48,.26]
for y,n,shape in zip(rows,[24,37,50],['512×80×80','1024×40×40','1024×20×20']):box(.10,y,f'{n}：Backbone輸出\n{shape}',w=.155,h=.105,color='#f8fbff',fs=11.5)
for y,n,shape in zip(rows,[75,63,51],['128×80×80','256×40×40','512×20×20']):box(.32,y,f'{n}：'+('SPPCSPC' if n==51 else '融合P'+('3' if n==75 else '4'))+'\n'+shape,w=.15,color='#fbfefb')
for y,n,shape in [(rows[1],88,'256×40×40'),(rows[2],101,'512×20×20')]:box(.53,y,f'{n}：融合P'+('4' if n==88 else '5')+'\n'+shape,w=.145,color='#fbfefb')
for y,n,s,shape in zip(rows,[102,103,104],[8,16,32],['256×80×80','512×40×40','1024×20×20']):box(.715,y,f'{n}：RepConv\nP{3+rows.index(y)}／{s}\n{shape}',w=.125,h=.135,color='#fffaf4',fs=11.5)
# 下採樣與跨尺度融合，以箭頭概括中間多個節點。
for y in rows:arrow((.18,y),(.242,y))
arrow((.10,.645),(.10,.537));arrow((.10,.425),(.10,.317))
arrow((.32,.318),(.32,.422),'上採樣');arrow((.32,.538),(.32,.642),'上採樣')
arrow((.397,.70),(.648,.70))
arrow((.36,.642),(.49,.538),'下採樣')
arrow((.397,.48),(.454,.48))
arrow((.53,.422),(.53,.318),'下採樣')
arrow((.397,.26),(.454,.26))
for y in rows[1:]:arrow((.606,y),(.648,y))
# 105是單一模組；分別接收三尺度，不把不同H/W特徵直接Concat。
ax.add_patch(FancyBboxPatch((.828,.17),.161,.68,boxstyle='round,pad=0.006',facecolor='#f2edfa',edgecolor='#715695',lw=2,zorder=0))
ax.text(.909,.81,'105：IDetect',ha='center',fontsize=14,weight='bold',color='#614180')
for y,p,h in zip(rows,[3,4,5],[80,40,20]):
 box(.909,y,f'P{p}預測分支\n1×1卷積＋解碼\n3×{h}×{h}×10',w=.13,h=.14,color='#fbf9ff',fs=11.5)
 arrow((.781,y),(.839,y))
ax.text(.909,.112,'推論：候選合併\n再篩選分數與NMS',ha='center',va='center',fontsize=11)
arrow((.909,.162),(.909,.144))
ax.text(.012,.105,'讀圖方式：先看左側三種尺度，再沿箭頭看融合；102／103／104分別送入同一個105模組。',fontsize=12)
ax.text(.012,.058,'640×640為靜態示例；形狀為C×H×W。105分支形狀省略batch；五類使每anchor輸出10值。',fontsize=11,color='#444')
ax.text(.012,.022,'來源：本機yolov7.yaml節點0–105、IDetect程式與靜態推導；圖為概括接線，非模型forward量測。',fontsize=10.5,color='#444')
for ext in ['png','svg']:
 p=D/f'F01_standard_architecture_v2.{ext}';assert not p.exists();fig.savefig(p,dpi=170,bbox_inches='tight',facecolor='white')
plt.close(fig)
print('F01 v2 PNG／SVG完成。')
