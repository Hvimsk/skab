"""Simplified drop-bar bicycle solids; upright transformation is explicit.

Riding coordinates: x forward, y lateral, z up. Rear axle at (0,0,R).
Rear wheel remains down and front wheel rises when parked upright.
"""
import math
import numpy as np
import cadquery as cq

def make_bicycle(p):
    parts=[]; R=p['wheel_outer_diameter_mm']/2; wb=p['wheelbase_mm']
    def add(name,shape,kind='bike_frame'):
        assert shape.isValid(), name
        parts.append(dict(name='bike_'+name,shape=shape,kind=kind,group='bicycle_illustration'))
    def rod(name,a,b,r,kind='bike_frame'):
        vec=cq.Vector(*b)-cq.Vector(*a)
        add(name,cq.Solid.makeCylinder(r,vec.Length,cq.Vector(*a),vec.normalized()),kind)
    def ring(name,radius,inner,depth,centre,kind):
        x,y,z=centre
        a=cq.Solid.makeCylinder(radius,depth,cq.Vector(x,y-depth/2,z),cq.Vector(0,1,0))
        b=cq.Solid.makeCylinder(inner,depth+2,cq.Vector(x,y-depth/2-1,z),cq.Vector(0,1,0))
        add(name,a.cut(b),kind)
    for n,x in enumerate([0,wb]):
        tr=p['tyre_width_mm']/2
        add(f'tyre_{n}',cq.Solid.makeTorus(R-tr,tr,(x,0,R),(0,1,0)),'tyre')
        ring(f'rim_{n}',R-32,R-56,25,(x,0,R),'bike_frame')
        rod(f'hub_{n}',(x,-42,R),(x,42,R),16,'alloy')
        ring(f'disc_{n}',80,63,3,(x,-45,R),'alloy')
        for j in range(20):
            a=2*math.pi*j/20
            rod(f'spoke_{n}_{j}',(x,(-1)**j*24,R),(x+(R-54)*math.cos(a),0,R+(R-54)*math.sin(a)),1.1,'spoke')
    rear=(0,0,R); front=(wb,0,R); bb=(410,0,280)
    seat=(330,0,790); headlow=(870,0,650); headtop=(840,0,820)
    for name,a,b,r in [('seat_tube',bb,seat,18),('top_tube',seat,headtop,19),('down_tube',bb,headlow,23),('head_tube',headlow,headtop,21)]: rod(name,a,b,r)
    for side in [-1,1]:
        ry=(0,side*34,R); by=(410,side*24,280); sy=(330,side*13,790)
        rod(f'chainstay_{side}',ry,by,10); rod(f'seatstay_{side}',ry,sy,9)
        rod(f'fork_{side}',(headlow[0],side*15,headlow[2]),(wb,side*36,R),12)
    saddle_z=p['saddle_top_above_ground_mm']
    rod('seatpost',seat,(290,0,saddle_z-22),13)
    # Elliptical saddle: top precisely at the user-supplied riding saddle height.
    add('saddle',cq.Workplane('XY').ellipse(135,72).extrude(17).translate((315,0,saddle_z-17)).val(),'tyre')
    bar_z=p['handlebar_top_above_ground_mm']; half=p['handlebar_outer_width_mm']/2-8
    rod('steerer',headtop,(830,0,bar_z-38),15)
    rod('stem',(830,0,bar_z-38),(950,0,bar_z-8),15)
    rod('bar_top',(950,-half,bar_z-8),(950,half,bar_z-8),8,'tyre')
    for side in [-1,1]:
        # Rounded drop profile approximated by short tangent segments.
        pts=[(950,side*half,bar_z-8),(995,side*half,bar_z-15),(1030,side*half,bar_z-45),
             (1030,side*half,bar_z-95),(1005,side*half,bar_z-132),(960,side*half,bar_z-145),
             (920,side*half,bar_z-145)]
        for j,(a,b) in enumerate(zip(pts[:-1],pts[1:])): rod(f'drop_{side}_{j}',a,b,8,'tyre')
        rod(f'hood_{side}',(995,side*(half-5),bar_z-20),(1000,side*(half-5),bar_z+28),11,'tyre')
    # Cranks and two small platform envelopes; 360 mm outer span is assumed.
    ring('chainring',98,85,6,(410,52,280),'alloy')
    for side in [-1,1]:
        end=(410+side*155,side*70,280-60*side)
        rod(f'crank_{side}',(410,side*70,280),end,10)
        outer=p['pedal_outer_width_mm']/2
        start_y=85 if side==1 else -outer
        add(f'pedal_{side}',cq.Workplane('XY').box(70,outer-85,18,centered=False).translate((end[0]-35,start_y,end[2]-9)).val(),'tyre')
    rod('chain_top',(0,53,R+35),(410,53,375),2,'alloy')
    rod('chain_bottom',(0,53,R-35),(410,53,185),2,'alloy')
    # First rotate around rear axle so the front wheel is above it. Then put
    # the wheel plane along cabinet depth; finally yaw towards the cut corner.
    yaw=p['placement_yaw_degrees']
    return [dict(v,shape=v['shape'].rotate((0,0,R),(0,1,R),-90).rotate((0,0,0),(0,0,1),90+yaw)) for v in parts]

