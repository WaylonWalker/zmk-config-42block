"""Actual geometry overlay of the optional native battery service-wire successor."""
from pathlib import Path
import cadquery as cq,numpy as np
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from support_screen import load,mask_at
from matplotlib.colors import ListedColormap
D=Path('narrow-merged/battery-throat-successor');C=Path('narrow-merged/complete');P=Path('narrow-merged/final-candidate');xs=np.arange(-51,49,.12);ys=np.arange(-90,-37,.12);z=.50013
for a,b in [('measured-pack-REVIEW.step','pack-visual.stl'),('proposed-wire-pair-path-REVIEW.step','wire-visual.stl'),('battery-wire-throat-verified-native.step','throat-visual.stl')]:cq.importers.importStep(str(C/a)).val().exportStl(str(D/b),.025,.1)
fig,axes=plt.subplots(2,1,figsize=(12,10),facecolor='#101923')
ext=(xs[0],xs[-1],ys[0],ys[-1]);base=mask_at(load(P/'case-RAW-REVIEW.stl'),z,xs,ys);new=mask_at(load(D/'case-RAW-REVIEW.stl'),z,xs,ys);pack=mask_at(load(D/'pack-visual.stl'),z,xs,ys);wire=mask_at(load(D/'wire-visual.stl'),z,xs,ys);th=mask_at(load(D/'throat-visual.stl'),z,xs,ys)
for ax,m,ttl in zip(axes,[base,new],['Primary • original local arrangement','Optional native successor • actual cut opens the battery wire route']):
 ax.set_facecolor('#101923');ax.imshow(m,origin='lower',extent=ext,cmap=ListedColormap(['#263442','#91b0b5']),interpolation='nearest');ax.set_title(ttl,color='white',fontsize=13);ax.tick_params(colors='white',labelsize=9);ax.set_aspect('equal');
 ax.contour(xs,ys,pack.astype(float),[.5],colors='#f2d080',linewidths=2);ax.text(15,-57,'Measured pouch\n43.50 × 29.92 × 6.46 mm',color='#f2d080',ha='center',fontsize=10)
 if m is new:
  ax.contour(xs,ys,th.astype(float),[.5],colors='#ffb373',linewidths=1.7);ax.contourf(xs,ys,wire.astype(float),[.5,1.5],colors=['#e9586d']);ax.annotate('Native wire throat\nR4 turns, 25.47 mm modeled route',xy=(-15,-71),xytext=(-42,-52),color='white',fontsize=10,arrowprops={'arrowstyle':'->','color':'#e9586d'},bbox={'boxstyle':'round,pad=.3','fc':'#101923','alpha':.85})
 ax.text(-35,-78,'nRF cavity',color='white',ha='center',fontsize=10)
fig.suptitle('Battery cable service path — actual native macro15 CAD',color='white',fontsize=20,fontweight='bold');fig.text(.08,.02,'Actual horizontal section Z=0.50 mm. Yellow: measured pack outline. Red: assumed insulated pair section. Orange: native tool outline.\nLead reach including plug 78.04 mm; simultaneous actual plug and controller fit unverified. No pouch compression assumed.',color='white',fontsize=10)
fig.tight_layout(rect=[0,.065,1,.94]);fig.savefig('visual/narrow-optional-battery-native-section.png',dpi=150,bbox_inches='tight',facecolor=fig.get_facecolor())
