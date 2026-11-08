"""Regenerate concept geometry, drawings and STEP; dimensions in parameters.json.
Requires cadquery, matplotlib, numpy and reportlab. NOT fabrication documentation.
"""
import json, math
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Arc, Wedge
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import cadquery as cq
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('DesignSans','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DesignBold','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))

ROOT=Path(__file__).parent
OUT=ROOT/'output'; OUT.mkdir(exist_ok=True)
p=json.loads((ROOT/'parameters.json').read_text())
W,H,D,A=p['overall_width'],p['height'],p['depth'],p['alcove_width']
T=p['plywood_thickness']; B=p['back_thickness']; Z=p['plinth_height']; TOP=H-p['top_allowance']; SPLIT=p['upper_cupboard_split']; G=p['door_gap']
MW=(W-A)/p['closed_modules']
parts=[]
def box(name,x,y,z,w,d,h,kind='ply'):
    assert min(w,d,h)>0
    parts.append(dict(name=name,x=x,y=y,z=z,w=w,d=d,h=h,kind=kind))
# Coordinates: x left-to-right, y back wall to room, z floor upwards.
box('Alcove_back',0,0,Z,A,B,TOP-Z,'back')
box('Alcove_upper_shelf',0,B,2100,A,p['alcove_shelf_depth'],T)
for z in [150,370]: box(f'Alcove_shoe_shelf_{z}',0,B,z,A,p['alcove_shelf_depth'],T)
for i in range(p['closed_modules']):
    x=A+i*MW; pref=f'Module_{i+1}'
    box(pref+'_plinth',x,50,0,MW,D-100,Z,'plinth')
    for sx,label in [(x,'left'),(x+MW-T,'right')]: box(pref+'_'+label,sx,0,Z,T,D-T,TOP-Z)
    box(pref+'_back',x+T,0,Z,MW-2*T,B,TOP-Z,'back')
    for z,label in [(Z,'bottom'),(TOP-T,'top'),(SPLIT-T,'upper_split'),(650,'shelf1'),(1150,'shelf2'),(1650,'shelf3')]:
        box(pref+'_'+label,x+T,B,z,MW-2*T,D-T-B,T)
    for j in range(2):
        dx=x+j*MW/2+G/2
        box(pref+f'_lower_door_{j+1}',dx,D-T,Z+G,MW/2-G,T,SPLIT-Z-2*G,'front')
        box(pref+f'_upper_door_{j+1}',dx,D-T,SPLIT+G,MW/2-G,T,TOP-SPLIT-2*G,'front')
assembly=cq.Assembly(name='Entrance_cabinet_concept_v01')
for v in parts:
    shape=cq.Workplane('XY').box(v['w'],v['d'],v['h'],centered=False).translate((v['x'],v['y'],v['z']))
    color=cq.Color(.78,.64,.44) if v['kind']=='front' else cq.Color(.70,.59,.43)
    assembly.add(shape,name=v['name'],color=color)
assembly.export(str(OUT/'Cabinet_Concept_v01.step'))
(OUT/'parts_concept.json').write_text(json.dumps(parts,indent=2))
# Orthographic drawings.
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11})
fig=plt.figure(figsize=(15,11),facecolor='#faf8f3')
ax=fig.add_axes([.08,.56,.84,.34]); ax.set_aspect('equal'); ax.axis('off')
ax.set_xlim(-400,W+300); ax.set_ylim(2200,-450)
ax.plot([0,W],[0,0],color='#2b3938',lw=6)
ax.plot([0,0],[0,D],color='#2b3938',lw=6)
ax.plot([0,0],[D+p['entrance_door_width'],2100],color='#2b3938',lw=6)
ax.plot([W,W],[0,2100],color='#2b3938',lw=6)
ax.add_patch(Rectangle((0,0),A,D,facecolor='#e1e7df',edgecolor='#46635c',lw=2))
ax.add_patch(Rectangle((0,0),A,p['alcove_shelf_depth'],facecolor='#c5cfbf',edgecolor='#46635c'))
for i in range(p['closed_modules']):
 x=A+i*MW
 ax.add_patch(Rectangle((x,0),MW,D,facecolor='#ddbd8f',edgecolor='#7a5c36',lw=1.7))
 ax.text(x+MW/2,D/2,f'{i+1:02d}\n{MW:.0f} wide',ha='center',va='center')
