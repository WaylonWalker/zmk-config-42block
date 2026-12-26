"""Direct parse of the owner's ZMK config/keymap and matrix order, reconcile to actual native CAD."""
from pathlib import Path
import re,json,numpy as np
from scipy.optimize import linear_sum_assignment
R=Path(__file__).resolve().parent
def read(p):return (R/'firmware-source'/p).read_text()
def tokens(s):return [x.strip() for x in re.findall(r'&[^&]+',s) if x.strip()]
mods={'LEFT_SHIFT':'L Shift','RIGHT_SHIFT':'R Shift','LSHFT':'L Shift','RSHFT':'R Shift','LEFT_CONTROL':'L Ctrl','RIGHT_CONTROL':'R Ctrl','LCTRL':'L Ctrl','RCTRL':'R Ctrl','LALT':'L Alt','RIGHT_ALT':'R Alt','LGUI':'GUI'}
symbols={
 'TAB':'Tab','BACKSPACE':'Bksp','ESC':'Esc','ESCAPE':'Esc','DEL':'Del','DELETE':'Del','SPACE':'Space','RET':'Enter','ENTER':'Enter','SEMICOLON':';','SQT':"'",'COMMA':',','PERIOD':'.','DOT':'.','SLASH':'/','FSLH':'/','BACKSLASH':'\\','BSLH':'\\','PIPE':'|','UNDER':'_','UNDERSCORE':'_','TILDE':'~','GRAVE':'`','MINUS':'−','EQUAL':'=','DOUBLE_QUOTES':'"','LBKT':'[','RBKT':']','LBRC':'[','RBRC':']','LEFT_BRACKET':'[','RIGHT_BRACKET':']','LEFT_BRACE':'{','RIGHT_BRACE':'}','LEFT_PARENTHESIS':'(','RIGHT_PARENTHESIS':')','LPAR':'(','RPAR':')','PERCENT':'%','PRCNT':'%','PLUS':'+','EXCL':'!','EXCLAMATION':'!','AT':'@','AT_SIGN':'@','POUND':'#','HASH':'#','DLLR':'$','DOLLAR':'$','CARET':'^','AMPS':'&','AMPERSAND':'&','STAR':'*','ASTERISK':'*'}
shifted={'LBRC':'{','RBRC':'}','LBKT':'{','RBKT':'}','LEFT_BRACKET':'{','RIGHT_BRACKET':'}','SQT':'"','GRAVE':'~','MINUS':'_','EQUAL':'+','SLASH':'?','FSLH':'?','COMMA':'<','PERIOD':'>','DOT':'>','N1':'!','N2':'@','N3':'#','N4':'$','N5':'%','N6':'^','N7':'&','N8':'*','N9':'(','N0':')'}
def code(s):
 if s in mods:return mods[s]
 if s in symbols:return symbols[s]
 if re.fullmatch(r'N[0-9]',s):return s[1:]
 if re.fullmatch(r'[A-Z]',s):return s
 if s=='LS(LG(LA(LCTRL)))':return 'Hyper'
 m=re.fullmatch(r'LS\((.+)\)',s)
 if m:return shifted.get(m[1],symbols.get(m[1],code(m[1])))
 if s.startswith(('LC(','LG(','LA(','RS(','RC(')):return s
 raise ValueError('Unmapped exact key code: '+s)
def binding(b):
 t=b.split();n=t[0][1:];p=t[1:];out={'binding':b,'behavior':n,'tap':None,'hold':None,'transparent':False}
 if n=='trans':out['transparent']=True
 elif n=='kp':out['tap']=code(p[0])
 elif n=='hm':out['tap']=code(p[1]);out['hold']=mods.get(p[0],code(p[0]))
 elif n in ('hl','lt'):out['tap']=code(p[1]);out['hold']='Layer '+p[0]
 elif n=='gaming_active':out['tap']='Q';out['tap_dance']=['Q','Q','Layer 3'];out['hold']=None
 elif n=='none':out['tap']='—'
 else:raise ValueError('Unmapped behavior '+b)
 return out
def main():
 keymap=read('config/42block.keymap');layers=[]
 # strip comments from layer bindings only
 for n in ['default_layer','symbols','numpad']:
  m=re.search(r'\b'+n+r'\s*\{[^{}]*?bindings\s*=\s*<([\s\S]*?)>\s*;',keymap)
  assert m,n
  b=tokens(m[1]);assert len(b)==42,(n,len(b))
  layers.append([binding(x) for x in b])
 fw=json.loads(read('config/portajohn.json'))['layouts']['default_layout']['layout']
 rc=[(int(r),int(c)) for r,c in re.findall(r'RC\((\d+),(\d+)\)',read('config/boards/shields/42block/42block.overlay'))]
 assert rc==[(k['row'],k['col']) for k in fw] and len(rc)==len(set(rc))==42
 caps=json.loads((R/'native-cap-layout.json').read_text())['placements']
 p=np.array([[k['rx']*19,-k['ry']*19] for k in fw]);q=np.array([[k['x'],k['y']] for k in caps]);shift=q.mean(0)-p.mean(0);p+=shift
 rows,cols=linear_sum_assignment(np.linalg.norm(p[:,None]-q[None],axis=2))
 err=np.linalg.norm(p[rows]-q[cols],axis=1);assert err.max()<.0001
 entries=[]
 for i,j in zip(rows,cols):
  c=caps[j];f=fw[i];assert abs(c['rotation']+f['r'])<1e-8
  ls=[]
  for l, layer in enumerate(layers):
   x=dict(layer[i]);x['layer']=l;x['printed']=None if x['transparent'] else x['tap'];x['resolved_when_only_this_layer_active']=layers[0][i]['tap'] if x['transparent'] else x['tap'];ls.append(x)
  entries.append(dict(position=int(i),row=f['row'],col=f['col'],hand=c['hand'],cad_key=c['key'],profile=c['profile'],x=c['x'],y=c['y'],yaw=c['rotation'],firmware_yaw=f['r'],match_error_mm=float(err[i]),layers=ls))
 # combos: keep documented separately, not represented as independent legend outputs.
 combos=[]
 combo_block=keymap[keymap.index('combos {'):keymap.index('keymap {')]
 for name,data in re.findall(r'([\w,-]+)\s*\{([^{}]*)\}',combo_block):
  a=re.search(r'bindings\s*=\s*<([^>]+)>',data);b=re.search(r'key-positions\s*=\s*<([^>]+)>',data)
  if a and b:combos.append(dict(name=name,binding=a[1].strip(),positions=[int(i) for i in b[1].split()],layers=re.search(r'layers\s*=\s*<([^>]+)>',data)[1].split() if re.search(r'layers\s*=\s*<([^>]+)>',data) else 'all/default behavior'))
 print('42 exact matrix positions, max native XY residual',err.max(),'mm; relative yaw exact, 3 layers',flush=True)
 m=dict(status='Exact source binding mapping to 42 actual native cap positions, text abbreviations documented; transparent falls through layer0 only if no other lower layer active.',source_manifest=json.loads((R/'firmware-source-manifest.json').read_text()),matrix_order=rc,firmware_to_cad_shift_mm=shift.tolist(),geometry_match_max_mm=float(err.max()),layer_names=['Default','Symbols','Numpad'],entries=entries,combos=combos,print_scope='Composite preview: transparent layer entries blank, separate sheets show dim inherited base. Layer hold/shift annotations and combo behaviors separately recorded. No legend manufacturing fit claim.')
 (R/'legends-map.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':main()
