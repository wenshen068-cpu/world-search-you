from pathlib import Path
import argparse, sys, csv

ROOT = Path(__file__).resolve().parent
def main():
    p = argparse.ArgumentParser(description="WSY | R5 assembly")
    p.add_argument("action",choices=["inspect","check","sample","render"])
    p.add_argument("--assets",type=Path)
    p.add_argument("--output",type=Path)
    args=p.parse_args()
    if args.action=="inspect":
        with (ROOT/"timeline.csv").open(encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                print("{start:>4}–{end:>4}  {shot:12} {layer}".format(**row))
        return
    if not args.assets or not __debug__:
        p.error("Provide --assets and use Python without -O")
    assets=args.assets.resolve()
    r5=assets/"WSY_W1W7_R5"
    sys.path.insert(0,str(ROOT/"production"))
    import wbase, clean, layers, build
    base=assets/"WSY_W1W7_R1/media/WSY_W1W7_R1_I-IX.mp4"
    for module in (wbase,clean,layers,build):
        module.ROOT=r5
        module.BASE=base
        module.R4=assets/"WSY_W1W7_R4"
        module.WORK=r5/"work"
    build.NATIVE=r5/"native/vi_5509_5809.yuv"
    for src in (base,build.NATIVE,r5/"work/ticket.y420",r5/"qa/vi_repair.log"):
        if not src.is_file():
            p.error(f"Missing {src}")
    build.check_all()
    if args.action=="check":
        return
    out=args.output
    if not out or out.suffix.lower()!=".mp4" or out.exists() or out.with_suffix(".partial.mp4").exists():
        p.error("Use --output with a new MP4 path")
    if args.action=="sample":
        build.encode(5440,5840,out,True)
    else:
        build.encode(0,8856,out)
if __name__=="__main__":
    main()
