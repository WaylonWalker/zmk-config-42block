"""Render the exact source-native Macro15 margin V2 wire sequence.
All conductors are sampled from native CAD centerlines. Background contours
come from the actual source-produced case STL and native female metal/pack
STEP sections. No source owner photos, no AI image or invented terminal view.
"""
from pathlib import Path
import os,sys,json,math,hashlib,textwrap,html
import numpy as np,cadquery as cq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.collections import LineCollection
from matplotlib.patches import Circle,Rectangle,Polygon
from matplotlib.lines import Line2D
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
ROOT=Path(__file__).resolve().parent
CAD=Path(os.environ.get('SOURCE_CHECKOUT',ROOT.parent/'variant-t3-source')).resolve()/'cad/v22'
MATRIX=Path(os.environ.get('MATRIX_OUTPUT',ROOT.parent/'macro15-removable-matrix/margin-v2/actual')).resolve()
POWER=Path(os.environ.get('WITHDRAWAL_OUTPUT',ROOT.parent/'sled-withdrawal-repair/native')).resolve()
COLD=Path(os.environ.get('COLD_OUTPUT',ROOT.parent/'overnight-proof/macro15')).resolve()
OUT=Path(os.environ.get('GUIDE_OUTPUT',ROOT/'guide')).resolve();OUT.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(CAD/'dec26-macro15-direct-ref13-matrix/source'))
from matrix_native_witness import native_path
from diode_1n4148_native import parts,Diode
NAMES=['row-1','row-2','row-3','column-1','column-2','column-3','column-4','column-5','battery-negative-direct','battery-positive-feed','switch-positive-return','reset-RST','reset-GND']
titles=['Front row → D16','Middle row → D10','Rear row → D8','Column 1 → D2','Column 2 → D3','Column 3 → D4','Column 4 → D5','Column 5 → D6','Battery negative → B−','Battery positive → switch','Switched positive → B+','Reset button → RST','Reset button → GND']
pin_map={'row-1':'D16','row-2':'D10','row-3':'D8','column-1':'D2','column-2':'D3','column-3':'D4','column-4':'D5','column-5':'D6','battery-negative-direct':'B−','switch-positive-return':'B+','reset-RST':'RST','reset-GND':'GND'}
pindata={n:json.loads((MATRIX/(n+'.json')).read_text())for n in NAMES[:8]}
power=json.loads((POWER/'final-audit.json').read_text())['new']
def section_mesh(path,z):
 dtype=np.dtype([('n','<f4',(3,)),('v','<f4',(3,3)),('attr','<u2')]);T=np.fromfile(path,dtype=dtype,offset=84)['v'].astype(float);T=T[(T[:,:,2].min(1)<z)&(T[:,:,2].max(1)>z)];L=[]
 for t in T:
  p=[]
  for a,b in zip(t,np.roll(t,-1,axis=0)):
   if (a[2]<z)!=(b[2]<z):p.append((a+(b-a)*(z-a[2])/(b[2]-a[2]))[:2])
  if len(p)==2:L.append(p)
 return L
def section_native(path,z):
 s=cq.importers.importStep(str(path)).val()if isinstance(path,Path)else path
 q=cq.Workplane('XY',origin=(0,0,z)).newObject([s]).section().val();ls=[]
 for e in q.Edges():
  pts,_=e.sample(.06);ls.append([p.toTuple()[:2]for p in pts])
 return ls
def sample(edges):
 q=[]
 for e in edges:
  p,_=e.sample(.08);q.extend([x.toTuple()for x in p])
 return np.asarray(q)
routes={}
for n in NAMES:
 a=pindata[n] if n in pindata else power[n]
 points=a['points'];w,_=native_path(points,1.6 if n in pindata else 2.)
 expected=a['main_mm']if n in pindata else a['length_mm'];assert abs(w.Length()-expected)<1e-7,(n,w.Length(),expected)
 ed=w.Edges();r=dict(full=sample(ed),details=a)
 if n in pindata:
  i=4 if n.startswith('row')else 2;r.update(bare=sample(ed[:i]),flex=sample(ed[i:]),tail=a['source_tail']['xyz'][:2],splice=a['splice_xyz'])
 elif n in pin_map:
  r['tail']=[points[0][0]-.8,points[0][1]]if n=='switch-positive-return'else list(points[-1][:2])
  if n=='battery-negative-direct':r['tail']=[points[-1][0]+.8,points[-1][1]]
  if n.startswith('reset'):r['tail']=[points[-1][0]-.8,points[-1][1]]
 routes[n]=r
