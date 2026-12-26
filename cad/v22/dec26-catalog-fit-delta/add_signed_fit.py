"""Explicit source-authored migration of existing fit metadata; IDs/revs unchanged (no CAD change)."""
import argparse,json,pathlib
from decimal import Decimal
P=pathlib.Path
NOM={
'm4-taper-original':('0.25','Receiver clearance increases as delta increases; male side unchanged. Per-side receiver-tool expansion, not assembled seam gap.'),
'm4-draw-in-v2':('0.25','Receiver clearance increases as delta increases; per-side receiver-tool expansion, not nominal .10mm assembled seam gap.'),
'm4-determinate-v3':('0.25','Receiver clearance increases as delta increases; separate tuning stock addition does not change receiver clearance.'),
'support-roof-gap':('0.20','Vertical air gap increases as delta increases; not lateral enlargement or filament compensation.')}
def fmt(value):return f'{value:.2f}'
def migration(doc):
    d=json.loads(json.dumps(doc))
    for g in d['fit_groups']:
        n,meaning=NOM[g['fit_family']];nom=Decimal(n)
        g['nominal_reference']={'value':float(nom),'dimension':g['nominal_clearance_dimension'],'unit':'mm','sign_direction':meaning,'source':g['source']}
        for p in g['profiles']:
            absolute=Decimal(str(p['nominal_clearance_value']));delta=absolute-nom
            p['nominal_reference']=g['nominal_reference'];p['signed_delta']=float(delta)
            p['signed_delta_unit']='mm'
            p['fit_display_profile']='NOM' if delta==0 else ('+' if delta>0 else '-')+fmt(abs(delta))
            p['fit_label_text']=f"{p['fit_display_profile']} / ABS {fmt(absolute)} mm"
            if p['fit_profile']=='tuning':
                p['tuning_stock']={'value':0.10,'unit':'mm','dimension':'extra accessible X/Z datum stock','sign_direction':'+ adds printed stock, not receiving clearance','source':g['source']}
                p['fit_label_text']='NOM 0.25 / STOCK +0.10 mm'
    for r in d['parts']:
        for m in r.get('fit_memberships',[]):
            g=next(g for g in d['fit_groups'] if g['fit_family']==m['fit_family'])
            p=next(p for p in g['profiles'] if p['fit_profile']==m['fit_profile'])
            for k in ('nominal_reference','signed_delta','signed_delta_unit','fit_display_profile','fit_label_text','tuning_stock'):
                if k in p:m[k]=p[k]
        f=r.get('fit_memberships',[])
        r['nominal_reference']=f[0]['nominal_reference'] if len(f)==1 else None
        r['signed_delta']=f[0]['signed_delta'] if len(f)==1 else None
        r['signed_delta_unit']='mm' if len(f)==1 else None
        r['fit_display_profile']=f[0]['fit_display_profile'] if len(f)==1 else 'COMMON' if f else None
        if len(f)==1:r['label']['fit_text']=f[0]['fit_label_text']
        elif f:r['label']['fit_text']='COMMON SIDE'
    note='Signed nominal deltas are source-specific; old printed calibration labels predate this request, no relabel/release claimed. Unverified nominal dimensions remain null.'
    if note not in d['limitations']:d['limitations'].append(note)
    return d
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input',type=P);p.add_argument('output',type=P);a=p.parse_args()
    a.output.write_text(json.dumps(migration(json.loads(a.input.read_text())),indent=2,sort_keys=True)+'\n')
