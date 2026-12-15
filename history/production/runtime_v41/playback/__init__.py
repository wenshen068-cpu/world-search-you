"""R1.2 playback. Pure global-frame queries, no file or media I/O."""
from dataclasses import dataclass
from hashlib import blake2s
from typing import Iterator, Optional, Tuple

Rect = Tuple[int, int, int, int]
CANVAS = (0, 0, 1280, 720)
FPS = 30
PAPER, INDIGO = "#EFECE6", "#141928"


@dataclass(frozen=True)
class Shot:
    number: int
    shot: str
    start: int
    entry: int
    exit: int
    end: int
    level: int
    title: str
    anchor: Optional[str] = None

    @property
    def frame_plane(self):
        return "L-Paper" if self.number <= 2 else "L-Glass"

    @property
    def tag(self):
        return f"ARCHIVE_PLAYBACK // {self.number:04d} // {self.title}"


SHOTS = (
    Shot(1, "I-P1", 555, 561, 625, 634, 1, "world.execute(me);"),
    Shot(2, "II-P1", 1880, 1880, 1932, 1939, 2, "EGGPLANT", "LOCK_EGGPLANT_HOOK"),
    Shot(3, "III-P1", 3055, 3055, 3105, 3112, 2, "STEAK", "LOCK_MUSHROOM_S3"),
    Shot(4, "IV-P1", 3650, 3650, 3695, 3702, 3, "FLOWER", "LOCK_WINDOW_FLOWER"),
    Shot(5, "V-P1", 5210, 5210, 5255, 5262, 3, "LO-O-OVE"),
    Shot(6, "VI-S2", 5382, 5382, 5472, 5479, 4, "LAST_SEEN"),
    Shot(7, "VII-P1", 6560, 6560, 6627, 6634, 4, "BUCKET"),
    Shot(8, "VIII-P1", 7780, 7780, 7824, 7831, 4, "(^⇧M)", "LOCK_KEYCAP_TILT"),
    Shot(9, "IX-P1", 8320, 8320, 8352, 8359, 5, "PUPPY"),
)

# Global F, inclusive. These are synchronization cues, never glyph strings.
_CUES = (
    (555, 560, "terminal_lines_and_square"), (555, 634, "V7_terminal"),
    (565, 592, "turn_V8"), (593, 612, "gaze_arc_ccw_1.5"),
    (613, 634, "stopwatch_03:12:44"),
    (1880, 1939, "eggplant"), (1884, 1900, "right_hook"),
    (1901, 1939, "three_marks"), (1901, 1931, "lift_finger"),
    (3065, 3065, "tap_1"), (3077, 3077, "tap_2"),
    (3083, 3096, "flick"), (3092, 3096, "mushroom_arc"), (3097, 3104, "follow"),
    (3654, 3670, "occupy_sill"), (3671, 3686, "vacate_sill"), (3687, 3694, "hold"),
    (5214, 5238, "mouth_12fps"), (5239, 5254, "listen"),
    (5386, 5399, "raise_gaze"), (5400, 5400, "SYS_CLK_flip"),
    (5401, 5409, "pause"), (5410, 5454, "solid_Argon_LAST_SEEN"),
    (5455, 5471, "soft_name_solid_EVERYWHERE"),
    (5455, 5471, "subdued_Argon_LAST_SEEN"),
    (6574, 6591, "still_listen"), (6596, 6596, "tap_no_response"),
    (6602, 6605, "prepare"), (6606, 6606, "second_tap"),
    (6606, 6634, "cross"), (6607, 6618, "grow_cross"), (6619, 6626, "hold"),
    (7780, 7831, "purple_brackets"), (7788, 7790, "blink"),
    (7794, 7802, "tilt_brackets_out"), (7798, 7798, "smile_clear_face"),
    (7803, 7823, "hold_tilt_hair_12fps"),
    (8324, 8336, "stroke_old_dog"), (8337, 8351, "farewell"),
    (8355, 8355, "remove_dial_lines_label_frame_by_end"),
)


@dataclass(frozen=True)
class Label:
    text: str
    level: int
    ordinal: int
    effect: str = "W5"
    layer: str = "L-Glass"
    role: str = "archive_playback"


@dataclass(frozen=True)
class Reveal:
    subdued: bool
    layer: str = "L-Paper"
    level: int = 0
    lines: Tuple[str, str] = ("Argon", "LAST_SEEN // 03:12:44")


