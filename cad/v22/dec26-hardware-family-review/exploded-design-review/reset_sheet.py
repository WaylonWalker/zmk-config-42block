from PIL import Image,ImageDraw,ImageFont
im=Image.open('reset-detail.ppm');canvas=Image.new('RGB',(1200,1000),'#13202c');canvas.paste(im,(100,125));d=ImageDraw.Draw(canvas)
font=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
d.text((40,32),'NATIVE RESET HOLDER',font=font(42),fill='white')
d.text((42,91),'Measured analytic profile | candidate positive part | actual CAD geometry',font=font(22),fill='#abcdef')
items=[('Teal  •  native printed holder: Ø12/10, 6.5 mm square pocket','a0e0df'),('Violet  •  6×6×3.3 mm tactile body review envelope','c7a0e4'),('Gold  •  Ø3.6 mm actuator stem below holder review envelope','e7c887')]
for i,(t,c) in enumerate(items):d.text((42,860+i*30),t,font=font(21),fill='#'+c)
d.text((42,965),'Original lobe blend missing; actual purchased switch dimensions and travel unverified.',font=font(18),fill='#b8c2ce')
canvas.save('native-reset-holder-exploded.png')
