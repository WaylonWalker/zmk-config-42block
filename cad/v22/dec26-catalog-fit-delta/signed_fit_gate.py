"""Future source-native label audit extension. Exact signed dimension, no inferred clearance."""
import re
def require_signed_fit(row,audit):
    f=row.get('fit_memberships',[])
    if len(f)!=1 or f[0].get('nominal_reference') is None:return
    m=f[0];p=audit.get('placement',{});n=m['nominal_reference'];absolute=m['nominal_clearance_value'];delta=m['signed_delta']
    if not (p.get('nominal_reference')==n['value'] and p.get('signed_delta')==delta and p.get('clearance_value')==absolute and p.get('clearance_unit')=='mm' and p.get('fit_dimension')==n['dimension']):
        raise ValueError('native signed nominal fit audit missing or wrong dimension/reference/delta')
    t=' '.join(audit.get('printed_lines',[])).upper().replace('−','-')
    if not ('MM' in t and re.search(r'(?<![\d.])'+re.escape(f'{absolute:.2f}')+r'(?!\d)',t)):
        raise ValueError('native actual absolute fit number or mm unit absent')
    if delta==0:
        if 'NOM' not in t:raise ValueError('native nominal marking absent')
    else:
        x=f'{delta:+.2f}'
        if x not in t:raise ValueError('native signed delta marking absent')
    if 'tuning_stock' in m:
        if p.get('tuning_stock')!=m['tuning_stock'] or 'STOCK' not in t or '+.10' not in t and '+0.10' not in t:raise ValueError('native tuning stock dimension absent')
