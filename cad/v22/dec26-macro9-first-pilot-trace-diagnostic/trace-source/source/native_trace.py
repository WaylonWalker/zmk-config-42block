"""Prospective diagnostic-only append-only JSONL.
No native geometry, tolerance, Boolean or acceptance logic changed here.
Each event durably flushed before the next native/evaluation step.
"""
import hashlib,json,os
from pathlib import Path
VERSION='native-op-trace-prospective-1'
class NativeTrace:
    def __init__(self,path,identity):
        self.path=Path(path);self.seq=0;self.ops=0;self.last={}
        payload=json.dumps(identity,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
        self.identity_sha256=hashlib.sha256(payload).hexdigest()
        # Exclusive creation: never overwrite previous attempt evidence.
        with self.path.open('x',encoding='utf-8')as f:
            f.write(json.dumps({'event':'trace-header','schema':VERSION,'sequence':0,'source_identity_sha256':self.identity_sha256,'source_identity':identity},allow_nan=False)+'\n');f.flush();os.fsync(f.fileno())
    def emit(self,event,op_id=None,stage=None,**facts):
        self.seq+=1
        d={'event':event,'sequence':self.seq,'source_identity_sha256':self.identity_sha256,'operation_id':op_id,'stage':stage,**facts}
        with self.path.open('a',encoding='utf-8')as f:
            f.write(json.dumps(d,allow_nan=False,sort_keys=True)+'\n');f.flush();os.fsync(f.fileno())
        if op_id is not None:self.last[op_id]=stage
    def begin(self,kind,label,context):
        self.ops+=1;op_id=self.ops
        self.emit('operation-start',op_id,'before-input-classification',operation=kind,label=label,context=context)
        return op_id
    def exception(self,op_id,exc):
        last=self.last.get(op_id)
        self.emit('operation-exception',op_id,'exception',last_completed_observation=last,exception_type=type(exc).__name__,exception_message=str(exc))
