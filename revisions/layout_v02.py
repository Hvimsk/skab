"""Corrected orientation study, not measured geometry or a cutting drawing.
Run from any directory. This plan supersedes the layout/orientation of v0.1.
"""
from pathlib import Path
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output'; OUT.mkdir(exist_ok=True)
p=json.loads((ROOT/'revisions'/'layout_v02.json').read_text())
W,D,A,S=p['illustrative_width'],p['illustrative_depth'],p['illustrative_alcove_width'],p['illustrative_right_setback']
fig=plt.figure(figsize=(14,11),facecolor='#f7f5ee')
fig.text(.065,.945,'Garderoben vender mod entréen',fontsize=25,fontweight='bold',color='#253c36')
fig.text(.065,.909,'PLAN v0.2  /  Rettet orientering efter din lejlighedsskitse  /  Ikke målfast',fontsize=11,color='#66746a')
a=fig.add_axes([.065,.22,.87,.65]);a.set_aspect('equal');a.axis('off')
a.set_xlim(-2200,W+500);a.set_ylim(2700,-1800)
# Schematic adjoining spaces, shown only to communicate orientation.
a.add_patch(Rectangle((-2100,-1150),2100,2150,facecolor='#eee9de'))
a.add_patch(Rectangle((0,-1700),W,1700,facecolor='#ffffff'))
a.add_patch(Rectangle((0,D),W,1600,facecolor='#ffffff'))
wall='#283b36'
a.plot([0,0],[-1700,-950],color=wall,lw=6,solid_capstyle='butt')
a.plot([900,W-S],[0,0],color=wall,lw=6,solid_capstyle='butt')
a.plot([W-S,W],[0,D],color=wall,lw=6,solid_capstyle='butt')
a.plot([W,W],[D,2600],color=wall,lw=6,solid_capstyle='butt')
a.plot([-2100,0],[D,D],color=wall,lw=5)
a.plot([0,0],[D+900,2600],color=wall,lw=5)
# Former angled entrance: position and angle schematic, not inferred measurements.
a.plot([0,900],[-950,0],color='#b17b38',lw=3,ls=(0,(5,4)))
a.annotate('Skrå dør fjernes\n(vinkel og længde ukendt)',xy=(430,-490),xytext=(-1800,-1450),fontsize=11,color='#966527',arrowprops=dict(arrowstyle='->',color='#b17b38',lw=1.2))
a.text(2450,-1050,'TILSTØDENDE RUM',ha='center',fontsize=12,color='#77867d')
# Alcove open from west, with storage mounted against cupboard end panel.
a.add_patch(Rectangle((0,0),A,D,facecolor='#e0e9df',edgecolor='none'))
a.add_patch(Rectangle((A-350,20),330,D-40,facecolor='#bacab2',edgecolor='#6c8268',lw=1))
a.text(A-185,D/2,'SKO / JAKKER',rotation=90,ha='center',va='center',fontsize=10,color='#3a5b3d',fontweight='bold')
# End partition and room-facing blank panel, not opening fronts.
a.plot([A,A],[0,D],color='#7b5b32',lw=5)
a.plot([0,A],[D,D],color='#7b5b32',lw=5)
a.plot([0,A],[0,0],color='#7b5b32',lw=2)
a.text(-1450,230,'ENTRÉ',fontsize=17,fontweight='bold',color='#42594b')
a.annotate('',xy=(480,D/2),xytext=(-800,D/2),arrowprops=dict(arrowstyle='-|>',color='#456b49',lw=2,mutation_scale=18))
a.text(-1500,760,'Åben adgang fra siden',fontsize=10,color='#456b49')
# Three regular compartments then a non-rectangular end compartment.
regular=(W-S-A)/3
for i in range(3):
 x=A+i*regular
 a.add_patch(Rectangle((x,0),regular,D,facecolor='#e0c499',edgecolor='#98734b',lw=1.2))
 a.text(x+regular/2,D/2,'SKAB',fontsize=11,color='#655036',ha='center',va='center')
 a.plot([x+10,x+regular-10],[D,D],color='#9a6e39',lw=5)
 a.annotate('',xy=(x+regular/2,D+45),xytext=(x+regular/2,D+330),arrowprops=dict(arrowstyle='-|>',color='#9a6e39',lw=1.3))
# Diagonal end is a triangular residual volume here, geometry awaiting measurements.
a.add_patch(Polygon([(W-S,0),(W,D),(W-S,D)],closed=True,facecolor='#eadcc2',edgecolor='#98734b',hatch='///',lw=1.2))
a.plot([W-S,W],[D,D],color='#9a6e39',lw=5)
a.annotate('Tilpasning til skrå væg\nForm og mål skal måles',xy=(W-230,720),xytext=(W-1100,1860),ha='center',fontsize=11,color='#67533c',arrowprops=dict(arrowstyle='->',lw=1.2,color='#98734b'))
a.text(A+regular*1.5,D+640,'LÅGER MOD DET STORE RUM',ha='center',fontsize=12,color='#826039',fontweight='bold')
# New doorway location schematic only; no unsupported hinge or swing assumptions.
a.plot([0,0],[D,D+900],color='#648188',lw=2,ls=':')
a.annotate('Ny døråbning\nPlacering og slagretning\nskal bekræftes',xy=(0,D+500),xytext=(-2000,D+1250),fontsize=11,color='#52747b',arrowprops=dict(arrowstyle='->',color='#648188',lw=1.2))
a.annotate('Fast skabsside mod rummet\nIngen låger foran garderoben',xy=(A/2,D),xytext=(250,2340),fontsize=10,color='#7b5b32',arrowprops=dict(arrowstyle='->',color='#7b5b32',lw=1.1))
fig.text(.065,.16,'Hvad der er rettet',fontsize=14,fontweight='bold',color='#253c36')
fig.text(.065,.126,'Garderoben åbner mod venstre ind i entréen. Jakker og sko sidder på skabets endevæg.',fontsize=12,color='#405348')
fig.text(.065,.095,'Skabslågerne åbner nedad på planen. Højre ende følger den skrå væg i stedet for at være firkantet.',fontsize=12,color='#405348')
fig.text(.065,.044,'Ingen mål er udledt af skitsen. Skabsdybden og begge skrå afslutninger skal fastlægges ved opmåling.',fontsize=10,color='#788075')
fig.savefig(OUT/'Cabinet_Layout.png',dpi=160,facecolor=fig.get_facecolor())
fig.savefig(OUT/'Cabinet_Layout.svg',facecolor=fig.get_facecolor())
plt.close(fig)
print('Created corrected orientation plan v0.2')
