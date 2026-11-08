"""Build CAD construction studies v0.3, STEP assemblies and illustrated Danish PDF.
All millimetres are illustrative; no hole plan, loads, fit or hardware approved.
Run with Python + cadquery + reportlab, and Inkscape on PATH.
"""
from pathlib import Path
import json, math, csv, subprocess
import cadquery as cq
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
R=Path(__file__).resolve().parents[1]; O=R/'output'/'construction';O.mkdir(parents=True,exist_ok=True)
p=json.loads((Path(__file__).parent/'parameters.json').read_text())
W,D,H,U,Z,T,B,F,G=[p[k] for k in ['module_width','carcass_depth','lower_height','upper_height','plinth_height','panel_thickness','back_thickness','door_thickness','door_gap']]
colors={'body':(.75,.69,.57),'front':(.61,.40,.22),'back':(.66,.72,.66),'base':(.40,.47,.42),'metal':(.28,.37,.43)}
def box(x,y,z,w,d,h):return cq.Workplane('XY').box(w,d,h,centered=False).translate((x,y,z)).val()
def part(name,shape,kind='body',delta=(0,0,0)):return {'name':name,'shape':shape,'kind':kind,'delta':delta}
def module(w=W,h=H,d=D,prefix='M',doors=True):
 a=[part(prefix+'_S1',box(0,B,0,T,d-B,h),delta=(-260,0,0)),part(prefix+'_S2',box(w-T,B,0,T,d-B,h),delta=(260,0,0)),
 part(prefix+'_BAG',box(0,0,0,w,B,h),'back',(0,-300,0)),
 part(prefix+'_BUND',box(T,B,0,w-2*T,d-B,T),delta=(0,0,-160)),
 part(prefix+'_TOP',box(T,B,h-T,w-2*T,d-B,T),delta=(0,0,300))]
 if h>800:
  for i,z in enumerate([500,980,1460]):a.append(part(prefix+f'_HYLDE{i+1}',box(T+1,B+3,z,w-2*T-2,d-B-8,T),delta=(0,260+80*i,50)))
 if doors:
  for j in range(2):a.append(part(prefix+f'_FRONT{j+1}',box(j*w/2+G/2,d+2,G/2,w/2-G,F,h-G),'front',((-100 if j==0 else 100),650,0)))
 return a

def move(parts,x=0,y=0,z=0):return [dict(v,shape=v['shape'].translate((x,y,z))) for v in parts]
def plinth(w=W,d=D,prefix='P'):
 return [part(prefix+'_FRONT',box(0,d-70,0,w,45,Z),'base'),part(prefix+'_BAG',box(0,40,0,w,45,Z),'base')]+[part(prefix+f'_TVAER{i}',box(x,85,0,45,d-155,Z),'base') for i,x in enumerate([0,(w-45)/2,w-45])]
def save(name,parts):
 a=cq.Assembly(name=name)
 for i,v in enumerate(parts):
  assert v['shape'].isValid(),(name,v['name'])
  a.add(v['shape'],name=f'{i:03d}_{v["name"]}',color=cq.Color(*colors[v['kind']]))
 a.export(str(O/(name+'.step')))
 return a