# Actual body/metal section evidence; cache one time.
background=section_mesh(COLD/'case.stl',.90013)
tail_lines=section_native(POWER/'female-metal.step',12.)
keep_lines=section_native(POWER/'withdrawal.step',4.)
pack_lines=section_native(POWER/'pack.step',3.)
case_top=section_native(POWER/'new-service-crop.step',12.)
BG='#122430';PANEL='#203846';GRID='#577180';FG='#f1f6f8';MUTED='#b3c9d4';COPPER='#f7bb65';FLEX='#53dae1';WARN='#fd8c77';OLD='#71929f'
def header(fig,k,title,tag='Engineering wiring guide · stationary matrix margin V2'):
 fig.patch.set_facecolor(BG);fig.text(.035,.966,tag,fontsize=9.5,color=MUTED,va='top')
 fig.text(.035,.928,title,fontsize=24,fontweight='bold',color=FG,va='top')
 fig.text(.965,.967,k,color=FLEX,ha='right',va='top',fontsize=10,fontweight='bold')
def text_lines(fig,x,y,txt,width=65,size=12,color=FG,line=.028):
 # Fit measured rendered glyph widths to the actual right margin rather
 # than relying on fixed character counts. This prevents clipped text.
 maxpt=(.958-x)*fig.get_figwidth()*72;prop=FontProperties(family='DejaVu Sans',size=size)
 lines=[]
 for paragraph in txt.split('\n'):
  if not paragraph:lines.append('');continue
  cur=''
  for word in paragraph.split():
   test=(cur+' '+word).strip()
   length=TextPath((0,0),test,size=size,prop=prop).get_extents().width
   if cur and (length>maxpt or len(test)>width):lines.append(cur);cur=word
   else:cur=test
  if cur:lines.append(cur)
 for ln in lines:
  fig.text(x,y,ln,color=color,fontsize=size,va='top');y-=line
 return y
def setup(ax,lim,title=None):
 ax.set_facecolor(PANEL);ax.set_aspect('equal');ax.set_xlim(*lim[:2]);ax.set_ylim(*lim[2:]);ax.grid(alpha=.10,color=GRID);ax.tick_params(colors=MUTED,labelsize=7)
 for sp in ax.spines.values():sp.set_color('#5e7d8a')
 if title:ax.set_title(title,color=FG,fontsize=11,pad=5)
 ax.set_xlabel('X (mm)',color=MUTED,fontsize=7);ax.set_ylabel('Y (mm)',color=MUTED,fontsize=7)
def lines(ax,z,c,lw=.7,alpha=.7):ax.add_collection(LineCollection(z,colors=c,linewidths=lw,alpha=alpha))
def part(ax,p,c,lw=1.8,ls='-',alpha=1):ax.plot(p[:,0],p[:,1],color=c,lw=lw,ls=ls,alpha=alpha,solid_capstyle='round')
def base_plan(ax):
 setup(ax,(-61,58,-93,58),'CAD plan · USB/palm edge at bottom')
 lines(ax,background,OLD,.55,.7);lines(ax,pack_lines,OLD,.7,.7)
 for x in [-38,-19,0,19,38]:ax.text(x,53,f'C{int((x+38)/19)+1}',color=MUTED,fontsize=8,ha='center')
 for y,t in [(-8,'R1'),(11,'R2'),(30,'R3')]:ax.text(52,y,t,color=MUTED,fontsize=8,ha='center')
 ax.set_xlabel('');ax.text(-36,-90,'USB',color=FG,fontsize=8,ha='center',fontweight='bold')
def active_route(ax,n):
 r=routes[n]
 if n in pindata:
  part(ax,r['bare'],COPPER,2.3);part(ax,r['flex'],FLEX,2.3)
  sp=r['splice'];ax.scatter([sp[0]],[sp[1]],marker='D',c='white',edgecolor=BG,s=30,zorder=10)
  for a,b in r['details']['source_branch_points']:ax.plot([a[0],b[0]],[a[1],b[1]],color=COPPER,ls=':',lw=1.6)
 else:part(ax,r['full'],FLEX,2.4)
 if 'tail'in r:
  x,y=r['tail'];ax.add_patch(Circle((x,y),.9,fill=False,ec=FLEX,lw=1.4,zorder=20))