def sampled_vertices(parts):
    clouds=[]
    for v in parts:
        vertices,_=v['shape'].tessellate(.6,.12)
        clouds.append(np.array([(p.x,p.y,p.z) for p in vertices]))
    return np.vstack(clouds)

def place_in_bay(parts,left,right,depth,corner_x,corner_y,panel=18,back=9):
    """Find a static translation for the ILLUSTRATIVE geometry only.

    Test sampled actual solids against inner side, back, front and chamfer planes.
    This is not an insertion-path, rack, hinge or real-bicycle clearance check.
    """
    v=sampled_vertices(parts); xy=v[:,:2]; normal=math.hypot(corner_x,corner_y)
    # Rear slope plane: cy*(right-cx) - cy*x - cx*y >= panel*normal.
    minx,maxx=xy[:,0].min(),xy[:,0].max(); miny,maxy=xy[:,1].min(),xy[:,1].max()
    xlo=left+panel-minx; xhi=right-panel-maxx
    ylo=-depth-miny; yhi=-back-maxy
    if xlo>xhi: raise ValueError('Illustrative bicycle exceeds the bay width')
    # Never shrink the bicycle to make a render fit. Permit an explicitly reported
    # front overhang if depth is insufficient, while keeping it clear of the walls.
    ylo=min(ylo,yhi)-100
    best=None
    for x in np.linspace(xlo,xhi,35):
        for y in np.linspace(ylo,yhi,35):
            q=xy+[x,y]
            wall_clear=min((q[:,0]-left-panel).min(),(right-panel-q[:,0]).min(),
                      (-back-q[:,1]).min(),
                      ((corner_y*(right-corner_x)-corner_y*q[:,0]-corner_x*q[:,1])/normal-panel).min())
            front_clear=float((q[:,1]+depth).min())
            if wall_clear>=4:
                score=(min(front_clear,4),wall_clear)
                if best is None or score>best[0]: best=(score,float(x),float(y),float(wall_clear),front_clear)
    if best is None: raise ValueError('Illustrative bicycle cannot be placed clear of the walls')
    dz=panel+2
    placed=[dict(v,shape=v['shape'].translate((best[1],best[2],dz))) for v in parts]
    return placed,{'static_sampled_minimum_clearance_mm':round(min(best[3],best[4]),1),
                   'model_fits_within_carcass':best[4]>=0,
                   'model_protrusion_past_carcass_front_mm':round(max(0,-best[4]),1),
                   'rear_axle_x_mm':round(best[1],1),'rear_axle_y_mm':round(best[2],1),
                   'floor_contact_z_mm':dz,'envelope_width_mm':round(maxx-minx,1),
                   'envelope_depth_mm':round(maxy-miny,1),'model_height_mm':round(v[:,2].max()-v[:,2].min(),1),
                   'real_bicycle_fit_verified':False,'insertion_path_verified':False}