def svg(name,parts,explode=False,projection=(-1,2,1),size=(1300,1000)):
 shapes=[v['shape'].translate(v['delta']) if explode else v['shape'] for v in parts]
 s=cq.Compound.makeCompound(shapes)
 from OCP.HLRBRep import HLRBRep_Algo,HLRBRep_HLRToShape
 from OCP.HLRAlgo import HLRAlgo_Projector
 from OCP.gp import gp_Ax2,gp_Pnt,gp_Dir
 from OCP.BRepLib import BRepLib
 from cadquery.occ_impl.exporters.svg import getPaths
 n=projection;right=(n[1],-n[0],0)
 hlr=HLRBRep_Algo();hlr.Add(s.wrapped)
 hlr.Projector(HLRAlgo_Projector(gp_Ax2(gp_Pnt(),gp_Dir(*n),gp_Dir(*right))))
 hlr.Update();hlr.Hide();hsh=HLRBRep_HLRToShape(hlr)
 vis=[]
 for raw in [hsh.VCompound(),hsh.Rg1LineVCompound(),hsh.OutLineVCompound()]:
  if not raw.IsNull():
   BRepLib.BuildCurves3d_s(raw,1e-6);vis.append(cq.Shape(raw))
 _,paths=getPaths(vis,[])
 bb=cq.Compound.makeCompound(vis).BoundingBox();width,height=size
 scale=min((width-100)/max(bb.xlen,1),(height-100)/max(bb.ylen,1))
 transform=f'translate({width/2},{height/2}) scale({scale}) translate({-(bb.xmin+bb.xmax)/2},{-(bb.ymin+bb.ymax)/2})'
 data=f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}"><rect width="100%" height="100%" fill="white"/><g transform="{transform}" fill="none" stroke="#31433b" stroke-width="{1.65/scale}">' + ''.join(f'<path d="{q}"/>' for q in paths)+'</g></svg>'
 (O/(name+'.svg')).write_text(data)
 subprocess.run(['inkscape',str(O/(name+'.svg')),'--export-type=png','--export-background=#ffffff','--export-filename='+str(O/(name+'.png'))],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 return name+'.png'
# A: self-contained lower box + separate upper box + independent levelled base.
low=module(); upper=move(module(h=U,prefix='OV'),z=H)
stack=plinth()+move(low+upper,z=Z)
save('A_Modul_samlet',stack)
expl=[dict(v,shape=v['shape'].translate(v['delta']),delta=(0,0,0)) for v in low]
save('A_Modul_adskilt',expl)
svg('A_Samlet_uden_fronter',[v for v in stack if v['kind']!='front'])
svg('A_Adskilt',low,True)
svg('A_Sokkel',plinth(),projection=(-1,2,1.6))
# B: two bays sharing the central vertical panel.
shared=[part('B_S1',box(0,B,0,T,D-B,H)),part('B_S2',box(W-T/2,B,0,T,D-B,H)),part('B_S3',box(2*W-T,B,0,T,D-B,H)),part('B_BAG',box(0,0,0,2*W,B,H),'back')]
for n,(left,right) in enumerate([(T,W-T/2),(W+T/2,2*W-T)]):
 for j,z in enumerate([0,500,980,1460,H-T]):shared.append(part(f'B_{n}_VANDRET{j}',box(left,B,z,right-left,D-B,T)))
save('B_Faelles_skillevaeg',shared)
svg('B_Faelles_skillevaeg',shared)
paired=move([v for v in low if v['kind']!='front'])+move([dict(v,name='N_'+v['name']) for v in low if v['kind']!='front'],x=W+35)
svg('A_To_kasser',paired)
# Two conceptual joint studies. Cylinders represent fasteners, not manufacturer geometry.
joint=[part('J_SIDE',box(0,0,0,T,240,260)),part('J_HYLDE',box(T,0,120,250,240,T))]
for n,y in enumerate([55,185]):
 sh=cq.Solid.makeCylinder(2.5,60,cq.Vector(-4,y,129),cq.Vector(1,0,0))
 head=cq.Solid.makeCylinder(4.5,3,cq.Vector(-7,y,129),cq.Vector(1,0,0))
 joint.append(part(f'J_SKRU{n}',sh.fuse(head),'metal'))
save('J1_Skruesamling_princip',joint)
# Exploded screws and side reveal otherwise hidden connection.
jexp=[dict(v,delta=(-90,0,0)) if v['name']=='J_SIDE' else dict(v,delta=(-150,0,0)) if v['kind']=='metal' else v for v in joint]
svg('J1_Skruesamling',jexp,True,projection=(-1,2,1.2))
cleat=[part('L_SIDE',box(0,0,0,T,240,260)),part('L_LISTE',box(T,0,90,30,240,30),'base'),part('L_HYLDE',box(T,0,120,250,240,T),delta=(0,0,90))]
save('J2_Baereliste_princip',cleat)
svg('J2_Baereliste',cleat,True,projection=(1,2,1.5))
# Side-access wardrobe, local front at y+, transformed +90deg in the full assembly.
AW=1000; AD=1000; AH=Z+H+U; sd=p['shoe_shelf_depth'];ang=p['shoe_shelf_slope_degrees']
ward=[part('G_BAG',box(0,0,0,AW,T,AH),'back'),part('G_SIDE1',box(0,T,0,T,AD-T,AH)),part('G_SIDE2',box(AW-T,T,0,T,AD-T,AH)),part('G_TOPHYLDE',box(T,T,2080,AW-2*T,AD-T,T))]
# Back of each shoe shelf rises; front edge at y=700 is lower.
for i,z in enumerate([160,440]):
 yback=300
 shelf=box(T,0,0,AW-2*T,sd,T).rotate((0,0,0),(1,0,0),-ang).translate((0,yback,z+sd*math.sin(math.radians(ang))))
 ward.append(part(f'G_SKOHYLDE{i+1}',shelf))
 yfront=yback+sd*math.cos(math.radians(ang))
 ward.append(part(f'G_STOPLISTE{i+1}',box(T,yfront-12,z,AW-2*T,12,32)))
 for j,x in enumerate([T,AW-T-24]):
  support=box(x,0,-24,24,sd,24).rotate((0,0,0),(1,0,0),-ang).translate((0,yback,z+sd*math.sin(math.radians(ang))))
  ward.append(part(f'G_BAERELISTE{i}_{j}',support,'base'))
ward.append(part('G_BOEJLESTANG',cq.Solid.makeCylinder(14,AW-2*T,cq.Vector(T,500,1950),cq.Vector(1,0,0)),'metal'))
save('G_Garderobe_princip',ward)
svg('G_Garderobe',[v for v in ward if v['name']!='G_SIDE2'],projection=(1,2,.8))
# Simple side section drawing; orthographic CAD view removes the side and back.
svg('G_Sidesnit',[v for v in ward if v['name'] not in ['G_SIDE1','G_SIDE2','G_BAG']],projection=(1,0,0))
# Tapered end compartment: concept shell, ordinary rectangular fronts.
EW=p['overall_width']-p['alcove_width']-3*W; setback=p['right_setback'];BW=EW-setback
end=[]
for z,name in [(0,'BUND'),(H-T,'TOP'),(980,'HYLDE')]:
 sh=cq.Workplane('XY').polyline([(T,B),(BW-25,B),(EW-25,D),(T,D)]).close().extrude(T).translate((0,0,z)).val()
 end.append(part('E_'+name,sh))
end.append(part('E_VENSTRE',box(0,B,0,T,D-B,H)))
l=math.hypot(setback,D-B);nx=-(D-B)/l*T;ny=setback/l*T
poly=[(BW,B),(EW,D),(EW+nx,D+ny),(BW+nx,B+ny)]
end.append(part('E_SKRAA',cq.Workplane('XY').polyline(poly).close().extrude(H).val()))
end.append(part('E_BAG',box(0,0,0,BW,B,H),'back'))
for j in range(2):end.append(part(f'E_FRONT{j}',box(j*EW/2+G/2,D+2,G/2,EW/2-G,F,H-G),'front'))
save('E_Skraa_ende_princip',end)
svg('E_Skraa_ende',[v for v in end if v['kind']!='front'],projection=(-1,2,1.1))
# Full arrangement updated for west-facing wardrobe; end remains illustrative.
full=[]
for v in ward:
 sh=v['shape'].rotate((0,0,0),(0,0,1),90).translate((p['alcove_width'],0,0))
 full.append(dict(v,shape=sh))
for i in range(3):full+=move([dict(v,name=f'M{i+1}_'+v['name']) for v in stack],x=p['alcove_width']+i*W)
full+=move(end,x=p['alcove_width']+3*W,z=Z)
# Upper end section adapted using same footprint, and plinth blocks.
for v in end:
 if v['name'] in ['E_VENSTRE','E_BAG','E_SKRAA']:continue
 if 'FRONT' in v['name']:continue
# Separate simple upper trapezoidal shell, using lower bottom/top faces.
for z,label in [(Z+H,'E_OV_BUND'),(Z+H+U-T,'E_OV_TOP')]:
 sh=cq.Workplane('XY').polyline([(0,0),(BW,0),(EW,D),(0,D)]).close().extrude(T).translate((p['alcove_width']+3*W,0,z)).val()
 full.append(part(label,sh))
full.append(part('E_OV_VENSTRE',box(p['alcove_width']+3*W,0,Z+H,T,D,U)))
full.append(part('E_OV_SKRAA',cq.Workplane('XY').polyline(poly).close().extrude(U).translate((p['alcove_width']+3*W,0,Z+H)).val()))
for j in range(2):full.append(part(f'E_OV_FRONT{j}',box(p['alcove_width']+3*W+j*EW/2+G/2,D+2,Z+H+G/2,EW/2-G,F,U-G),'front'))
outer=cq.Workplane('XY').polyline([(50,50),(BW-50,50),(EW-80,D-70),(50,D-70)]).close().extrude(Z).val()
inner=cq.Workplane('XY').polyline([(95,95),(BW-95,95),(EW-140,D-115),(95,D-115)]).close().extrude(Z).val()
full.append(part('E_SOKKELRAMME',outer.cut(inner).translate((p['alcove_width']+3*W,0,0)),'base'))
save('Cabinet_Construction_v03',full)
svg('Hele_skabet',[v for v in full],projection=(-1,3,1),size=(1800,900))
# Example dimensions report (not a fabrication cutting list).
with (O/'Eksempel_moduldele.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['STATUS: illustrative example, not for ordering','Part','X mm','Y mm','Z mm'])
 for v in low:
  b=v['shape'].BoundingBox();w.writerow(['NOT PRODUCTION',v['name'],round(b.xlen,1),round(b.ylen,1),round(b.zlen,1)])
# PDF, A4 landscape, concise Danish instructions.
pdfmetrics.registerFont(TTFont('D','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'));pdfmetrics.registerFont(TTFont('DB','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
PW,PH=841.89,595.28;c=canvas.Canvas(str(R/'output'/'Cabinet_Construction.pdf'),pagesize=(PW,PH));pages=6

def text(x,y,s,size=10,bold=False,col='#31463c'):
 c.setFillColor(HexColor(col));c.setFont('DB' if bold else 'D',size);c.drawString(x,y,s)
def wrap(x,y,s,width=750,size=10,leading=16,bold=False):
 words=s.split();line=''
 for word in words:
  test=(line+' '+word).strip()
  if pdfmetrics.stringWidth(test,'DB' if bold else 'D',size)>width:
   text(x,y,line,size,bold);y-=leading;line=word
  else:line=test
 if line:text(x,y,line,size,bold);y-=leading
 return y

def base(n,title,sub):
 c.setFillColor(HexColor('#f7f5ef'));c.rect(0,0,PW,PH,fill=1,stroke=0)
 text(35,PH-45,title,21,True);text(35,PH-68,sub,10,col='#68766e')
 text(35,20,'v0.3 | Principtegninger - ikke produktions-, bore- eller belastningsgodkendt',8,col='#68766e');text(PW-65,20,f'{n}/{pages}',8)
def pic(name,x,y,w,h):c.drawImage(str(O/(name+'.png')),x,y,width=w,height=h,preserveAspectRatio=True,anchor='c',mask='auto')
def step(n,y,title,desc):
 text(40,y,f'{n:02d}',13,True,col='#936e37');text(75,y,title,11,True);return wrap(75,y-18,desc,715,10,15)-14

base(1,'Byg som et nummereret byggesæt','Anbefalet til selvsamling: separate skabskasser + fælles oprettet sokkel + særskilte fronter')
pic('Hele_skabet',35,220,770,290)
text(35,200,'Den samlede retning',12,True)
y=wrap(35,180,'Garderoben åbner mod entréen til venstre. De almindelige skabe vender mod det store rum. Den skrå højre ende laves som en særskilt tilpasning. Ingen af rummets mål er målt endnu.',770)
y=wrap(35,y-4,'Eksemplet viser 3 ens 800 mm moduler, en 1000 mm garderobedel og en tilpasset endesektion. Korpusdybde 982 mm; låger og afstand giver cirka 1002 mm i alt. Tallene viser samlingsprincippet og er ikke bestillingsmål.',770)
wrap(35,y-4,'Indmaden må gerne være enkel. Brug den pæne egfinér på de synlige fronter og garderobeflader. Skjul skruer mellem nabokasser eller bag en synlig dækside.',770)
c.showPage()
base(2,'A / Separate kasser - lettest at samle','Et hovedmodul på 1980 mm + et separat overskab på 400 mm + en sokkel på 90 mm')
pic('A_Samlet_uden_fronter',35,190,340,320);pic('A_Adskilt',400,170,400,340)
text(60,175,'Samlet, med fronterne skjult',10,True);text(430,155,'Adskilt hovedmodul',10,True)
y=wrap(35,130,'To sider, top, bund og en fastgjort bagplade danner kassen. Top og bund sidder mellem siderne. Hylder lægges i bagefter. Fronterne monteres og justeres til sidst.',770)
y=wrap(35,y-4,'Bed værkstedet forbore samlinger og lave boringer til hyldebærere og hængsler. Bagpladen skal fastholde kassen i vinkel. Skru moduler sammen og fastgør dem til en egnet væg.',770)
wrap(35,y-4,'Saml helst én prøve-kasse først. De tunge og dybe moduler kræver en hjælper; et byggesæt er ikke nødvendigvis et enmandsprojekt.',770)
c.showPage()
base(3,'B / Fælles skillevægge - færre plader','Sammenligning af to fag: selvstændige kasser til venstre, fælles midterside til højre')
pic('A_To_kasser',35,240,365,265);pic('B_Faelles_skillevaeg',430,240,365,265)
text(35,220,'A: 4 sideplader ved to kasser',12,True);text(430,220,'B: 3 sideplader ved to fag',12,True)
wrap(35,198,'Let at kontrollere én kasse ad gangen. Lettere at mærke, transportere og udskifte. Nabosiderne skjuler de fleste samleskruer.',350)
wrap(430,198,'Sparer én lodret plade pr. samling mellem fag. Mere af konstruktionen skal rettes op samlet; samlinger og lågeplacering skal koordineres.',350)
text(35,115,'Mit valg til dig: A som udgangspunkt',13,True)
wrap(35,94,'B er værd at prissætte, hvis et værksted eller en montør står for samlingen. Den lavere plademængde er ikke automatisk den laveste samlede pris, når arbejdstiden tælles med.',770)
c.showPage()
base(4,'Samlinger uden kompliceret snedkerarbejde','Viste skruer og lister er principsymboler - de konkrete beslag og borediametre vælges senere')
pic('J1_Skruesamling',35,235,360,260);pic('J2_Baereliste',435,235,360,260)
text(35,210,'1 / Forboret skruesamling',12,True);text(435,210,'2 / Hylde på bæreliste',12,True)
wrap(35,188,'Sidepladen skrues ind i kanten af top eller bund. Værkstedet borer efter valgt plade og skruetype. Egnet som enkelt princip til et krydsfinerkorpus.',350)
wrap(435,188,'En liste på hver side bærer hylden. Hylden kan fastholdes oppefra. Enkel at forstå og relevant til de skrå skohylder; listerne bliver synlige.',350)
pic('A_Sokkel',35,45,220,105)
wrap(285,126,'Soklen oprettes først og understøttes ved sider og skillevægge. Kasserne stilles ovenpå; sokkelfront og vægtilpasninger monteres til sidst. Justerfødder kan erstatte den viste træramme.',500)
wrap(285,66,'Ved melamin/spånplade vælges samleskruer eller møbelbeslag til materialet; brug ikke blot en tilfældig træskrue.',500,size=9,leading=13)
c.showPage()
base(5,'Garderoben og den skrå ende','To skohylder med fald mod åbningen; bøjlestang på tværs; skrå væg håndteres i endesektionen')
pic('G_Garderobe',35,215,300,290);pic('G_Sidesnit',340,215,160,290);pic('E_Skraa_ende',535,215,270,290)
text(40,198,'Garderobe, én side skjult',10,True);text(345,198,'Set fra siden',10,True);text(540,198,'Endefag uden låger',10,True)
y=wrap(35,170,'Garderobe: to hylder på skrå bærelister, med en lav stopliste ved forkanten. Her vist med 15 graders hældning som et eksempel. Afstand og hældning afprøves med dine sko, før der bestilles.',770)
y=wrap(35,y-5,'Bøjlestangen går på tværs af åbningen. Bøjler og jakker står derfor side om side med ærmerne ud mod dig. Toppen har én almindelig opbevaringshylde.',770)
wrap(35,y-5,'Højre ende: behold lodrette, rektangulære fronter. Det er hylder, top, bund og gavl bagved, der følger den skrå væg. Værkstedet skal arbejde efter opmåling eller skabelon, ikke vores foreløbige vinkel.',770)
c.showPage()
base(6,'Bestil montageklart - ikke kun tilskåret','En konkret leverancebeskrivelse, som kan prissættes med eller uden montering')
y=495
for n,title,desc in [
(1,'Opmåling og godkendt prøve','Mål vægge, gulv, loft, skrå ender og adgangsvej. Aftal hvem der har ansvar for målene. Godkend ét modul og en finishprøve.'),
(2,'Værkstedsbearbejdning','Skær plader, kant finerede dele, bor samlinger/hylder/hængsler og lav skrå dele efter aftalt tegning. Mærk hver del med modul og delenummer.'),
(3,'Finish og rengøring','Aftal slibning, kantafrunding og olie/lak, inklusive relevante bagsider og kanter. Overfladerne skal være færdige og tilstrækkeligt hærdede før pakning.'),
(4,'Levering som byggesæt','Støvsug delene, pak med mellemlæg og lever sorteret pr. modul. Medlever beslag, skruer, deleliste og samlevejledning. Aftal indbæring separat.'),
(5,'Samling og sluttilpasning','Du eller montøren opretter sokkel, samler kasser, monterer og fastgør dem, hænger låger på og justerer. Paslister og vægboringer kan stadig kræve arbejde på stedet.')]:
 y=step(n,y,title,desc)
text(35,65,'Indhent to priser på samme tegning: A) byggesæt leveret, B) byggesæt leveret og monteret.',10,True)
c.save()
print('Created 6-page PDF and',len(list(O.glob('*.step'))),'STEP assemblies.')
