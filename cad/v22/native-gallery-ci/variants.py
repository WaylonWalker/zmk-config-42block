"""Explicit proof scopes: not a product-release catalog."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Variant:
    title:str
    keys:int
    parts:tuple[str,...]
    scope:str
    source:str
    preset:str
    size:str
    @property
    def lower_cuts(self): return self.keys if self.scope=='full-lower' else 6
    @property
    def caption(self):
        if self.scope=='full-lower': return f'{self.keys}/{self.keys} native lower cuts; center hardware proof, not integrated assembly'
        return f'6/{self.keys} native lower cuts; representative seats and rim'+('; center stock only' if 'center' in self.parts else '')
VARIANTS={
 'joined42':Variant('Monoblock 42',42,('left','right','center'),'full-lower','native-proof-ci','original42','360 × 185 mm'),
 'joined36-wide':Variant('Monoblock 36 wide',36,('left','right','center'),'representative','dec26-hardware-family-review/family-joined-and-earlier-split','wide36','360 × 185 mm'),
 'joined36-narrow':Variant('Monoblock 36 narrow',36,('left','right','center'),'representative','dec26-hardware-family-review/family-joined-and-earlier-split','narrow36','322 × 185 mm'),
 'joined36-compact':Variant('Monoblock 36 compact candidate',36,('left','right','center'),'representative','dec26-compact36','narrow36','289 × 185 mm'),
 'joined54':Variant('Monoblock 54',54,('left','right','center'),'representative','dec26-hardware-family-review/family-joined-and-earlier-split','extended54','360 × 204 mm'),
 'split36':Variant('Standalone split 36',36,('left','right'),'representative','dec26-slim-split','split36','128.84 × 173.78 mm each'),
 'split42':Variant('Standalone split 42',42,('left','right'),'representative','dec26-slim-split','original42','147.84 × 173.78 mm each'),
 'split54':Variant('Standalone split 54',54,('left','right'),'representative','dec26-slim-split','extended54','147.84 × 192.78 mm each'),
}
