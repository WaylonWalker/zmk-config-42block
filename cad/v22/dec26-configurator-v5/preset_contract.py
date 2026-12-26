"""Pure metadata/API contract for V5 native previews. No geometry generation.
The three joined 36 widths are distinct real sources; standalone 36 is one
canonical family regardless of a former joined width. Legacy narrow36 means
289mm compact (its v5 historical geometry), never silently changes size.
"""
from dataclasses import dataclass,asdict

@dataclass(frozen=True)
class Preset:
    model:str
    label:str
    keys:int
    width_mm:float
    depth_mm:float
    source_family:str
    source_preset:str
    assembly:str

JOINED={
 'wide36':Preset('wide36','Full width · 360',36,360,185,'compact-family','wide36','joined'),
 'narrow322':Preset('narrow322','Narrow · 322',36,322,185,'joined-family','narrow36','joined'),
 'compact289':Preset('compact289','Compact · 289',36,289,185,'compact-family','narrow36','joined'),
 'original42':Preset('original42','Original',42,360,185,'compact-family','original42','joined'),
 'extended54':Preset('extended54','Extended',54,360,204,'compact-family','extended54','joined'),
}
SPLIT={
 'split36':Preset('split36','Standalone',36,128.83655151374165,173.78,'compact-family','split36','split'),
 'original42':Preset('original42','Standalone',42,147.83655151374165,173.78,'compact-family','original42','split'),
 'extended54':Preset('extended54','Standalone',54,147.83655151374165,192.78,'compact-family','extended54','split'),
}
MACRO={'macro3','macro9','macro15'}
JOINED_36={'wide36','narrow322','compact289','narrow36'}
MODELS=set(JOINED)|set(SPLIT)|MACRO|{'narrow36'}

def normalize(model='original42',assembly='joined',offset=9.5):
    # Retain v5 legacy narrow36's actual old source geometry as explicit alias.
    if model not in MODELS or assembly not in ('joined','split') or float(offset) not in (6.,9.5,12.):raise ValueError('Invalid source model/assembly/offset')
    offset=float(offset)
    if model in MACRO: return model,'joined',offset
    if assembly=='split' and model in JOINED_36:model='split36'
    if assembly=='joined' and model=='narrow36':model='compact289'
    if model not in (SPLIT if assembly=='split' else JOINED):raise ValueError('36 standalone is split only')
    return model,assembly,offset

def selection(model,assembly,offset=9.5):
    m,a,_=normalize(model,assembly,offset)
    if m in MACRO:raise ValueError('Macro source selection is separate')
    return (SPLIT if a=='split' else JOINED)[m]

def payload():
    return dict(schema=1,joined=[asdict(x) for x in JOINED.values()],split=[asdict(x) for x in SPLIT.values()],legacy_aliases={'joined':{'narrow36':'compact289'},'split':{n:'split36' for n in sorted(JOINED_36)}},scope='Source parameter contract only. Native preview still requires actual generated geometry and hash validation; no full lower or hardware proof.')
