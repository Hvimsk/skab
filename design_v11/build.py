"""Accepted pocket layout: shallower neighbour and measured pedal projection.

Preserve the front, bicycle pose and historical v0.10 sources. Rebuild only
the shortened neighbour and the affected L-shaped bicycle-box panels.
"""
from pathlib import Path
import sys, json, importlib.util, copy, math, zipfile
import cadquery as cq
from PIL import Image, ImageDraw
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'design_v10'))
spec=importlib.util.spec_from_file_location('cabinet_v10',ROOT/'design_v10'/'build.py')
M=importlib.util.module_from_spec(spec);spec.loader.exec_module(M)
P=json.loads((Path(__file__).parent/'parameters.json').read_text())
O=ROOT/'deliverables'/'v11';O.mkdir(parents=True,exist_ok=True)
G=M.G;G.O=O;F=M.F
M.P=copy.deepcopy(M.P)
M.P['bicycle_model']['pedal_outer_width_mm']=P['model_pedal_outer_span_mm']
fit=json.loads((ROOT/'deliverables'/'v10'/'fit_analysis.json').read_text())['cases']['pocket']
c=copy.deepcopy(M.P['cases']['pocket'])
old_items,bike=M.build_case(c,fit)
T=18;H=2300;D=980

def rebuild():
    names=['E_left_front','E_left_rear','E_return','E_horizontal_0','E_horizontal_2282','E_back']
    items=[v for v in old_items if not v['name'].startswith('M1_') and v['name'] not in names]
    def add(name,shape,kind='wood',group='cabinet'):
        assert shape.isValid(),name
        items.append(dict(name=name,shape=shape,kind=kind,group=group))
    depth=P['neighbour_carcass_depth_mm']; rear_y=-D+depth; inner_y=rear_y+T
    x=sum(P['widths_mm'][:2]); w=P['widths_mm'][2]
    left=x+w;rear_left=left-P['rear_pocket_width_mm']
    for xx,tag in [(x,'L'),(x+w-T,'R')]:add('M1_'+tag,G.box(xx,-D,0,T,depth,H))
    add('M1_back',G.box(x+T,rear_y-9,T,w-2*T,9,H-2*T),'back')
    for z in [0,H-T]:add('M1_horizontal_'+str(z),G.box(x+T,-D,z,w-2*T,depth-9,T))
    for z in [460,920,1380,1840]:add('M1_shelf_'+str(z),G.box(x+T+1,-D+4,z,w-2*T-2,depth-14,T),'wood','shelves')
    add('E_left_front',G.box(left,-D,0,T,D+inner_y,H))
    add('E_left_rear',G.box(rear_left,inner_y,0,T,-inner_y,H))
    add('E_return',G.box(rear_left,rear_y,0,P['rear_pocket_width_mm'],T,H))
    add('E_back',G.box(rear_left+T,-9,0,2420-rear_left-T,9,H),'back')
    n=math.hypot(280,340);xs=(340*2420+280*9-T*n)/340;ys=(340*2420-340*2682-T*n)/280
    foot=[(rear_left+T,-9),(xs,-9),(2682,ys),(2682,-D),(left+T,-D),(left+T,inner_y),(rear_left+T,inner_y)]
    for z in [0,H-T]:add('E_horizontal_'+str(z),cq.Workplane('XY').polyline(foot).close().extrude(T).translate((0,0,z)).val())
    return items

def pedal_clearances(items):
    # Exact B-rep minimum to the stepped partition, in this parked crank pose.
    walls=cq.Compound.makeCompound([v['shape'] for v in items if v['name'] in ['E_left_front','E_return','E_left_rear']])
    return {v['name']:round(v['shape'].distance(walls),2) for v in bike if v['name'].startswith('bike_pedal_')}

