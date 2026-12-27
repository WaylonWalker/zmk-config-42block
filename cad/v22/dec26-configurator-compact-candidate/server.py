"""Loopback-only configuration and CAD job server, standard library HTTP."""
import argparse,json,re,sys,uuid,threading,subprocess,shutil
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from urllib.parse import urlparse
from concurrent.futures import ThreadPoolExecutor
from generate import validate
ROOT=Path(__file__).resolve().parent;JOBS=ROOT/"jobs";JOBS.mkdir(exist_ok=True)
pool=ThreadPoolExecutor(max_workers=1)
def status(path,**data):
    temp=path/"status.tmp";temp.write_text(json.dumps(data));temp.replace(path/"status.json")
def work(path,raw):
    try:
        status(path,state="generating")
        with (path/"generate.log").open("w") as f:
            p=subprocess.run([sys.executable,str(ROOT/{"macro":"generate_macro.py","outer":"generate_outer.py","outer-seats":"generate_outer.py","solid":"generate_solid.py","seam":"generate_seam.py","rounded":"generate_rounded.py","coupon":"generate_coupon.py","family":"generate_family.py"}.get(raw.get("mode"),"generate.py")),str(path/"input.json"),str(path)],stdout=f,stderr=subprocess.STDOUT,timeout=300)
        if p.returncode: raise RuntimeError((path/"generate.log").read_text()[-1500:])
        status(path,state="ready",result=json.loads((path/"result.json").read_text()))
    except Exception as e: status(path,state="failed",error=str(e))
def render(path,quality,material,explosion=0):
    try:
        report=json.loads((path/"result.json").read_text());status(path,state="rendering",result=report)
        blender=shutil.which("blender")
        if not blender: raise RuntimeError("Blender must be installed to render studio images.")
        with (path/"render.log").open("w") as f:
            cmd=[blender,"-b","-t","4","--python-exit-code","1","--python"]
            if report.get("mode") in ("seam","rounded-upper","family-seam") and len(report.get("parts",[]))==3:cmd += [str(ROOT/"studio_seam.py"),"--",str(path),str(path/"render.png"),quality,material,str(explosion)]
            else:cmd += [str(ROOT/"studio.py"),"--",str(path/"plate.stl"),str(path/"render.png"),quality,material]
            p=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,timeout=600)
        if p.returncode or not (path/"render.png").is_file(): raise RuntimeError((path/"render.log").read_text()[-1500:])
        status(path,state="rendered",result=report,render_quality=quality,render_material=material,render_explosion_mm=explosion if report.get("mode") in ("seam","rounded-upper","family-seam") and len(report.get("parts",[]))==3 else 0)
    except Exception as e: status(path,state="render_failed",result=report,error=str(e))
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*a,**kw): super().__init__(*a,directory=str(ROOT),**kw)
    def send_json(self,obj,code=200):
        payload=json.dumps(obj).encode();self.send_response(code);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(payload)));self.end_headers();self.wfile.write(payload)
    def do_GET(self):
        path=urlparse(self.path).path
        if path in ("/","/index.html","/app.js","/viewer.js","/family.js","/style.css"): return super().do_GET()
        if re.fullmatch(r"/jobs/[a-f0-9]{32}/(?:status\.json|plate\.stl|plate\.step|render\.png|result\.json|case-PRINT\.stl|cover-PRINT\.stl|(?:left|center|right)-stock\.(?:step|stl))",path):
            return super().do_GET()
        self.send_error(404)
    def do_POST(self):
        try:
            # No cross-origin drive-by local CAD jobs.
            origin=self.headers.get("Origin")
            if origin and origin not in (f"http://{self.headers.get('Host')}",): return self.send_json({"error":"Invalid origin"},403)
            size=int(self.headers.get("Content-Length","0"))
            if not 0<size<256000:return self.send_json({"error":"Invalid request size"},400)
            data=json.loads(self.rfile.read(size))
            if self.path in ("/api/generate","/api/example","/api/outer","/api/outer-seats","/api/solid","/api/seam","/api/rounded","/api/coupon","/api/family"):
                data["mode"]={"/api/generate":"plate","/api/example":"macro","/api/outer":"outer","/api/outer-seats":"outer-seats","/api/solid":"solid","/api/seam":"seam","/api/rounded":"rounded","/api/coupon":"coupon","/api/family":"family"}[self.path]
                if data["mode"] in ("plate","outer-seats","macro","solid"):validate(data)
                if data["mode"]=="rounded":
                    from generate_rounded import validate as validate_rounded
                    validate_rounded(data)
                if data["mode"]=="coupon":
                    from generate_coupon import validate as validate_coupon
                    validate_coupon(data)
                if data["mode"]=="family":
                    from generate_family import validate as validate_family
                    validate_family(data)
                data["example"]=data["mode"]=="macro"
                job=uuid.uuid4().hex;path=JOBS/job;path.mkdir()
                (path/"input.json").write_text(json.dumps(data,indent=2));status(path,state="queued")
                pool.submit(work,path,data);self.send_json({"job":job},202)
            elif self.path=="/api/render":
                job=data.get("job","");quality=data.get("quality","studio");material=data.get("material","slate");explosion=float(data.get("explosion",0))
                if not re.fullmatch(r"[a-f0-9]{32}",job) or quality not in ("draft","studio") or material not in ("slate","charcoal","ivory") or not 0<=explosion<=40:raise ValueError("Invalid job/quality")
                path=JOBS/job
                if not (path/"result.json").is_file() or not (path/"plate.stl").is_file():raise ValueError("Generate valid CAD first")
                current=json.loads((path/"status.json").read_text())
                if current["state"] in ("rendering","render_queued"):raise ValueError("Render already queued")
                (path/"render.png").unlink(missing_ok=True);status(path,state="render_queued",result=current["result"])
                pool.submit(render,path,quality,material,explosion);self.send_json({"job":job},202)
            else:self.send_json({"error":"Not found"},404)
        except Exception as e:self.send_json({"error":str(e)},400)
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--port",type=int,default=8765);args=ap.parse_args()
    with ThreadingHTTPServer(("127.0.0.1",args.port),Handler) as server:
        print(f"Porta John local configurator at http://127.0.0.1:{server.server_port}",flush=True)
        server.serve_forever()
