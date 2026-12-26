#!/usr/bin/env python3
"""Exact source-only local replay of cold Macro15 paired roof interference.
Authentic cold producer STEP is read only for independent native material
comparison/collision proof; local source blank and cutters are regenerated.
Never changes complete body or a previously pinned source stage.
"""
import argparse,hashlib,json,os,sys,tempfile,math
from dataclasses import asdict
from pathlib import Path
import cadquery as cq
from merged_roof import tool,STATIONS,RAMP_STATIONS,FLOOR_Z

V=cq.Vector
BASE='7943b6cb7523f977fca008e6e2e74c3a9dc71219'
SOURCE_DIGEST='5dc9874fcc0fc0ba30a45dfcaddb11b93be9eb03eb34d116dafa57a25509bdf7'
CROP=(-16.7,9.3,-83.7,-67.7,-.05,18.2)
TOL=1e-5

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def dir_digest(r):
    h=hashlib.sha256()
    for p in sorted(r.rglob('*.py')):
        if '__pycache__' not in p.parts:h.update(str(p.relative_to(r)).encode()+b'\0'+p.read_bytes()+b'\0')
    return h.hexdigest()

def vol(q):return sum(x.Volume() for x in q.Solids())
def bounds(q):
    b=q.BoundingBox();return [b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax]
def box(x0,x1,y0,y1,z0,z1):return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def intersects(a,b):
    x,y=bounds(a),bounds(b);return all(x[i]<=y[i+3]+1e-6 and y[i]<=x[i+3]+1e-6 for i in range(3))
def co(a,b):return vol(a.intersect(b)) if intersects(a,b) else 0.
def difference(a,b):return {'a_minus_b_mm3':vol(a.cut(b)),'b_minus_a_mm3':vol(b.cut(a)),'absolute_total_volume_difference_mm3':abs(vol(a)-vol(b))}
def one(q,name):
    if not q.isValid() or len(q.Solids())!=1:raise ValueError(f'{name} invalid or not one solid: {len(q.Solids())}')
    return q

def ld(p):return cq.importers.importStep(str(p)).val()