@dataclass(frozen=True)
class State:
    f: int
    spec: Shot
    phase: str
    step: int
    body: str
    pitch: Optional[int]
    star: str
    label: Optional[Label]
    background: str
    terminal_fill: Optional[str]
    keyline: Optional[Tuple[float, str, str]]
    cues: Tuple[str, ...]
    cursor: bool = False
    taskbar_clock: bool = False

    @property
    def broken_frame(self):
        # Frame and W5 text have independent cut points (03, IX-P1 exception).
        return self.phase in ("lead", "entry", "hd", "break_up") or (
            self.phase == "star_only" and self.spec.number != 9
        )

    @property
    def frame_layer(self):
        return self.spec.frame_plane if self.broken_frame else None

    @property
    def frame_screen_locked(self):
        return self.frame_layer == "L-Glass"

    @property
    def frame_label_hard_cut(self):
        """One-frame event. Frame and W5 appear fully, outside actor masks."""
        return self.f == self.spec.start and self.spec.number in (1, 6, 9)

    @property
    def glass_clear(self):
        return self.spec.number == 9 and self.f >= 8356

    @property
    def reveal(self) -> Optional[Reveal]:
        return Reveal(self.f >= 5455) if 5410 <= self.f <= 5471 else None

    @property
    def protected(self):
        return self.phase in ("break_up", "star_only")

    @property
    def crystal_count(self):
        return 3 if self.body == "crystals" else 0

    @property
    def exclusive_layers(self):
        if self.glass_clear:
            return ("paper",) + (() if self.star == "off" else (self.star,))
        return None


def at(f: int) -> Optional[State]:
    if type(f) is not int:
        raise TypeError("global F must be an integer")
    s = next((s for s in SHOTS if s.start <= f <= s.end), None)
    if s is None:
        return None
    n = s.number
    t = f - s.exit
    pitch = None
    body = star = "off"
    if f < s.entry:
        phase, step = "lead", f - s.start
    elif f < s.entry + 4:
        phase, step = "entry", f - s.entry
        body = star = "grid"
        pitch = (16, 16, 8, 8)[step]
    elif t < 0:
        phase, step = "hd", f - s.entry - 4
        body = star = "original"
    elif t < 4:
        phase, step = "break_up", t
        star = "original"
        if n == 9 and t >= 2:
            body = "crystals"
        else:
            body = "grid"
            pitch = ((6, 10), (10, 16), (16, 24), (24, 40), (48, 48))[s.level-1][t//2]
    elif t < 6:
        phase, step, star = "star_only", t - 4, "original"
    elif f == 8358:
        phase, step, star = "purple_dot", 0, "purple_dot"
    elif t < 8:
        phase, step = "clear", (0 if n == 9 else t - 6)
    else:
        phase, step = "outro", t - 8
    label = None
    # D-12 / D-10B retain the index during actor-only star holds.
    if f < s.exit + (6 if n in (1, 6) else 4):
        label = Label(s.tag, s.level, n, layer=s.frame_plane)
    dark = n in (1, 6)
    line = None
    if (dark or n == 5) and body in ("grid", "original"):
        line = (1.5, PAPER, "terminal" if n == 5 else "full")
    return State(f, s, phase, step, body, pitch, star, label,
                 INDIGO if dark else PAPER, INDIGO if n == 5 else None,
                 line, tuple(c for a, b, c in _CUES if a <= f <= b))


def _batch(shot, slot, col, row):
    key = f"{shot}/{slot}/{col}/{row}".encode("utf8")
    return blake2s(key, digest_size=1).digest()[0]


def rectangles(state: State, roi: Rect, *, channel="body", slot="actor",
               gap=1) -> Iterator[Rect]:
    """Disjoint half-open keep rectangles. Multiply by the supplied source alpha."""
    if channel not in ("body", "star", "keyline"):
        raise ValueError(channel)
    if not isinstance(slot, str) or not slot or type(gap) is not int or not 1 <= gap < 6:
        raise ValueError("expected nonempty slot and integer gap 1..5")
    x, y, r, b = roi
    if any(type(i) is not int for i in roi):
        raise TypeError("integer pixel bounds required")
    x, y, r, b = max(0, x), max(0, y), min(1280, r), min(720, b)
    if x >= r or y >= b or (channel == "keyline" and not state.keyline):
        return
    mode = state.star if channel == "star" else state.body
    if mode == "original":
        yield x, y, r, b
    if mode != "grid":
        return
    p = state.pitch
    entering = state.phase == "entry"
    # Anchor entry batches to 16px parents so refining to 8px retains their order.
    for top in range(y // p * p, b, p):
        for left in range(x // p * p, r, p):
            scale = 16 if entering else p
            batch = _batch(state.spec.shot, slot, left // scale, top // scale)
            # At the coarser exit pitch clip against the last fine mask.
            # Never resurrect pixels which disappeared before the pitch change.
            hidden = batch % 4 > state.step if entering else batch % 5 <= state.step % 2
            if hidden:
                continue
            x0, y0 = max(x, left), max(y, top)
            x1, y1 = min(r, left+p-gap), min(b, top+p-gap)
            if x0 < x1 and y0 < y1:
                if not entering and state.step >= 2:
                    previous = at(state.spec.exit + 1)
                    yield from rectangles(previous, (x0, y0, x1, y1),
                                          channel=channel, slot=slot, gap=gap)
                else:
                    yield x0, y0, x1, y1


