"""Verify all release assets, optionally restoring deduplicated paths."""
from pathlib import Path
import argparse, csv, hashlib, zipfile, shutil
from contextlib import ExitStack

def safe(root, name):
    path = (root / name).resolve()
    if ":" in name or not path.is_relative_to(root.resolve()):
        raise ValueError(name)
    return path

def download(folder, names):
    import re
    import urllib.request
    import time
    folder.mkdir(parents=True, exist_ok=True)
    checks = {}
    for line in Path(__file__).with_name("art-sha256.txt").read_text().splitlines():
        digest, part = line.split()
        checks[part] = digest
    for i, name in enumerate(names, 1):
        if not re.fullmatch(r"art-[0-9]{3}\.zip", name):
            raise ValueError(name)
        expected = checks[name]
        dest = safe(folder, name)
        if dest.exists():
            if hashlib.sha256(dest.read_bytes()).hexdigest() != expected:
                raise ValueError(f"Invalid existing file: {dest}. Move it and retry.")
            continue
        print(f"{i}/{len(names)} {name}", flush=True)
        url = "https://github.com/wenshen068-cpu/world-search-you/releases/download/v1.0.0/" + name
        for attempt in range(3):
            try:
                with urllib.request.urlopen(url, timeout=120) as response:
                    data = response.read(256 * 1024 * 1024)
                if hashlib.sha256(data).hexdigest() != expected:
                    raise OSError("Archive hash mismatch")
                break
            except OSError:
                if attempt == 2:
                    raise
                time.sleep(3)
        with dest.open("xb") as f:
            f.write(data)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("downloads", type=Path)
    parser.add_argument("--destination", type=Path)
    parser.add_argument("--download", action="store_true", help="Fetch missing ZIPs from GitHub Releases")
    args = parser.parse_args()
    root = args.destination
    with Path(__file__).with_name("assets.csv").open(encoding="utf-8-sig",newline="") as f:
        rows = list(csv.DictReader(f))
    if args.download:
        download(args.downloads, sorted({row["archive"] for row in rows}))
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