def outline_pins(ax,active=None):
 lines(ax,case_top,OLD,.55,.65);lines(ax,keep_lines,'#78b6bd',.8,.65);lines(ax,tail_lines,'#cddae0',.8,.95)
 for n,r in routes.items():
  if 'tail' not in r:continue
  x,y=r['tail'];name=pin_map.get(n,'')
  if not (ax.get_xlim()[0]<x<ax.get_xlim()[1] and ax.get_ylim()[0]<y<ax.get_ylim()[1]):continue
  if n==active and n in pindata:continue
  c=FLEX if n==active else MUTED;ax.text(x+(-.95 if x<-36 else .95),y+.12,name,color=c,fontsize=7 if n!=active else 9,ha='right'if x<-36 else'left',va='center',fontweight='bold'if n==active else 'normal')
def other_routes(ax,n):
 for k,r in routes.items():
  if k==n:continue
  part(ax,r['full'],OLD,.7,ls='--',alpha=.25)
def save(fig,pdf,fn):
 pdf.savefig(fig,facecolor=BG);fig.savefig(OUT/(fn+'.png'),dpi=130,facecolor=BG);plt.close(fig)
def wire_page(pdf,i,n):
 fig=plt.figure(figsize=(11.7,8.3));header(fig,f'WIRE {i+1:02d} / 13',titles[i])
 ax=fig.add_axes([.07,.12,.47,.72]);base_plan(ax);other_routes(ax,n);active_route(ax,n)
 r=routes[n];d=r['details'];right=fig.add_axes([.57,.48,.38,.36])
 if n in pindata or n in ('battery-negative-direct','reset-RST','reset-GND'):
  setup(right,(-54,-19,-90,-51),'Fixed female tails · actual native metal');outline_pins(right,n);other_routes(right,n);active_route(right,n)
 else:
  setup(right,(-32,34,-89,-61),'Battery/switch area · native geometry')
  lines(right,background,OLD,.65,.7);lines(right,pack_lines,OLD,.8,.7);outline_pins(right,n);other_routes(right,n);active_route(right,n)
  ep=d['points'][-1];right.scatter([ep[0]],[ep[1]],marker='o',s=30,facecolors='none',edgecolors=FLEX,linewidths=1.3);right.text(ep[0]-.7,ep[1]-1.6,'Switch endpoint (nominal)',color=FG,fontsize=7,ha='right')
 if n in pindata:
  x,y=r['tail'];right.annotate(pin_map[n],(x,y),(x+5 if x<-36 else x-5,y+4),color=FLEX,fontsize=11,fontweight='bold',arrowprops={'arrowstyle':'->','color':FLEX})
  s=f"{d['pin']} · {d['gpio']}   |   fixed tail X{x:.2f} Y{y:.2f}"
  fig.text(.57,.423,s,color=FG,fontsize=12,fontweight='bold')
  fig.text(.57,.387,f"24 AWG bare   {d['bare_mm']:.2f} mm",fontsize=12,color=COPPER,fontweight='bold');fig.text(.57,.353,f"30 AWG flex   {d['flex_mm']:.2f} mm",fontsize=12,color=FLEX,fontweight='bold')
  if n.startswith('row'):
   note="1. Lay one copper row bus. Five dotted branch locations are diode-cathode access only; do not join the switch directly to the row."
  else:
   note="1. Lay one copper column bus in the source column guide. Join one verified socket terminal at each of the three keys."
  y0=text_lines(fig,.57,.315,note,57,10.1,line=.024)
  y0=text_lines(fig,.57,y0-.009,"2. Join the insulated flex lead at the white diamond in the manifold. Sleeve the splice and keep it inside its .9 mm CAD guard.",57,10.1,line=.024)
  text_lines(fig,.57,y0-.009,"3. Pre-wire the named stationary female tail with the sled outside the case. Ring out continuity before moving on.",57,10.1,line=.024)
  note2=f"Actual centerline lengths; add measured trim allowance, not dangling service loops. Min modeled bend {d['minimum_bend_radius_mm']:.2f} mm."
 else:
  fig.text(.57,.425,f"Insulated 30 AWG route   {d['length_mm']:.2f} mm",fontsize=13,color=FLEX,fontweight='bold')
  if n.startswith('battery') or n=='switch-positive-return':
   fig.text(.57,.388,'STOP · BATTERY ELECTRICAL RELEASE BLOCKED',color=WARN,fontsize=11,fontweight='bold')
   if n=='battery-negative-direct':note="This is the validated mechanical B− candidate, not an approved header connection. The high crossing stays above the moving PCB."
   elif n=='battery-positive-feed':note="This candidate runs pack positive to one continuity-selected ON switch contact. Do not solder the cell foil or trust wire color alone."
   else:note="This candidate returns the paired ON switch contact to B+. Use a meter to identify the common/throw pair and isolate the unused pin."
   y0=text_lines(fig,.57,.35,note,57,10.1,line=.024)
   text_lines(fig,.57,y0-.008,"Genuine nice!nano guidance prohibits header/socket connections at B±. Identify the actual board and use its approved battery connector method. Keep battery disconnected.",57,10.1,color=WARN,line=.024)
  else:
   note="1. Use a normally-open momentary switch. Meter the actual terminal pair; these source positions are provisional."
   y0=text_lines(fig,.57,.38,note,57,10.1,line=.024)
   text_lines(fig,.57,y0-.008,f"2. Wire the fixed {pin_map[n]} tail. Verify open at rest, continuity only while pressed. Do not use a guessed clone pinout.",57,10.1,line=.024)
  note2=f"CAD route length, not cut length. Minimum modeled bend {d['min_bend_radius_mm']:.2f} mm. Real flex and restraint not verified."
 fig.text(.07,.069,"● Copper bus (amber)   ● Flex (cyan)   ◇ Splice   ··· Diode access   -- Other planned wires",fontsize=8.2,color=MUTED)
 text_lines(fig,.57,.065,note2,75,8.4,MUTED,.016)
 save(fig,pdf,f'{i+1:02d}-{n}')
