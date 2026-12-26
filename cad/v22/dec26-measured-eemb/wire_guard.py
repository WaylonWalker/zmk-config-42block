from measured_eemb import *
def load(p):return cq.importers.importStep(str(p)).val()
parts=build();w=[load(O/f'partial-lead-{j}-local.step') for j in range(2)];r={'wire0_foil_overlap':w[0].intersect(parts['foil']).Volume(),'wire1_foil_overlap':w[1].intersect(parts['foil']).Volume(),'wire_to_wire_overlap':w[0].intersect(w[1]).Volume()};print(r,flush=True);(O/'partial-wire-extra-guard.json').write_text(json.dumps(r,indent=2))