def render_plan(items,validation):
    cv=Image.new('RGB',(1400,1090),'#f4f1eb');d=ImageDraw.Draw(cv)
    d.text((35,24),'Mere plads ved pedalen',font=F(34,True),fill='#263a31')
    d.text((35,76),'Samme front: 60 / 75 / 70 / 65 cm · cykelfaget er stadig 100 cm dybt',font=F(22),fill='#526158')
    for i,(title,parts) in enumerate([('Før · nabokasse 60 cm',old_items),('Nu · nabokasse 50 cm',items)]):
        panel=Image.new('RGB',(700,885),'#f4f1eb');dd=ImageDraw.Draw(panel)
        dd.text((25,20),title,font=F(27,True),fill='#263a31')
        s=.43;xy=lambda x,y:(25+(x-1250)*s,140-y*s)
        if i:
            dd.polygon([xy(1800,-462),xy(2068,-462),xy(2068,-362),xy(1868,-362),xy(1868,-9),xy(1800,-9)],fill='#b7d2a4')
        walls=[v for v in parts if v['group']=='cabinet' and v['shape'].BoundingBox().zlen>2200]
        M.project(dd,walls,xy,lambda v:'#aa8b68')
        M.project(dd,bike,xy,lambda v:'#b36b24' if v['name'].startswith('bike_pedal_') else '#313c35')
        M.project(dd,[v for v in parts if v['group']=='doors'],xy,lambda v:'#806045')
        dd.text((340,100),'Bagvæg',anchor='mm',font=F(19),fill='#526158')
        dd.text((340,625),'Front / låger mod rummet',anchor='mm',font=F(19),fill='#526158')
        if i:
            dd.text((25,705),'Grøn: 10 cm i dybden + 5 cm til siden',font=F(22,True),fill='#263a31')
        else:
            dd.text((25,705),'Samme pedalmodel i begge tegninger',font=F(22,True),fill='#263a31')
        dd.text((25,750),'Orange: pedaler · 16 cm ud fra stellets side',font=F(20),fill='#526158')
        dd.text((25,790),'Cykel og kranke står ens i begge visninger.',font=F(20),fill='#526158')
        cv.paste(panel,(i*700,140))
    d.line((700,145,700,990),fill='#d1cbbf',width=2)
    d.text((35,1032),'CAD v0.11 · statisk kontrol · ophæng, indføring og hele pedalernes rotation er ikke afprøvet',font=F(21),fill='#526158')
    M.M.save(cv,O/'Pedal_Clearance_Plan_v11.png')

def render_cutaway(items):
    cut=[v for v in items if v['name'].startswith('E_') and v['name'] not in ['E_right','E_slanted','E_horizontal_2282']]
    G.colors['pedal_highlight']=(.68,.33,.08)
    coloured=[dict(v,kind='pedal_highlight') if v['name'].startswith('bike_pedal_') else v for v in bike]
    G.render('_cut.png',cut+coloured,(3950,-4300,3550),(2220,-440,1120),1320,size=(900,1030),room=False)
    im=Image.open(O/'_cut.png').convert('RGB');cv=Image.new('RGB',(900,1175),'#f4f1eb');cv.paste(im,(0,110));d=ImageDraw.Draw(cv)
    d.text((27,20),'Cykellommen er gjort større',font=F(30,True),fill='#263a31')
    d.text((27,65),'65 cm foran / 90 cm bagtil · nabokasse 50 cm dyb',font=F(21),fill='#526158')
    d.text((27,1146),'CAD v0.11 · top, højre side, skrå bagplade og låge skjult',font=F(18),fill='#526158')
    M.M.save(cv,O/'Bicycle_Pocket_v11.png');(O/'_cut.png').unlink()

if __name__=='__main__':
    items=rebuild()
    validation={'confirmed_pedal_projection_mm':160,'pedal_model_note':P['pedal_measurement_note'],
                'neighbour_carcass_depth_mm':500,'extra_pocket_depth_mm':100,'extra_pocket_width_mm':50,
                'pedal_to_stepped_partition_before_mm':pedal_clearances(old_items),
                'pedal_to_stepped_partition_after_mm':pedal_clearances(items),
                'cad_validation':M.verify(items,bike),'pose':fit['translation_mm'],
                'yaw_degrees':33,'full_crank_rotation_verified':False,'insertion_path_verified':False,
                'real_bicycle_fit_verified':False,'future_drawers_added':False}
    render_plan(items,validation);render_cutaway(items)
    asm=cq.Assembly(name='Cabinet_v11')
    for v in items+bike:
        if v['group']!='illustration':asm.add(v['shape'],name=v['name'],color=cq.Color(*G.colors[v['kind']]))
    step=O/'Cabinet_v11.step';asm.export(str(step))
    with zipfile.ZipFile(O/'Cabinet_STEP_v11.zip','w',zipfile.ZIP_DEFLATED) as z:z.write(step,step.name)
    (O/'validation.json').write_text(json.dumps(validation,indent=2)+'\n')
    for p in O.glob('*.png'):Image.open(p).load()
    print(json.dumps(validation,indent=2),flush=True)
