'''Blender studio from the actual source-pinned native renderer (dec26-native-assembly-renderer/render_native.py). Same mesh and provenance gates; V5 lighting/camera/quality refinements only. No generated imagery or mesh edits.'''
import bpy,sys,json,hashlib,math,argparse
from pathlib import Path
from mathutils import Vector,Matrix,Euler

a=argparse.ArgumentParser();a.add_argument('--scene',required=True,type=Path);a.add_argument('--out',required=True,type=Path);a.add_argument('--mode',choices=('fast','studio','wire-diagnostic'),default='fast');a.add_argument('--camera',choices=('iso','top','underside','front'));a.add_argument('--width',type=int,default=1440);a.add_argument('--height',type=int,default=1050);a.add_argument('--samples',type=int,default=32);a.add_argument('--threads',type=int,default=3);a.add_argument('--save-blend',action='store_true');args=a.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
scene=json.loads(args.scene.read_text());root=Path(scene['source_root']).resolve();out=args.out.resolve();out.parent.mkdir(exist_ok=True,parents=True)
if not scene['instances']:raise ValueError('no native actual parts in scene')
def digest(p):
 h=hashlib.sha256()
 with open(p,'rb')as f:
  for x in iter(lambda:f.read(2**20),b''):h.update(x)
 return h.hexdigest()
if digest(Path(scene['registry']))!=scene['catalog_sha256']:raise ValueError('scene catalog changed since explicit review; rebuild scene from current registry')
# Validate original source, evidence and generated mesh hashes again at render time.
seen={}
for x in scene['instances']:
 if x['status'] in ('obsolete','pending','superseded','missing'):raise ValueError('unrenderable '+x['id'])
 for s in [x['source'],*x['evidence']]:
  p=(root/s['path']).resolve();assert root in p.parents and p.is_file(),('missing source',s['path']);key=str(p)
  if key not in seen:seen[key]=digest(p)
  if seen[key]!=s['sha256']:raise ValueError('native source changed '+s['path'])
 mesh=Path(x['mesh_file']).resolve();key=str(mesh)
 if key not in seen:seen[key]=digest(mesh)
 if seen[key]!=x['mesh_info']['mesh_sha256']:raise ValueError('tessellated source changed '+str(mesh))
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
mats={};templates={};objects=[]
def mat(x):
 rgb=x['rgb'];kind=x['material'];wire=args.mode=='wire-diagnostic'
 # Diagnostic intentionally brighter actual CAD face colors, no image generation or geometry modification.
 if wire and x['role']=='case':rgb=[130,156,164]
 if wire and x['role']=='wire':rgb=[232,139,70]
 key=tuple(rgb)+(kind,wire)
 if key in mats:return mats[key]
 m=bpy.data.materials.new(kind+' '+str(rgb));m.diffuse_color=tuple(v/255 for v in rgb)+(1,);m.use_nodes=True;n=m.node_tree.nodes.get('Principled BSDF');n.inputs['Base Color'].default_value=tuple((v/255)**2.2 for v in rgb)+(1,);n.inputs['Roughness'].default_value=.38;n.inputs['IOR'].default_value=1.49
 if kind=='metal':n.inputs['Metallic'].default_value=.82;n.inputs['Roughness'].default_value=.23
 if kind=='transparent':n.inputs['Base Color'].default_value=(.95,.87,.64,1);n.inputs['Transmission Weight'].default_value=.92;n.inputs['Roughness'].default_value=.13
 mats[key]=m;return m
for p in scene['instances']:
 path=Path(p['mesh_file']);m=mat(p);key=(str(path),m.name)
 if key in templates:o=templates[key].copy();bpy.context.collection.objects.link(o)
 else:
  bpy.ops.wm.stl_import(filepath=str(path));o=bpy.context.object;o.data.materials.clear();o.data.materials.append(m);templates[key]=o
 o.name=p['label'];actual=Vector(p['translation_mm']);explode=Vector(p['explode_mm']);rot=Euler(tuple(math.radians(x) for x in p['rotation_xyz_deg']),'XYZ');o.matrix_world=Matrix.Translation(actual+explode)@rot.to_matrix().to_4x4()
 o['native_source']=p['source']['path'];o['native_source_sha256']=p['source']['sha256'];o['pose_scope']=p['pose_class'];o['review_scope']=p['scope'];objects.append(o)