def write(p,data):p.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--checkout',required=True,type=Path);ap.add_argument('--cold-output',required=True,type=Path)
    ap.add_argument('--pending-route-audit',required=True,type=Path);ap.add_argument('--pending-native-dir',required=True,type=Path)
    ap.add_argument('--variant',choices=('paired','ramp'),default='paired');ap.add_argument('--local-checkpoint',type=Path,help='Optional previous isolated local BRep replay directory; verify against original cold crop, never use as production source')
    ap.add_argument('--output',required=True,type=Path);a=ap.parse_args()
    if a.local_checkpoint:a.local_checkpoint=a.local_checkpoint.resolve()
    checkout=a.checkout.resolve();cold=a.cold_output.resolve();pending=a.pending_route_audit.resolve();pnd=a.pending_native_dir.resolve();D=a.output.resolve();D.mkdir(parents=True,exist_ok=False)
    CAD=checkout/'cad/v22';S=CAD/'dec26-macro15-latest-cold-source'
    proof=json.loads((cold/'proof.json').read_text());digest=dir_digest(S)
    if proof['source_commit']!=BASE or proof['source_digest']!=SOURCE_DIGEST or digest!=SOURCE_DIGEST or not proof['source_only'] or proof['actual_lower_keys']!=15:raise ValueError('cold source identity mismatch')
    for name in ('case','bottom-cover','battery-door'):
        if sha(cold/(name+'.step'))!=proof['raw'][name]['step_sha256']:raise ValueError('cold native STEP hash mismatch: '+name)
    if sha(cold/'case-PRINT.stl')!=proof['raw']['case']['print_mesh_sha256']:raise ValueError('cold raw print identity mismatch')
    sys.path.insert(0,str(S))
    from narrow_merged import Narrow,Layout,Slack,Battery,Hardware,blank,place,native_hardware,mounts,cylinder,roof_prism,valid,cut,fuse,narrow_shared,col_guide,narrow_row,narrow_branch,service,new_rear_tool
    from native_row_mouth_relief import row_relief,branch_relief
    from natural_manifold_asymmetric import manifold
    from native_clean_ledge import tools as ledge_tools
    from power_relief_candidate import build as power_tools
    from reset_relief_candidate import tool as reset_tool
    from measured_eemb import build as measured_eemb
    from m4_shcs import M4,positive,pose
    from power_holder import holder as positive_power
    sys.path.insert(0,str(CAD/'dec26-hardware-family-review/reset-positive'))
    import reset_positive as RP
    HAR=CAD/'dec26-macro15-removable-sled-power-reset'
    sys.path.insert(0,str(HAR/'source'))
    sys.path.insert(0,str(CAD/'swarm-validation'))
    import raw_check
    p=Narrow();h=Hardware();bp=Battery();L=Layout(width=p.stock_width,back=p.back_y);SL=Slack();by=L.battery_y+SL.battery_shift_y
    keys=[(x,y)for y in (-8,11,30)for x in(-38,-19,0,19,38)]
    clip=box(*CROP);actual=one(ld(cold/'case.step').intersect(clip).clean(),'authentic local BRep')
    source=one(blank(p).intersect(clip).clean(),'native source blank crop')
    rows=[];old=os.getcwd()
    with tempfile.TemporaryDirectory(prefix='local-native-merged-roof-') as tmp:
        w=Path(tmp);os.chdir(w)
        try:
            hw=native_hardware(p)
            # Native chronology of original cold producer. Key negatives are
            # remote from this crop; exact material comparison independently
            # closes this local omission. Rebuild every nearby editable tool.
            original=[('shared trunk',narrow_shared(p)[0])]+list(hw.items())
            original += [('column '+str(x),col_guide(x,p))for x in(-38,-19,0,19,38)]
            original += [('row '+str(y),narrow_row(y,p))for y in(-8,11,30)]
            original += [('branch '+str((x,y)),narrow_branch(x,y,p))for x,y in keys]
            original += [('legacy service '+str(i),t)for i,t in enumerate(service(p))]
            original += [('native M4 '+str((x,y)),new_rear_tool(bp,h).translate((x,y-bp.screw_y,0)))for x,y in mounts(p)]
            t=roof_prism(-22,-8,-71,0,4.5,4);r=.8;z=1.05
            bell=valid(fuse(cq.Solid.makeCylinder(r,z+.1,V(-11.7,-68.65,-.1)),cq.Solid.makeCone(r,.02,r-.02,V(-11.7,-68.65,z))).clean(),'source entry bell')
            throat=valid(cut(valid(fuse(t,bell).clean(),'source native throat'),hw['battery_latch']),'source latch exclusion')
            pt=power_tools();reset=reset_tool()
            later=[('throat',throat),('manifold',manifold())]+[('row mouth '+str(y),row_relief(y,p))for y in (-8,11,30)]+[('branch relief '+str((x,y)),branch_relief(x,y,p))for x,y in keys]+[('clean ledge',valid(fuse(*ledge_tools()).clean(),'source ledge'))]+list(pt.items())+[('reset raceway',reset)]
            for i,(name,t)in enumerate(original+later if not a.local_checkpoint else []):
                if not intersects(t,clip):continue
                # Later source tools in canonical producer use a same-run STEP reparse.
                if i>=len(original):
                    f=w/(str(i)+'.step');cq.exporters.export(t,str(f));t=one(ld(f),name+' STEP parse')
                before=vol(source);source=one(source.cut(t).clean(),'source '+name);v=before-vol(source)
                rows.append({'stage':name,'removed_local_mm3':v});print(name,v,flush=True)
            if a.local_checkpoint:source=one(ld(a.local_checkpoint.resolve()/'native-source-local.step'),'checkpoint regenerated source')
            print('checking prior material equivalence',flush=True)
            eq0=difference(actual,source)
            if max(eq0['a_minus_b_mm3'],eq0['b_minus_a_mm3'])>=1e-5 or eq0['absolute_total_volume_difference_mm3']>=1e-4:raise ValueError(f'local source equivalence failed {eq0}')
            print('native candidate cut',eq0,flush=True)
            stations=STATIONS if a.variant=='paired' else RAMP_STATIONS
            T=tool(stations);an=one(actual.cut(T).clean(),'actual local corrected');sn=one(source.cut(T).clean(),'source local corrected')
            print('native removed delta',flush=True)
            removed=one(source.cut(sn).clean(),'native removed delta');print('corrected equivalence',flush=True);eq1=difference(an,sn)
            if max(eq1['a_minus_b_mm3'],eq1['b_minus_a_mm3'])>=1e-5 or eq1['absolute_total_volume_difference_mm3']>=1e-4:raise ValueError(f'corrected source equivalence failed {eq1}')
            print('basic guards',eq1,flush=True)
            rb=bounds(removed);tb=bounds(T)
            # No additions; no change below the .8mm floor, all existing cavities remain open.
            added=vol(sn.cut(source));assert added<TOL
            floor_guard=box(CROP[0],CROP[1],CROP[2],CROP[3],CROP[4],FLOOR_Z-.01)
            floor_delta=co(removed,floor_guard);assert floor_delta<TOL
            old_service=service(p)[0];old_bypass=pt['reset-bypass']
            connections={}
            for name,original_void in [('service',old_service),('reset-bypass',old_bypass),('battery-positive-exit',pt['battery-positive-exit']),('reset-raceway',reset)]:
                loc=original_void.intersect(clip)
                connections[name]={'old_void_material_overlap_mm3':co(source,loc),'new_void_material_overlap_mm3':co(sn,loc),'new_cutter_common_with_old_void_mm3':co(T,original_void)}
                assert connections[name]['new_void_material_overlap_mm3']<=connections[name]['old_void_material_overlap_mm3']+TOL
            assert min(connections[n]['new_cutter_common_with_old_void_mm3']for n in ('service','reset-bypass'))>1.0
            # Verify strip actual geometric material at X=0 interior and predicted Y bounds.
            strip=box(-.05,.05,-74.59,-74.21,1.29,1.31)
            strip_before=co(source,strip);strip_after=co(sn,strip)
            assert strip_before>0 and strip_after<TOL
            # True complete source mount/socket guard and key-marker region are untouched.
            mount_guard={str((x,y)):co(T,cylinder(6,14 if x==44.5 else 12,x,y,0))for x,y in mounts(p)+[(44.5,-53.5)]}
            markers=cq.Compound.makeCompound([cq.Solid.makeCylinder(.025,.5,V(x-.635,y+3.81,2.2))for x,y in keys]);key_region=box(-70,70,-40,50,0,18)
            col_guard=cq.Compound.makeCompound([cq.Solid.makeCylinder(.4,66.4,V(x-6.9,-30.4,1.3),V(0,1,0))for x in(-38,-19,0,19,38)])
            guards={'mounts':mount_guard,'key_marker_overlap_mm3':co(T,markers),'key_region_overlap_mm3':co(T,key_region),'key_region_distance_mm':T.distance(key_region),'five_column_guard_overlap_mm3':co(T,col_guard)}
            assert max(mount_guard.values())<TOL and max(guards[k] for k in ('key_marker_overlap_mm3','key_region_overlap_mm3','five_column_guard_overlap_mm3'))<TOL
            # Exact receiving cavity distances: the correction must not open or
            # modify actual source hardware receiving surfaces (original wire tools excepted).
            print('hardware void guards',flush=True)
            hardware_voids={n:{'removed_material_overlap_mm3':co(removed,q),'new_cutter_void_overlap_mm3':co(T,q),'removed_distance_to_void_mm':removed.distance(q)}for n,q in hw.items()}
            # Key physical source positives and matching cold cover/door.
            measured=measured_eemb();obs={'source-pack':place(measured['pack'],L.battery_x,by,-90,0),'source-pack-clearance':place(measured['clearance'],L.battery_x,by,-90,0),
                 'source-reset-holder':place(RP.holder(),L.reset_x,L.reset_y+SL.reset_shift_y,270),
                 'source-power-holder':place(positive_power().rotate((0,0,0),(1,0,0),-90),L.power_x,L.front,0,L.power_z),
                 'cold-cover':ld(cold/'bottom-cover.step'),'cold-door':ld(cold/'battery-door.step')}
            # The pending independent route proof includes conservative continuous
            # movement and positives; original shape inputs are only audited, never used to edit.
            pending_shapes={}
            for name in ('withdrawal','main','keeper','female-housing','female-metal','moving-board','male-housing','male-metal','sled-screws'):
                f=pnd/(name+'.step');q=ld(f);assert q.isValid();obs['pending-'+name]=q;pending_shapes[name]=sha(f)
            print('positive hardware guards',flush=True)
            hardware={name:{'new_tool_overlap_mm3':co(T,q),'removed_material_overlap_mm3':co(removed,q),'removed_material_distance_mm':removed.distance(q)}for name,q in obs.items()}
            # Historical and pending five wire guards regenerated from their own
            # source-authored points. Confirm recorded lengths and bends exactly.
            (w/'power-harness').mkdir(exist_ok=True)
            from wire_geometry_helper import native_path,sweep
            historical_path=HAR/'audit/mechanical-removable-sled-power-reset-candidate.json'
            hist=json.loads(historical_path.read_text())['paths'];new=json.loads(pending.read_text())['new']
            print('wire guard replay',flush=True)
            wires={}
            for scope,paths,length_key,radius_key in [('historical',hist,'native_length_mm','min_radius_mm'),('pending',new,'length_mm','min_bend_radius_mm')]:
                for n,row in paths.items():
                    w1,r1=native_path(row['points'],2.);length=w1.Length();radius=min(r1)
                    assert abs(length-row[length_key])<1e-6 and abs(radius-row[radius_key])<1e-6,(scope,n,length,radius)
                    print(scope,n,flush=True)
                    g=sweep(w1,.4);oldov=co(actual,g);newov=co(an,g)
                    wires[scope+'/'+n]={'length_mm':length,'minimum_bend_radius_mm':radius,'guard_OD_mm':.8,'prior_local_body_guard_overlap_mm3':oldov,'corrected_local_body_guard_overlap_mm3':newov,'newly_removed_material_guard_overlap_mm3':co(removed,g)}
                    assert newov<=oldov+TOL
            # Explicit guard check: extra material removal must not touch any actual hardware positive.
            assert max(v['removed_material_overlap_mm3']for v in hardware.values())<TOL
            assert all(v['corrected_local_body_guard_overlap_mm3']<TOL for v in wires.values())
            report={'scope':'Exact regenerated source-native local representative from actual cold producer, corrected raceway roof only; actual authenticated cold STEP used for separate read-only local material proof. No full-body edit, manufacturing release or installed wire certification.',
               'source_commit':BASE,'source_digest':digest,'case_step_sha256':sha(cold/'case.step'),'case_print_stl_sha256':sha(cold/'case-PRINT.stl'),'cold_proof_sha256':sha(cold/'proof.json'),
               'crop_xyz_bounds_mm':bounds(clip),'prior_source_material_equivalence':eq0,'corrected_source_material_equivalence':eq1,
               'prior_source_volume_mm3':vol(source),'corrected_source_volume_mm3':vol(sn),'removed_material_mm3':vol(removed),'added_material_mm3':added,'removed_bounds_xyz_mm':rb,'new_cutter_bounds_xyz_mm':tb,'below_floor_removed_mm3':floor_delta,
               'variant':a.variant,'stations':[asdict(s)for s in stations],'floor_mm':FLOOR_Z,'source_local_cuts':rows,'old_cavity_connectivity':connections,'strip_exact_test':{'box_xyz_bounds_mm':bounds(strip),'prior_material_mm3':strip_before,'corrected_material_mm3':strip_after},'protected_guards':guards,'hardware_receiving_cavity_checks':hardware_voids,'hardware_positive_checks':hardware,'historical_route_audit_sha256':sha(historical_path),'pending_route_audit_sha256':sha(pending),'pending_positive_step_sha256':pending_shapes,'actual_wire_guard_checks':wires,'raw':{}}
            for name,shape in [('source-before',source),('source-after',sn),('actual-before',actual),('actual-after',an)]:
                step=D/(name+'.step');raw=D/(name+'.stl');cq.exporters.export(shape,str(step));shape.exportStl(str(raw),.015,.08,relative=False)
                a0=raw_check.audit(raw,1);a0['input']=raw.name;assert a0['passed'],(name,a0)
                report['raw'][name]={'step_sha256':sha(step),'raw_mesh':a0}
            for name,shape in [('merged-roof-tool',T),('removed-native-delta',removed)]:cq.exporters.export(shape,str(D/(name+'.step')))
            write(D/'native-merge-roof-proof.json',report);print('local exact native proof passed',eq0,eq1,vol(removed),flush=True)
        finally:os.chdir(old)

if __name__=='__main__':main()
