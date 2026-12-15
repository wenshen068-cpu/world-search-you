"""Verify all release assets, optionally restoring deduplicated paths."""
from pathlib import Path
import argparse, csv, hashlib, zipfile, shutil
from contextlib import ExitStack

def safe(root, name):
    path = (root / name).resolve()
    if ":" in name or not path.is_relative_to(root.resolve()):
        raise ValueError(name)
    return path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("downloads", type=Path)
    parser.add_argument("--destination", type=Path)
    args = parser.parse_args()
    root = args.destination
    with Path(__file__).with_name("assets.csv").open(encoding="utf-8-sig",newline="") as f:
        rows = list(csv.DictReader(f))
    if root:
        root.mkdir(parents=True,exist_ok=False)
    seen = {}
    with ExitStack() as stack:
        archives = {a: stack.enter_context(zipfile.ZipFile(safe(args.downloads,a)))
                    for a in sorted({row["archive"] for row in rows})}
        for row in rows:
            key = (row["archive"],row["stored_as"])
            digest = row["sha256"]
            dest = safe(root,row["file"]) if root else None
            if dest:
                dest.parent.mkdir(parents=True,exist_ok=True)
            if key not in seen:
                data = archives[key[0]].read(key[1])
                if hashlib.sha256(data).hexdigest()!=digest:
                    raise ValueError(key)
                if dest:
                    with dest.open("xb") as out:
                        out.write(data)
                seen[key] = digest,dest
            elif seen[key][0]!=digest:
                raise ValueError(key)
            elif dest:
                with seen[key][1].open("rb") as src, dest.open("xb") as out:
                    shutil.copyfileobj(src,out)
    print(len(seen),"verified assets /",len(rows),"paths")

if __name__=="__main__":
    main()