bpy.context.view_layer.update();vertices=[o.matrix_world@Vector(v) for o in objects for v in o.bound_box];lo=Vector(tuple(min(v[i] for v in vertices) for i in range(3)));hi=Vector(tuple(max(v[i] for v in vertices) for i in range(3)));span=max(hi-lo);center=(lo+hi)/2
assert span>0;parent=bpy.data.objects.new('Visual framing only; native geometry unchanged',None);bpy.context.collection.objects.link(parent)
for o in objects:o.parent=parent
parent.scale=(1/span,)*3;parent.location=(-center.x/span,-center.y/span,-lo.z/span+.025);bpy.context.view_layer.update();ctr=Vector((0,0,(hi.z-lo.z)/span/2+.025));camname=args.camera or scene['camera'];camera_vec={'iso':(1.15,-2.35,2.12),'top':(0,-.001,3),'underside':(.55,-.8,-2.0),'front':(0,-3,.12)}[camname]
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.camera_add(location=ctr+Vector(camera_vec));cam=bpy.context.object;aim(cam,ctr);cam.data.type='ORTHO';bpy.context.view_layer.update();inv=cam.matrix_world.inverted();coords=[inv@(o.matrix_world@Vector(v)) for o in objects for v in o.bound_box];dx=max(v.x for v in coords)-min(v.x for v in coords);dy=max(v.y for v in coords)-min(v.y for v in coords);cam.data.ortho_scale=max(dx,dy*args.width/args.height)*1.12
sc=bpy.context.scene;sc.camera=cam;sc.render.resolution_x=args.width;sc.render.resolution_y=args.height;sc.render.resolution_percentage=100;sc.render.image_settings.file_format='PNG';sc.render.filepath=str(out);sc.render.threads_mode='FIXED';sc.render.threads=args.threads
if args.mode in ('fast','wire-diagnostic'):
 sc.render.engine='BLENDER_WORKBENCH';sh=sc.display.shading;sh.light='STUDIO';sh.color_type='MATERIAL';sh.show_shadows=True;sh.show_cavity=True;sh.cavity_type='BOTH';sh.curvature_ridge_factor=1.5;sh.curvature_valley_factor=1.3;sh.show_specular_highlight=True;sh.show_object_outline=args.mode=='wire-diagnostic';sh.background_type='WORLD';sc.world.color=(.22,.25,.28) if args.mode=='wire-diagnostic' else (.12,.15,.18);sc.view_settings.view_transform='Standard'
else:
 sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=args.samples;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.025;sc.cycles.use_denoising=False;sc.cycles.max_bounces=10;sc.cycles.transmission_bounces=6
 # A ground plane for upper views only. Underside view gets unobstructed actual geometry and dedicated below lights.
 if camname!='underside':
  bpy.ops.mesh.primitive_plane_add(size=100,location=(0,0,0));floor=bpy.context.object;floor.data.materials.append(mat({'rgb':[190,196,202],'material':'plastic','role':'floor'}))
 def light(name,pos,power,size,col):
  d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=col;o=bpy.data.objects.new(name,d);bpy.context.collection.objects.link(o);o.location=pos;aim(o,ctr)
 sign=-1 if camname=='underside' else 1
 light('Large key',(-1.4,-1.4,2.4*sign),145,1.5,(1,.94,.85));light('Cool fill',(1.6,-.5,1.6*sign),110,1.3,(.78,.88,1));light('Rim',(0,1.8,1.8*sign),155,1.2,(1,.97,.88));sc.world.use_nodes=True;bg=sc.world.node_tree.nodes.get('Background');bg.inputs[0].default_value=(.32,.37,.43,1);bg.inputs[1].default_value=.42;sc.view_settings.view_transform='AgX'
# Metadata included in Blender source scene; no assembly certification generated.
sc['native_scope']=scene['scope'];sc['assembly_fit_certified']=False;sc['catalog_sha256']=scene['catalog_sha256'];sc['native_instance_count']=len(objects)
if args.save_blend:bpy.ops.wm.save_as_mainfile(filepath=str(out.with_suffix('.blend')))
bpy.ops.render.render(write_still=True)
# Sidecar metadata deliberately strips private absolute source root but records exact scene hash.
(out.with_suffix('.render.json')).write_text(json.dumps(dict(mode=args.mode,camera=camname,scene_sha256=digest(args.scene),scope=scene['scope'],variant=scene['variant'],instance_count=len(objects),triangles_instances=scene['triangles_instances'],native_mesh_only=True,assembly_fit_certified=False,transparent_studio=args.mode=='studio',render_denoising=False,camera_vector=camera_vec,orthographic_scale=float(cam.data.ortho_scale),native_framing_span_mm=float(span),note='Workbench fast/diagnostic is opaque material shading; Cycles true transmission; no image generation or geometric alteration.'),indent=2))
