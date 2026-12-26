from pathlib import Path
import json,sys
def mesh_audit(path):
    # Read exported binary STL without welding approximate neighboring
    # points, exact float coordinates only. Any degenerate triangle,
    # nonmanifold/boundary edge or disconnected vertex graph fails.
    import struct,collections,math
    data=Path(path).read_bytes(); n=struct.unpack_from('<I',data,80)[0]
    assert len(data)==84+50*n
    edges=collections.Counter(); vertices={}
    parent=[]
    def vid(p):
        if p not in vertices:
            vertices[p]=len(parent);parent.append(len(parent))
        return vertices[p]
    def root(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]];i=parent[i]
        return i
    deg=0; directed=collections.Counter(); sv=0
    for i in range(n):
        a=struct.unpack_from('<12fH',data,84+i*50)
        p,q,r=tuple(a[3:6]),tuple(a[6:9]),tuple(a[9:12])
        u=tuple(y-x for x,y in zip(p,q));v=tuple(y-x for x,y in zip(p,r))
        cross=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
        if sum(x*x for x in cross)<1e-18:deg+=1
        sv+=(p[0]*(q[1]*r[2]-q[2]*r[1])+p[1]*(q[2]*r[0]-q[0]*r[2])+p[2]*(q[0]*r[1]-q[1]*r[0]))/6
        ids=[vid(x) for x in (p,q,r)]
        for x,y in zip(ids,ids[1:]+ids[:1]):
            edges[tuple(sorted((x,y)))]+=1
            directed[x,y]+=1
            parent[root(x)]=root(y)
    report=dict(triangles=n,degenerate=deg,boundary_edges=sum(k==1 for k in edges.values()),nonmanifold_edges=sum(k>2 for k in edges.values()),winding_conflict_edges=sum(directed[x,y]!=directed[y,x] for x,y in edges),connected_components=len({root(i) for i in range(len(parent))}),mesh_signed_volume_mm3=sv)
    report['topology_pass']=not any(report[k] for k in ('degenerate','boundary_edges','nonmanifold_edges','winding_conflict_edges')) and report['connected_components']==1 and sv>0
    return report


if __name__=="__main__":
    r=mesh_audit(sys.argv[1]); print(json.dumps(r,indent=2));
    if len(sys.argv)>2:Path(sys.argv[2]).write_text(json.dumps(r,indent=2)+"\n")
