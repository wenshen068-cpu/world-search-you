"""Hand-supplied scanline spans only. No raster or source file access."""


def _spans(runs, width, height):
    if not isinstance(runs, list):
        raise ValueError("蒙版须为列表")
    result = []
    for run in runs:
        if not isinstance(run, (tuple, list)) or len(run) != 3 or any(type(n) is not int for n in run):
            raise ValueError("需要整数 [y,x0,x1]")
        y, l, r = run
        if not (0 <= y < height and 0 <= l < r <= width):
            raise ValueError("蒙版越界或空段")
        result.append((y, l, r))
    return sorted(result)


def mask_report(character, size, parts, protect, manual=None):
    """Partition manual proposal by protected regions and clean plate coverage."""
    if character not in ("Argon", "Carbon"):
        raise ValueError("未知角色")
    if len(size) != 2 or any(type(n) is not int or n <= 0 for n in size):
        raise ValueError("需要同一工作画布宽高")
    ornament = "star" if character == "Argon" else "diamond"
    if character == "Carbon" and {"star", "dial"}.intersection(parts):
        raise ValueError("Carbon 禁用四角星与星盘")
    needed = {"hair", "ear_tips", "chest", ornament}
    if character == "Argon":
        needed.add("dial")
    events = {}
    def add(tag, runs):
        for y, l, r in _spans(runs, *size):
            line = events.setdefault(y, {})
            for x, change in ((l, 1), (r, -1)):
                line.setdefault(x, []).append((tag, change))

    for name, runs in parts.items():
        add("base" if name == "clean" else "part/" + name, runs)
    for name, runs in protect.items():
        add("protect/" + name, runs)
    add("manual", [] if manual is None else manual)
    missing = sorted(k for k in needed if not protect.get(k))
    missing_parts = sorted(k for k in ("clean", ornament) if not parts.get(k))
    result = dict(missing_protection=missing, missing_parts=missing_parts,
                  manual_supplied=manual is not None, blocked=[], uncovered=[], review=[],
                  overlap_by_mask={})
    for y, line in sorted(events.items()):
        counts = {}
        prev = 0
        for x, changes in sorted(line.items()):
            if "manual" in counts:
                hits = sorted(set(counts) - {"manual", "base"})
                if hits or missing or missing_parts:
                    bucket = "blocked"
                elif "base" not in counts:
                    bucket = "uncovered"
                else:
                    bucket = "review"
                result[bucket].append([y, prev, x])
                for key in hits:
                    area = result["overlap_by_mask"]
                    area[key] = area.get(key, 0) + x - prev
            for tag, delta in changes:
                counts[tag] = counts.get(tag, 0) + delta
                if not counts[tag]:
                    del counts[tag]
            prev = x
    return result