ax.text(A/2,150,'SHOES / HOOKS',ha='center',fontsize=8)
ax.text(A/2,450,'OPEN ALCOVE',ha='center',fontsize=11,fontweight='bold')
r=p['entrance_door_width']; angle=p['illustrative_open_angle_degrees']; theta=math.radians(90-angle)
ax.add_patch(Wedge((0,D),r,90-angle,90,facecolor='#d3a555',alpha=.15))
ax.add_patch(Arc((0,D),2*r,2*r,theta1=90-angle,theta2=90,color='#a77128',linestyle='--',lw=1.5))
ax.plot([0,0],[D,D+r],color='#a77128',lw=2,ls=':')
ax.plot([0,r*math.cos(theta)],[D,D+r*math.sin(theta)],color='#a77128',lw=4)
ax.scatter([0],[D],s=25,color='#a77128')
ax.text(1100,1530,'Relocated entrance door: illustrative swing only',color='#8d5c20',fontsize=10)
ax.text(1100,1760,'850 mm leaf; 120-degree opening assumed, not confirmed.',color='#8d5c20',fontsize=9)
def dim(ax,x1,x2,y,text):
 ax.annotate('',(x1,y),(x2,y),arrowprops=dict(arrowstyle='|-|',color='#566764',lw=.9))
 ax.text((x1+x2)/2,y-55,text,ha='center',va='bottom',fontsize=10,color='#324a45')
dim(ax,0,W,-250,'4500 overall (assumed)')
dim(ax,0,A,-65,'1000 alcove'); dim(ax,A,W,-65,'3500 closed cupboards')
ax.text(W+100,D/2,'1000 deep',rotation=90,va='center',fontsize=10)
fig.text(.08,.94,'01 / PLAN',fontsize=16,fontweight='bold',color='#29413b')
fig.text(.08,.53,'02 / FRONT ELEVATION',fontsize=16,fontweight='bold',color='#29413b')
e=fig.add_axes([.08,.08,.84,.42]);e.set_aspect('equal');e.axis('off');e.set_xlim(-400,W+300);e.set_ylim(-200,H+150)
e.add_patch(Rectangle((0,Z),A,TOP-Z,facecolor='#e1e7df',edgecolor='#46635c',lw=1.5))
for z in [150,370,2100]: e.add_patch(Rectangle((0,z),A,T,facecolor='#c9a67a',edgecolor='#7a5c36'))
for x in [200,500,800]:
 e.plot([x,x],[1670,1720],color='#46635c',lw=4);e.plot([x,x+35],[1670,1660],color='#46635c',lw=3)
e.text(A/2,1100,'JACKETS',ha='center',color='#46635c');e.text(A/2,540,'SHOES',ha='center',color='#46635c',fontsize=10)
for v in parts:
 if v['kind'] in ['front','plinth']:
  e.add_patch(Rectangle((v['x'],v['z']),v['w'],v['h'],facecolor=('#ddbd8f' if v['kind']=='front' else '#806b50'),edgecolor='#7a5c36',lw=.7))
# Paired door pull markers; decorative vertical grain indication, not a material rendering.
for i in range(p['closed_modules']):
 x=A+(i+.5)*MW
 for dx in [-28,28]:
  e.plot([x+dx,x+dx],[1050,1160],color='#614a30',lw=2)
  e.plot([x+dx,x+dx],[2210,2290],color='#614a30',lw=2)