def overview(pdf):
 fig=plt.figure(figsize=(11.7,8.3));header(fig,'START','Before you cut a wire')
 ax=fig.add_axes([.07,.11,.45,.73]);base_plan(ax)
 for n in NAMES[:8]:
  r=routes[n];part(ax,r['full'],COPPER if n.startswith('row')else FLEX,1.2,alpha=.8)
 fig.text(.55,.82,'Start disconnected',fontsize=17,fontweight='bold',color=WARN)
 y=text_lines(fig,.55,.775,"Unplug USB and remove/disconnect the battery. Never solder a connected lithium cell or short its leads. Install and test the controller by USB only first.",55,11.4,FG,.026)
 fig.text(.55,y-.02,'Gather these parts',fontsize=15,fontweight='bold',color=FG);y-=.055
 y=text_lines(fig,.55,y,"• 15 MX switches, sockets and owner-confirmed 1N4148 axial diodes.\n• Craftwire 24 AWG bare copper (nominal .511 mm).\n• BNTECHGO silicone 30 AWG flexible copper (.255 mm core; CAD assumes .7 mm finished OD).\n• Heat-shrink or safe insulating sleeve; multimeter.",55,11,FG,.025)
 fig.text(.55,y-.014,'Orient using the actual board',fontsize=14,fontweight='bold',color=FG);y-=.05
 y=text_lines(fig,.55,y,"This is the CAD coordinate plan, not a mirrored underside photo. Identify USB/front, C1 and the printed controller pin labels. Male strips move with the PCB; female strips and wires stay fixed.",55,10.9,FG,.024)
 y-=.008
 fig.text(.55,y,'Calibration key test (rear → front)',fontsize=11.5,fontweight='bold',color=FLEX);y-=.027
 for line in ('R3   1   2   3   4   5','R2   Q   W   E   R   T','R1   A   S   D   F   G'):
  fig.text(.55,y,line,fontsize=11.3,color=FG,family='monospace',va='top');y-=.024
 text_lines(fig,.55,y-.014,"BATTERY GATE: genuine nice!nano prohibits B± header/socket connections. Battery wiring is pending actual board verification.",54,10.5,WARN,.023)
 fig.text(.07,.048,"Engineering proof: native guard/body/withdrawal and route pairs passed; no physical solder, diode fit, real controller or printer certificate.",fontsize=9,color=MUTED)
 save(fig,pdf,'00-before-you-start')
