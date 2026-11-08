"""Static width/yaw search for the unchanged approximate v0.8 bicycle.

Dimensions in mm. Every orientation is tested against five inner planes,
including the chamfer and the inside of the closed door at y=-982.
"""
from pathlib import Path
import sys,json,math
import numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import linprog
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'design_v08'))
from bicycle import make_bicycle,sampled_vertices

def solve(points,width,wall_margin=4):
    left=2700-width;right=2700;cx=280;cy=340;normal=math.hypot(cx,cy)
    nx=cy/normal;ny=cx/normal
    low=points.min(axis=0);high=points.max(axis=0)
    # x bounds from side walls; maximise y to minimise the front projection.
    lo=left+18+wall_margin-low[0];hi=right-18-wall_margin-high[0]
    if lo>hi:return None
    bound=-9-wall_margin-high[1]
    slant=nx*(right-cx)-18-wall_margin-np.max(points@np.array([nx,ny]))
    result=linprog([0,-1],A_ub=[[0,1],[nx,ny]],b_ub=[bound,slant],bounds=[(lo,hi),(None,None)],method='highs')
    if not result.success:return None
    x,y=result.x
    clear=y+low[1]+982
    return {'translation_mm':[round(float(x),3),round(float(y),3)],
            'front_clearance_to_closed_door_mm':round(float(clear),3),
            'front_overlap_mm':round(max(0,float(-clear)),3),
            'width_envelope_mm':round(float(high[0]-low[0]),3),
            'depth_envelope_mm':round(float(high[1]-low[1]),3),
            'fits_without_hardware':bool(clear>=0)}

def run():
    p=json.loads((ROOT/'design_v08'/'parameters.json').read_text())['bicycle']
    p['placement_yaw_degrees']=0
    allpoints=sampled_vertices(make_bicycle(p))[:,:2]
    points=allpoints[ConvexHull(allpoints).vertices]
    out={'status':'Approximate bicycle only. No rack, hinges, steering changes or insertion path.',
         'closed_door_inner_plane_y_mm':-982,'back_inner_plane_y_mm':-9,
         'available_depth_mm':973,'side_back_chamfer_margin_mm':4,'yaw_step_degrees':0.5,
         'bicycle_unchanged_from_v08':True,'results':{}}
    for width in [600,650,700]:
        best=None;selected={}
        for angle in np.arange(-180,180,.5):
            t=math.radians(angle);rot=np.array([[math.cos(t),math.sin(t)],[-math.sin(t),math.cos(t)]])
            result=solve(points@rot,width)
            if result is None:continue
            result['yaw_degrees']=float(angle)
            if angle in [0,10,15,20,25,30]:selected[str(angle)]=result
            # Prefer less rotation if identical clearances are possible.
            if best is None or (result['front_clearance_to_closed_door_mm'],-abs(angle))>(best['front_clearance_to_closed_door_mm'],-abs(best['yaw_degrees'])):best=result
        out['results'][str(width)]={'clear_width_mm':width-36,'best_static_result':best,'selected_angles':selected}
    target=ROOT/'deliverables'/'v09';target.mkdir(exist_ok=True,parents=True)
    (target/'width_fit_analysis.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2),flush=True)
    return out
if __name__=='__main__':run()
