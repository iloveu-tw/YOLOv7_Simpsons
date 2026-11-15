from pathlib import Path
import os
D=Path('/Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons/reports/private/final_report/markdown_delivery_v1/supplements/YOLOv7_architecture_2026-11-15_v1')
os.environ['MPLCONFIGDIR']='/private/tmp/yolov7-analysis-mpl'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
font='/System/Library/Fonts/STHeiti Medium.ttc';font_manager.fontManager.addfont(font)
plt.rcParams.update({'font.family':font_manager.FontProperties(fname=font).get_name(),'axes.unicode_minus':False,'svg.fonttype':'none'})
def setup(title):
 fig,ax=plt.subplots(figsize=(15,9));ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off');ax.set_title(title,fontsize=22,pad=18);return fig,ax

def box(ax,x,y,text,w=.19,h=.12,color='#eaf1f7',font=12):
 ax.add_patch(plt.Rectangle((x-w/2,y-h/2),w,h,facecolor=color,edgecolor='#285678',linewidth=1.5));ax.text(x,y,text,ha='center',va='center',fontsize=font)

def arrow(ax,a,b,label='',style='-'):
 ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='->',lw=1.5,color='#354052',linestyle=style))
 if label:ax.text((a[0]+b[0])/2,(a[1]+b[1])/2+.025,label,fontsize=10,ha='center',bbox=dict(facecolor='white',edgecolor='none',pad=1))
def finish(fig,ax,name,note):
 ax.text(.01,.015,note,fontsize=10,color='#444');
 for ext in ['png','svg']:fig.savefig(D/f'{name}.{ext}',dpi=170,bbox_inches='tight',facecolor='white')
 plt.close(fig)
fig,ax=setup('F01｜本機標準YOLOv7：三尺度實際接線與640方形示例')
for x,t in [(.12,'Backbone輸出'),(.40,'自頂向下融合'),(.66,'自底向上融合'),(.88,'RepConv→IDetect')]:ax.text(x,.94,t,ha='center',fontsize=15)
for y,bb in [(.76,'24：512×80×80'),(.51,'37：1024×40×40'),(.26,'50：1024×20×20')]:box(ax,.12,y,bb,w=.205)
box(ax,.40,.26,'51：SPPCSPC\n512×20×20')
box(ax,.40,.51,'63：融合P4\n256×40×40')
box(ax,.40,.76,'75：融合P3\n128×80×80')
box(ax,.66,.51,'88：融合P4\n256×40×40')
box(ax,.66,.26,'101：融合P5\n512×20×20')
for y,text in [(.76,'102：P3／8\n256×80×80'),(.51,'103：P4／16\n512×40×40'),(.26,'104：P5／32\n1024×20×20')]:box(ax,.88,y,text,w=.18,color='#f7efe7')
arrow(ax,(.12,.70),(.12,.57));arrow(ax,(.12,.45),(.12,.32))
for y in [.76,.51,.26]:arrow(ax,(.225,y),(.30,y),'串接' if y!=.26 else '')
arrow(ax,(.40,.32),(.40,.45),'上採樣');arrow(ax,(.40,.57),(.40,.70),'上採樣')
arrow(ax,(.50,.76),(.785,.76))
arrow(ax,(.46,.70),(.61,.57),'下採樣')
arrow(ax,(.50,.51),(.56,.51),'串接')
arrow(ax,(.66,.45),(.66,.32),'下採樣')
arrow(ax,(.50,.26),(.56,.26),'串接')
for y in [.51,.26]:arrow(ax,(.755,y),(.785,y))
ax.text(.51,.11,'105：IDetect接收102／103／104三個輸出；5類；每anchor10值，非三個輔助頭',ha='center',fontsize=14)
finish(fig,ax,'F01_standard_architecture_v1','來源：本機cfg/training/yolov7.yaml與靜態推導；C×H×W，非新forward量測。SPPCSPC與串接細節以正文為準。')
fig,ax=setup('F02｜本機節點4–11：不同深度路徑的特徵聚合')
box(ax,.13,.88,'來源節點3\n128×160×160',w=.22)
box(ax,.13,.67,'4：1×1 Conv\n64通道',w=.22)
for x,i,k in [(.13,5,'1×1'),(.31,6,'3×3'),(.49,7,'3×3'),(.67,8,'3×3'),(.85,9,'3×3')]:box(ax,x,.45,f'{i}：{k} Conv\n64通道',w=.155)
arrow(ax,(.13,.82),(.13,.73));arrow(ax,(.24,.88),(.28,.88));arrow(ax,(.28,.88),(.28,.56));arrow(ax,(.28,.56),(.13,.51))
for a,b in [(.21,.23),(.39,.41),(.57,.59),(.75,.77)]:arrow(ax,(a,.45),(b,.45))
box(ax,.49,.22,'10：Concat [9,7,5,4]\n256×160×160',w=.36,h=.13,color='#f7efe7')
# 各被選分支連到聚合節點，沒有挑6與8的直接輸出。
ax.plot([.08,.005,.005,.32],[.61,.61,.31,.31],ls='--',color='#354052',lw=1.5)
arrow(ax,(.32,.31),(.35,.285),style='--')
for x,y in [(.13,.39),(.49,.39),(.85,.39)]:arrow(ax,(x,y),(.49,.285),style='--')
box(ax,.83,.22,'11：1×1 Conv\n256×160×160',w=.23,h=.13);arrow(ax,(.67,.22),(.715,.22))
ax.text(.49,.075,'Concat是沿通道串接，並非逐元素相加；本圖不是E-ELAN完整group／shuffle／merge示意',ha='center',fontsize=13)
finish(fig,ax,'F02_ELAN_style_block_v1','來源：本機YAML節點4–11；概念對照原論文PDF3／印刷7466，§3.1第1–2段與Fig.2(c)(d)。')
fig,ax=setup('F03｜本機RepConv無identity分支；部署融合需另行執行')
box(ax,.12,.69,'輸入x\n例：128通道',w=.19,h=.15)
box(ax,.40,.82,'3×3 Conv＋BN\n128→256',w=.23,h=.14)
box(ax,.40,.55,'1×1 Conv＋BN\n128→256',w=.23,h=.14)
box(ax,.72,.69,'線性分支相加\n再經SiLU',w=.23,h=.16)
arrow(ax,(.215,.73),(.285,.82));arrow(ax,(.215,.65),(.285,.55));arrow(ax,(.515,.82),(.605,.73));arrow(ax,(.515,.55),(.605,.65))
ax.text(.42,.38,'102／103／104輸入輸出通道皆不同，所以不建立identity BN分支',ha='center',fontsize=14)
box(ax,.36,.20,'可選融合：合併BN\n1×1 kernel中心補零',w=.32,h=.15,color='#f7efe7')
box(ax,.79,.20,'單一3×3 Conv＋SiLU\n需固定BN統計與相容線性分支',w=.36,h=.15,color='#f7efe7');arrow(ax,(.52,.20),(.61,.20))
ax.text(.50,.07,'訓練有多分支能力，不等於本次固定EMA評估已呼叫Model.fuse()',ha='center',fontsize=14)
finish(fig,ax,'F03_RepConvN_fusion_v1','來源：本機RepConv／Model.fuse；原論文PDF4／印刷7467，§4.1第1–2段及Fig.4。未新增融合實測。')
print('三份PNG／SVG架構圖完成，未載入模型。')
