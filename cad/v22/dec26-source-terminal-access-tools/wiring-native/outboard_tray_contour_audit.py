"""Read-only actual owner mesh cross-section comparison with source-native tray tool."""
import argparse,json
import numpy as np
from pathlib import Path
from row_route_native import R
def raw(p):
 t=np.frombuffer(p.read_bytes()[84:],dtype=[('n','<f4',(3,)),('p','<f4',(3,3)),('a','<u2')])['p'].astype(float);return t,t[:,:,1:].min(1),t[:,:,1:].max(1)
def section(raw,y,z):
 t,lo,hi=raw;f=(lo[:,0]<y)&(hi[:,0]>y)&(lo[:,1]<z)&(hi[:,1]>z);tt=t[f];p=tt[:,:,1:];a,b,c=p[:,0],p[:,1],p[:,2];u=b-a;v=c-a;d=u[:,0]*v[:,1]-u[:,1]*v[:,0];ok=abs(d)>1e-12;tt,a,u,v,d=[q[ok] for q in (tt,a,u,v,d)];p0=np.array([y,z])-a;al=(p0[:,0]*v[:,1]-p0[:,1]*v[:,0])/d;be=(u[:,0]*p0[:,1]-u[:,1]*p0[:,0])/d;yes=(al>-1e-9)&(be>-1e-9)&(al+be<1+1e-9);return sorted((tt[:,0,0]+al*(tt[:,1,0]-tt[:,0,0])+be*(tt[:,2,0]-tt[:,0,0]))[yes].tolist())
def main():
 a=argparse.ArgumentParser();a.add_argument('--reference-right-stl',required=True,type=Path);a.add_argument('--out',required=True,type=Path);args=a.parse_args();out=R/'out';o=raw(args.reference_right_stl);n=raw(out/'source-right-outboard-tray-tool.stl');records=[]
 for y in np.arange(-31.,61.,3.13):
  for z in [.85,1.23,2.05,2.71,3.12,3.41]:
   x=section(n,y,z);r=section(o,y,z)
   if len(x)!=2:continue
   q=np.linspace(x[0]+.02,x[-1]-.02,51);occupancy=np.searchsorted(r,q)%2;record=dict(y=float(y),z=z,source_tool_x=x,reference_void_fraction=float((occupancy==0).mean()),original_odd=len(r)%2!=0,nearest_original_boundary_errors=[min(abs(v-u) for v in r) for u in x],original_section_local_x=[v for v in r if 167<v<181]);records.append(record)
 report=dict(samples=len(records),odd=sum(q['original_odd'] for q in records),mean_reference_void_fraction=float(np.mean([q['reference_void_fraction'] for q in records])),median_boundary_error_mm=float(np.median([u for q in records for u in q['nearest_original_boundary_errors']])),p95_boundary_error_mm=float(np.percentile([u for q in records for u in q['nearest_original_boundary_errors']],95)),records=records);args.out.write_text(json.dumps(report,indent=2));print({k:v for k,v in report.items() if k!='records'})
if __name__=='__main__':main()
