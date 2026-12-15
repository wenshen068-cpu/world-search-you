"""Read-only v4.1 layer inventory and numerical registration."""
import csv
import math
import re
from pathlib import Path

FIELDS = tuple("源文件 层路径 对应静图 关键张编号 起帧 止帧 平面 源画布 原点 裁框 枢轴 锚点ID 实测值 引用版本及SHA256 备注".split())
CANVAS = (1280, 720)
FPS = 30


def _frame(n):
    if type(n) is not int or not 0 <= n <= 8856:
        raise ValueError(f"正片帧越界 {n}")
    return n


def read_map(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError("map 表头与模板不符")
        rows = []
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"第 {reader.line_num} 行列数错误")
            for key in ("起帧", "止帧"):
                s = row[key].strip()
                if s and not re.fullmatch(r"F?[0-9]+", s):
                    raise ValueError(f"非法帧 {s}")
                row[key] = _frame(int(s.lstrip("F"))) if s else None
            a, b = row["起帧"], row["止帧"]
            if a is not None and b is not None and a > b:
                raise ValueError("帧段倒置")
            rows.append(row)
    return rows


def requirements(path, package):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        matches = [r["源内分件"].split() for r in csv.DictReader(f) if r["包"] == package]
    if len(matches) != 1:
        raise ValueError(f"包缺失或重复 {package}")
    return matches[0]


def inventory(rows, required, frame, aliases=None):
    """Return indices, preserving row order. Names are suggestions, not PSD evidence."""
    _frame(frame)
    parts, active, pending = {}, [], []
    for i, row in enumerate(rows):
        path = row["层路径"].strip()
        name = (aliases or {}).get(path, path.split("/")[-1])
        if path:
            parts.setdefault(name, []).append(i)
        a, b = row["起帧"], row["止帧"]
        if a is None or b is None:
            pending.append(i)
        elif a <= frame <= b:
            active.append(i)
    forbidden = {"star", "dial"} if "diamond" in required else set()
    return dict(frame=frame, parts=parts, active=active, pending=pending,
                missing=[k for k in required if k not in parts],
                conflicts=sorted(forbidden.intersection(parts)),
                unmeasured=[i for i, r in enumerate(rows) if not r["实测值"].strip()])


def _point(p):
    if (not isinstance(p, (list, tuple)) or len(p) != 2 or
            any(type(v) not in (int, float) or not math.isfinite(v) for v in p)):
        raise ValueError(f"无效坐标 {p}")
    return complex(*p)


def register(source, target, mode="shoulders"):
    """Orientation-preserving least squares similarity, moving source to reference."""
    shoulders = ("shoulder_L", "shoulder_R")
    eyes = ("eye_L", "eye_R")
    groups = {"shoulders": shoulders, "eyes": eyes, "both": shoulders + eyes}
    if mode not in groups:
        raise ValueError("未知配准方式")
    keys = groups[mode]
    names = sorted(set(source) | set(target) | set(groups["both"]))
    pairs = {k: (_point(source[k]), _point(target[k])) for k in names
             if source.get(k) is not None and target.get(k) is not None}
    for left, right in (shoulders, eyes):
        if left in keys and (left not in pairs or right not in pairs or
                             any(abs(a-b) < 1e-9 for a, b in zip(pairs[left], pairs[right]))):
            raise ValueError(f"地标缺失或重合 {left}/{right}")
    x, y = zip(*(pairs[k] for k in keys))
    cx, cy = sum(x)/len(x), sum(y)/len(y)
    z = sum((a-cx).conjugate()*(b-cy) for a, b in zip(x, y)) / sum(abs(a-cx)**2 for a in x)
    t = cy-z*cx
    if abs(z) < 1e-12 or not all(math.isfinite(abs(v)) for v in (t, z)):
        raise ValueError("变换退化")
    residuals = {}
    for k in names:
        if k not in pairs:
            residuals[k] = None
            continue
        a, b = pairs[k]
        d = z*a+t-b
        residuals[k] = dict(dx=d.real, dy=d.imag, distance=abs(d))
    return dict(mode=mode, scale=abs(z), degrees=math.degrees(math.atan2(z.imag, z.real)),
                matrix=[[z.real, -z.imag, t.real], [z.imag, z.real, t.imag]],
                residuals=residuals,
                fit_rms=math.sqrt(sum(residuals[k]["distance"]**2 for k in keys)/len(keys)))


from .masks import mask_report
