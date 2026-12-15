import hashlib,json,sys,zipfile
from pathlib import Path

def rebuild(src, check=False):
    dst=src.with_name(src.name.removesuffix('.repack.zip')+'.zip')
    with zipfile.ZipFile(src) as z:
        refs=json.loads(z.read('sources.json'))
        extra={k:z.read(k) for k in z.namelist() if k!='sources.json'}
    for name,(path,digest) in refs.items():
        p=(src.parent/path).resolve()
        if not p.is_relative_to(src.parent.resolve()) or hashlib.sha256(p.read_bytes()).hexdigest()!=digest:
            raise ValueError(path)
    if check:
        return
    with zipfile.ZipFile(dst,'x') as out:
        for name,(path,digest) in refs.items():
            out.write(src.parent/path,name)
        for name,data in extra.items():
            out.writestr(name,data)
    print(dst)

if __name__=='__main__':
    for arg in sys.argv[1:]:
        rebuild(Path(arg))
