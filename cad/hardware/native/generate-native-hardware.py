from pathlib import Path
R=Path(__file__).resolve().parents[1]/'native';R.mkdir(exist_ok=True)
def write(name,lines): (R/(name+'.sculta')).write_text('# Provisional mechanical review model; not vendor CAD or fit-certified.\nunits("mm")\n'+'\n'.join(lines)+'\n')
lines=['pcb = box(18,33,1.6,z0=0)']
for x in [-7.62,7.62]:
 for i in range(12):
  y=round(-13.97+2.54*i,3); lines.append(f'pcb = pcb | cut(cyl(0.5,2.0,segs=32,z0=-0.2) | move({x},{y},0))')
lines+=['usb_shell = box(8.9,7.4,3.2,z0=0) | move(0,13.1,0)','mcu = box(7,7,0.85,z0=1.6)','antenna = box(5,2,0.75,z0=1.6) | move(0,-14,0)']
for i,(x,y) in enumerate([(-5,-5),(5,-5),(-5,5),(5,5),(-3,7),(3,7),(0,8)]): lines.append(f'passive_{i} = box(1.6,0.85,0.65,z0=1.6) | move({x},{y},0)')
write('nice-nano-v2',lines)
write('durock-mx-socket',['socket_body = extrude2d([(-7.25,0.7),(-5.6,0.7),(-4.2,1.6),(-1,1.6),(0.7,3.25),(5.8,3.25),(7.25,4.2),(7.25,6.7),(0,6.7),(-2.1,4.3),(-7.25,4.3)],0.3,2.15)','contact_a = box(2.8,2.5,0.35,z0=2.15) | move(-3.81,2.54,0)','contact_b = box(2.8,2.5,0.35,z0=2.15) | move(2.54,5.08,0)'])
write('chanzon-slide-switch',['body = box(8.5,4.3,3.5,z0=0)','actuator = box(2,2,3,z0=3.5)']+[f'pin_{i} = box(0.6,0.6,3,z0=-3) | move({x},0,0)' for i,x in enumerate([-2.54,0,2.54])])
write('chanzon-reset-button',['body = box(6,6,3.4,z0=0)','top_plate = box(6,6,0.3,z0=3.4)','actuator = cyl(1.7,1.3,segs=48,z0=3.7)']+[f'pin_{i} = box(0.55,0.55,3,z0=-3) | move({x},0,0)' for i,x in enumerate([-3.25,3.25])])
write('mx-switch-envelope',['lower = box(14,14,4.6,z0=3.35)','upper = box(14.8,14.8,2.3,z0=7.85)','stem = box(4,1.2,3.3,z0=10.15) | add(box(1.2,4,3.3,z0=10.15))','center_pin = cyl(1.35,2.5,segs=48,z0=0.85)']+[f'locator_{i} = cyl(0.88,2.8,segs=32,z0=0.55) | move({x},0,0)' for i,x in enumerate([-5.08,5.08])]+['contact_a = box(0.75,0.45,2,z0=1.7) | move(-3.81,2.54,0)','contact_b = box(0.75,0.45,2,z0=1.7) | move(2.54,5.08,0)'])