e.annotate('',(-180,0),(-180,H),arrowprops=dict(arrowstyle='|-|',color='#566764'))
e.text(-250,H/2,'2500 ceiling (assumed)',rotation=90,ha='center',va='center',fontsize=10)
e.plot([0,W],[H,H],lw=1.4,color='#566764',ls='--')
e.text(W+95,TOP,'30 fitting\nallowance',fontsize=9,va='top')
fig.text(.08,.025,'CONCEPT v0.1  |  Millimetres  |  Dimensions provisional  |  Not for cutting or construction',fontsize=11,color='#6e7068')
fig.savefig(OUT/'Cabinet_Layout_v01.png',dpi=160,facecolor=fig.get_facecolor());plt.close(fig)
# Model-based axonometric preview.
f=plt.figure(figsize=(14,8),facecolor='#faf8f3'); a=f.add_axes([0,0,1,1],projection='3d');a.set_facecolor('#faf8f3')
colors={'front':'#d6b481','ply':'#c6a77b','back':'#9da997','plinth':'#75644b'}
all_faces=[]; all_colors=[]
for v in parts:
 x,y,z,w,d,h=[v[k] for k in ['x','y','z','w','d','h']]
 verts=np.array([[x,y,z],[x+w,y,z],[x+w,y+d,z],[x,y+d,z],[x,y,z+h],[x+w,y,z+h],[x+w,y+d,z+h],[x,y+d,z+h]])
 faces=[[verts[j] for j in ids] for ids in [[0,1,2,3],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]]
 if v['kind'] in ['front','plinth','back']:
  if v['kind']=='back' and v['name']!='Alcove_back': continue
  faces=[faces[4]]
 elif v['name'].startswith('Alcove_'): faces=[faces[1],faces[4],faces[5]]
 elif v['name']=='Module_1_left': faces=[faces[5]]
 elif v['name'].endswith('_top'): faces=[faces[1]]
 else: continue
 all_faces.extend(faces); all_colors.extend([colors[v['kind']]]*len(faces))
a.add_collection3d(Poly3DCollection(all_faces,facecolors=all_colors,edgecolors='#79694e',linewidths=.35))
a.set_xlim(0,W);a.set_ylim(0,D+100);a.set_zlim(0,H);a.set_box_aspect((W,D+100,H));a.view_init(elev=15,azim=65);a.invert_xaxis();a.set_axis_off()
f.savefig(OUT/'Cabinet_Preview_v01.png',dpi=160,facecolor=f.get_facecolor());plt.close(f)
# Two-page concept booklet, A3 landscape.
PW,PH=1190.55,841.89
c=canvas.Canvas(str(OUT/'Cabinet_Concept_v01.pdf'),pagesize=(PW,PH))
def page_base(page):
 c.setFillColor(HexColor('#faf8f3'));c.rect(0,0,PW,PH,fill=1,stroke=0)
 c.setFillColor(HexColor('#29413b'));c.setFont('DesignBold',26);c.drawString(48,PH-60,'An entrance alcove. A quiet plywood wall.')
 c.setFont('DesignSans',12);c.drawString(48,PH-84,'Cabinet concept v0.1 / 7 November 2026 / All dimensions provisional')
 c.setFont('DesignSans',9);c.drawString(48,25,'DESIGN STUDY ONLY - NOT FOR FABRICATION');c.drawRightString(PW-48,25,f'{page} / 2')
page_base(1)
c.drawImage(str(OUT/'Cabinet_Preview_v01.png'),60,235,width=1070,height=500,preserveAspectRatio=True,anchor='c',mask='auto')
cols=[(48,'01  Separate the entrance', ['Open alcove at the entrance end.', 'Shallow shoe shelves and jacket hooks at the back.', 'No cupboard doors in this section.']),
(425,'02  Repeat simple modules',['Four nominal 875 mm closed modules.', 'Paired doors and separate upper cupboards.', 'Plywood construction; finish and face grain to choose.']),
(802,'03  Confirm before detailing',['Assumed size: 4500 W x 1000 D x 2500 H.', 'Door position, hinge side and opening need checking.', 'Wall allowances, hardware and fixing not designed.'])]
for x,title,lines in cols:
 c.setFillColor(HexColor('#29413b'));c.setFont('DesignBold',13);c.drawString(x,190,title)
 c.setFont('DesignSans',10)
 for j,line in enumerate(lines):c.drawString(x,166-j*19,line)
c.setFont('DesignSans',10);c.drawString(48,66,'The shaded alcove back distinguishes the entrance visually; it does not specify a different material. Interior layout remains provisional.')
c.showPage();page_base(2)
c.drawImage(str(OUT/'Cabinet_Layout_v01.png'),95,44,width=1000,height=690,preserveAspectRatio=True,anchor='c',mask='auto')
c.save()
print(f'Built {len(parts)} concept parts; closed modules {MW} mm each.')
