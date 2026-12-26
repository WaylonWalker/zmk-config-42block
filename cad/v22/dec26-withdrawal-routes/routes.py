"""Stationary battery lead revisions; use pinned native source wire constructor.
No case or V9a geometry edits. Same source endpoints as prior route audit.
"""
from dataclasses import dataclass
@dataclass(frozen=True)
class Route:
 desired_bend_radius_mm:float=2.0
 nominal_wire_od_mm:float=.7
 guard_od_mm:float=.8
 high_cross_y_mm:float=-70.63
 high_cross_z_mm:float=12.
 bneg_right_x_mm:float=-23.7
 bneg_left_x_mm:float=-48.3
 bpos_side_x_mm:float=-23.2
 bpos_lower_z_mm:float=1.65
 bpos_turn_y_mm:float=-77.1

def replacements(historical,p=Route()):
 n=historical['battery-negative-direct']
 s=historical['switch-positive-return']
 return {
  'battery-negative-direct':n[:3]+[
       [p.bneg_right_x_mm,p.high_cross_y_mm,.55],
       [p.bneg_right_x_mm,p.high_cross_y_mm,p.high_cross_z_mm],
       [p.bneg_left_x_mm,p.high_cross_y_mm,p.high_cross_z_mm],
       [p.bneg_left_x_mm,n[-1][1],p.high_cross_z_mm],
       n[-1]],
  'switch-positive-return':[s[0],
       [p.bpos_side_x_mm,s[0][1],12],
       [p.bpos_side_x_mm,s[0][1],p.bpos_lower_z_mm],
       [p.bpos_side_x_mm,p.bpos_turn_y_mm,p.bpos_lower_z_mm],
       [-19,-76.1,.55]]+s[5:],
 }
