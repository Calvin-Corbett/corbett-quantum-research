"""Restore one historical project from the local archive, or audit all packages."""
from pathlib import Path
from tempfile import SpooledTemporaryFile
from zipfile import ZipFile
import hashlib,sys,json,stat
here=Path(__file__).resolve().parent
idx=json.loads((here/'archives.json').read_text())
def unpack(name,dest=None):
 item=idx[name]
 with SpooledTemporaryFile(max_size=8*1024*1024) as f:
  h=hashlib.sha256()
  for part in item['parts']:
   data=(here/'archives'/part).read_bytes()
   h.update(data); f.write(data)
  if h.hexdigest()!=item['sha256']:raise ValueError('SHA-256 failed for '+name)
  with ZipFile(f) as z:
   for k in z.infolist():
    p=Path(k.filename)
    if p.is_absolute() or '..' in p.parts or '\\' in k.filename or stat.S_ISLNK(k.external_attr>>16):raise ValueError(k.filename)
   if dest:
    dest.mkdir(parents=True,exist_ok=False)
    z.extractall(dest)
   print(name,len(z.infolist()),'entries, SHA-256 OK')
if __name__=='__main__':
 if sys.argv[1:]==['--verify']:
  for k in idx:unpack(k)
 elif len(sys.argv)==3 and sys.argv[1] in idx:unpack(sys.argv[1],Path(sys.argv[2]))
 else:print('python unpack.py --verify OR python unpack.py NAME NEW_DIRECTORY',*idx,sep='\n')