def diode_page(pdf):
 fig=plt.figure(figsize=(11.7,8.3));header(fig,'DIODE CHECK','15 diodes · band toward the row')
 ax=fig.add_axes([.07,.49,.86,.31]);ax.set_facecolor(PANEL);ax.set_xlim(0,10);ax.set_ylim(0,3);ax.axis('off')
 ax.plot([.35,2],[1.35,1.35],c=FLEX,lw=3);ax.scatter([2,3.1],[1.35,1.35],c=FG,s=35);ax.plot([2,2.92],[1.35,1.9],c=FG,lw=2);ax.plot([3.1,4.1],[1.35,1.35],c=COPPER,lw=3)
 ax.add_patch(Polygon([[4.1,.85],[4.1,1.85],[5.0,1.35]],closed=True,facecolor='none',edgecolor=FG,lw=2));ax.plot([5,5],[.8,1.9],color=WARN,lw=3);ax.plot([5,9.6],[1.35,1.35],c=COPPER,lw=3)
 for x,t,c in [(.35,'COLUMN (drive)',FLEX),(2.0,'MX switch',FG),(4.1,'A · unbanded',FG),(5.0,'K · stripe',WARN),(7.1,'ROW (input)',COPPER)]:ax.text(x,2.25 if x!=5 else .33,t,color=c,fontsize=11,fontweight='bold')
 ax.annotate('current when key is pressed',xy=(7.1,1.85),xytext=(1.15,1.85),color=MUTED,arrowprops={'arrowstyle':'->','color':MUTED,'lw':1.4})
 obj=parts(Diode())[0];mini=fig.add_axes([.09,.09,.38,.30])
 setup(mini,(5.5,8.3,4.5,14.8),'Native DO-35 reference section (not an installed fit)')
 for k,c in [('glass',COPPER),('stripe',WARN),('anode',FG),('cathode',FG)]:lines(mini,section_native(obj[k],.90013),c,1.8,1)
 mini.text(7.63,9.45,'STRIPE',color=WARN,fontsize=9,fontweight='bold')
 y=text_lines(fig,.54,.405,"Every switch has two electrical terminals. One terminal joins its column. The other connects to the unbanded diode lead; the banded lead joins the row. Never bridge a switch directly to its row.",58,12,FG,.027)
 text_lines(fig,.54,y-.012,"The source native V9a socket geometry is preserved and user-proven in the original design, but this exact diode/fork installation is not physically certified. Test one actual diode and socket before building all 15.",58,11.5,WARN,.027)
 save(fig,pdf,'00-diode-direction')
def final_page(pdf):
 fig=plt.figure(figsize=(11.7,8.3));header(fig,'FINAL CHECK','Continuity first. Battery last.')
 y=.84
 items=[
 ('1  With controller, USB and battery disconnected','Check each row and each column end-to-end. No cross-net short with switches open. In diode mode, press one switch: column-to-row forward path only; reverse reading should block. Confirm all 15 diodes and no adjacent key responds.'),
 ('2  Verify reset and power switch before attaching anything','RST to GND normally open; closed only while pressed. Verify the switch ON pair with a meter and isolate its unused contact. Confirm no direct short across the power leads. Do not route battery power through unapproved headers.'),
 ('3  USB-only test the exact calibration shield','Confirmed CI: porta_macro15, nice_nano/nrf52840/zmk, source commit 7943b6c. First verify the actual board is supported. With battery disconnected, test all 15 keys against the visual key table.'),
 ('4  Mechanical service check','Remove the bottom cover, unplug USB, disconnect battery if present. Ensure wires and solder joints stay fixed on the female rails; no dangling loops in the moving PCB envelope. Close cover without pinching leads.'),
 ('5  Battery approval gate','Identify actual controller and approved polarized battery connector/charging arrangement. For genuine nice!nano follow its B± guidance; do not use socket/post headers at those pads. Do not plug the battery until this has been resolved.') ]
 for title,body in items:
  fig.text(.06,y,title,fontsize=14,fontweight='bold',color=FLEX if title[0]!='5'else WARN,va='top');y=text_lines(fig,.06,y-.035,body,116,11.4,FG,.025)-.029
 fig.text(.06,.041,'Calibration firmware archive (expires Mar 26, 2027)',color=FLEX,fontsize=9,url='https://github.com/WaylonWalker/zmk-config-42block/actions/runs/51899193889/artifacts/17893430851');fig.text(.43,.041,'Manufacturer battery & reset guidance',color=FLEX,fontsize=9,url='https://nicekeyboards.com/docs/nice-nano/getting-started/');fig.text(.75,.041,'ZMK COL2ROW docs',color=FLEX,fontsize=9,url='https://zmk.dev/docs/config/kscan')
 save(fig,pdf,'14-continuity-check')
with PdfPages(OUT/'Macro15-wire-by-wire-guide.pdf',metadata={'Title':'Macro15 wire-by-wire guide','Subject':'Native source route margin V2, engineering proof only','Author':'ticklemykeys project'})as pdf:
 overview(pdf);diode_page(pdf)
 for i,n in enumerate(NAMES):wire_page(pdf,i,n)
 final_page(pdf)
print('saved',OUT,flush=True)
