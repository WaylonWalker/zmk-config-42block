from PIL import Image,ImageDraw,ImageFont
f=lambda a:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',a)
def sheet(path,render,title,subtitle,legend,caveats):
 im=Image.open(render);W=im.width+80;rows=(len(legend)+1)//2;H=im.height+145+rows*35+20+len(caveats)*30+20
 cv=Image.new('RGB',(W,H),'#13202c');d=ImageDraw.Draw(cv)
 d.text((40,18),title,font=f(43),fill='white');d.text((44,82),subtitle,font=f(23),fill='#acc8d5');cv.paste(im,(40,125))
 y=im.height+145
 for i,(name,c) in enumerate(legend):
  x=44+(i%2)*W//2;py=y+(i//2)*35
  d.rounded_rectangle((x,py+4,x+22,py+24),radius=4,fill=c);d.text((x+33,py),name,font=f(22),fill='#e0e8ef')
 y+=rows*35+13
 for i,t in enumerate(caveats):d.text((44,y+30*i),t,font=f(21),fill='#e2c288')
 cv.save(path)
sheet('portajohn-detailed-native-exploded-review.png','detail-full.ppm','PORTA JOHN 42 · DETAILED EXPLODED REVIEW','Actual latest native component CAD; new switches, sockets, nRF, battery and original benchmark plates',[
 ('36 native standard / 6 saddle caps','#decda8'),('42 detailed recovered native MX switches','#94a5b4'),
 ('3 native case bodies, center rim corrected','#579aa5'),('42 clearance-refined Durock-compatible sockets','#62666b'),
 ('Native battery envelope / door, reset and power holders','#7bd4bf'),('Manufacturer-informed nice!nano v2 board and actual native holder','#777b78'),
 ('Native original clipped bottom plates, M4 redesign pending','#768595'),('Proposed M4×8 and brass insert envelopes','#d5dce1')
 ],['Actual native mesh geometry and explicit component transforms only; no assembled-fit or print release claim.',
 'MX clips/center/pins conflict with intact native cavity. Refined socket fits only hypothetical retained-core removal.',
 'PCB is representative v2; battery illustrative; full M4 seam and plate mount integration remains work in progress.'])
sheet('portajohn-detailed-underside-review.png','detail-bottom.ppm','PORTA JOHN 42 · DETAILED UNDERSIDE','Actual native underside geometry, 42 independent refined socket positives, battery/door and hidden hardware',[
 ('Native left/right lower cut body, corrected center','#579aa5'),('42 native clearance-refined socket positives','#656a70'),
 ('Native nRF holder/representative PCB, battery and reset/power','#7ed4b4'),('Native original clipped plates, current M4 retrofit pending','#768595'),
 ('Source station M4×8 hex socket head envelopes','#d3d9e1'),('Short M4 insert envelopes, no true threads or purchased model','#d5a75e')
 ],['Exploded positions are visualization only. Intact retained core obstructs socket; post-removal alternative is not authorized.',
 'Native lower geometry review, no physical assembly fit or support-free print certification.'])
