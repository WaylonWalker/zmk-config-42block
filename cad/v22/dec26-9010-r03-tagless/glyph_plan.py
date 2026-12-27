"""Exact authored local monoline polygons, not a font or raster trace."""
from math import hypot
W,H,T,G=2.8,4.4,.86,.9
TEXT='9010-R03'
def rect(a,b,c,d): return ((a,b),(c,b),(c,d),(a,d))
SEG={
 'a':rect(0,H-T,W,H),'d':rect(0,0,W,T),'g':rect(0,H/2-T/2,W,H/2+T/2),
 'b':rect(W-T,H/2,W,H),'c':rect(W-T,0,W,H/2),
 'e':rect(0,0,T,H/2),'f':rect(0,H/2,T,H),
 'right':rect(W-T,0,W,H),'left':rect(0,0,T,H)}
def diagonal(a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];L=hypot(dx,dy);px,py=-dy/L*T/2,dx/L*T/2
    return ((a[0]+px,a[1]+py),(b[0]+px,b[1]+py),(b[0]-px,b[1]-py),(a[0]-px,a[1]-py))
def glyph(c):
    # Prior 0/9/R exact outline conventions; straight portions that share a
    # full face represented as a single rectangle. New 1/3/hyphen explicit.
    seq={'0':('a','right','d','left'),'9':('a','right','d','f','g'),'1':('right',),'3':('a','right','d','g'),'-':('g',),'R':('a','b','left','g')}
    if c not in seq:raise ValueError('unsupported literal glyph')
    return tuple(SEG[k]for k in seq[c])+((diagonal((T/2,H/2),(W-T/2,T/2)),) if c=='R' else ())
def plan(text=TEXT):
    if text!=TEXT:raise ValueError('wrong identity-specific geometry text')
    length=len(text)*W+(len(text)-1)*G
    return tuple((c,tuple(tuple((x+i*(W+G)-length/2,y-H/2)for x,y in poly)for poly in glyph(c)))for i,c in enumerate(text))
