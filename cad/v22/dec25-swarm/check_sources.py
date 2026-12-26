"""Read-only source syntax and JSON parse, not geometry/print validation."""
from pathlib import Path
import ast,json,subprocess,shutil
root=Path(__file__).parent
count={'py':0,'json':0,'js':0}
for p in root.rglob('*'):
 if not p.is_file():continue
 if p.suffix=='.py':
  ast.parse(p.read_text(),filename=str(p));count['py']+=1
 elif p.suffix=='.json':
  json.loads(p.read_text());count['json']+=1
 elif p.suffix in ('.js','.cjs') and shutil.which('node'):
  subprocess.run(['node','--check',str(p)],check=True);count['js']+=1
print('Source syntax / JSON parse:',count)
