#!/usr/bin/env python3
"""The tiny pixel orange tabby cat at the top of github.com/radityama.

It reads my public contribution graph, then draws the cat twice, as pet-light.svg
and pet-dark.svg, and the README shows the one that matches your GitHub theme.
It naps with its ears and crown showing until a commit drops in, pops up and gulps
the next one, then talks: its mouth opens on every syllable while "hi, i'm raditya"
fills a pixel speech bubble word by word. Its glasses drop on for "software engineer
building pensum", it hops, swishes its tail, twitches its ears and lifts a paw,
blinks while you read, and ducks back down for a nap.

The SVGs use CSS animation only, with the art and fonts inlined and no scripts, so
GitHub shows them as plain images. The story plays on a 12 second loop. Anyone with
reduced motion sees the finished picture, standing still with its glasses on. A GitHub
Action runs this every six hours and commits the SVGs when the numbers change.
Standard library only; the art in art/ is drawn once, ahead of time.
"""
import base64, datetime as dt, json, os, re, urllib.request

USER = "radityama"
JOINED = dt.date(2024, 1, 17)          # the day the account was made: the cat's birthday
HERE = os.path.dirname(os.path.abspath(__file__))

# the card's paper, navy ink and field blue, plus the banner's orange tile
PAPER, NAVY, FIELD = "#F5F8FD", "#0A182F", "#0562EF"
LSQ, LINE, GROUND = "#6D9EF2", "#9FBFF5", "#DBE6F5"
WHITE = "#FFFFFF"
SKY, INK, SHADE = "#183885", "#0A1B55", "#03164A"
DOT, CLOUD = "#264CA0", "#2B53AA"      # the sky's pixel dots and clouds, a step lighter than its navy
TILE, CREAM = "#F87014", "#EBD38E"      # a commit: the banner's memory tile
THEMES = {
    "light": {"card": PAPER, "edge": GROUND, "accent": FIELD, "text": NAVY, "soft": "#5B6B86", "empty": LINE, "bezel": NAVY},
    "dark": {"card": NAVY, "edge": "#1F2E4A", "accent": LSQ, "text": GROUND, "soft": "#8C9DBA", "empty": "#2C3D5E", "bezel": "#2C3D5E"},
}


# ------------------------------------------------------------------ data
def from_api(token):
    """Inside the GitHub Action: the GraphQL API, which doesn't change shape."""
    query = ("query($login:String!){user(login:$login){contributionsCollection{contributionCalendar"
             "{weeks{contributionDays{date contributionCount}}}}}}")
    req = urllib.request.Request("https://api.github.com/graphql",
                                 data=json.dumps({"query": query, "variables": {"login": USER}}).encode(),
                                 headers={"Authorization": f"bearer {token}", "User-Agent": "profile-pet/1.0"})
    weeks = json.load(urllib.request.urlopen(req, timeout=30))["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return {d["date"]: d["contributionCount"] for w in weeks for d in w["contributionDays"]}


def from_page():
    """Anywhere else: the public contribution graph on the profile page."""
    req = urllib.request.Request(f"https://github.com/users/{USER}/contributions",
                                 headers={"User-Agent": "profile-pet/1.0"})
    html = urllib.request.urlopen(req, timeout=30).read().decode()
    ids = {i: d for d, i in re.findall(r'data-date="(\d{4}-\d\d-\d\d)" id="(contribution-day-component-[\d-]+)"', html)}
    days = {}
    for i, text in re.findall(r'<tool-tip[^>]*for="(contribution-day-component-[\d-]+)"[^>]*>([^<]*)</tool-tip>', html):
        if i in ids:
            m = re.match(r"\s*(\d[\d,]*)", text)
            days[ids[i]] = int(m.group(1).replace(",", "")) if m else 0
    return days


def calendar():
    token = os.environ.get("GITHUB_TOKEN")
    days = from_api(token) if token else from_page()
    if len(days) < 300:   # something changed shape: keep the last pet rather than draw a wrong one
        raise SystemExit(f"read only {len(days)} days from the contribution graph, so the pet stays as it is")
    return sorted(days.items())


def stats(cal):
    today = dt.date.fromisoformat(cal[-1][0])
    streak = 0
    for k, (_, c) in enumerate(reversed(cal)):
        if c:
            streak += 1
        elif k:           # nothing yet today still counts the streak up to yesterday
            break
    return {"week": sum(c for _, c in cal[-7:]), "streak": streak, "age": (today - JOINED).days}


def plural(n, word):
    return f"{n:,} {word}" + ("" if n == 1 else "s")


# ------------------------------------------------------------------ the cat
ART = os.path.join(HERE, "art")
GEO = json.load(open(os.path.join(ART, "geometry.json")))


def inline(name, kind):
    return f"data:{kind};base64," + base64.b64encode(open(os.path.join(HERE, name), "rb").read()).decode()


# a tiny pixel font for the speech bubble, 9 rows: 2 ascender, 5 x-height, 2 descender
GLYPHS = {
    "a": ["....", "....", ".##.", "...#", ".###", "#..#", ".###", "....", "...."],
    "b": ["#...", "#...", "###.", "#..#", "#..#", "#..#", "###.", "....", "...."],
    "d": ["...#", "...#", ".###", "#..#", "#..#", "#..#", ".###", "....", "...."],
    "e": ["....", "....", ".##.", "#..#", "####", "#...", ".###", "....", "...."],
    "f": [".##", "#...", "###", "#...", "#...", "#...", "#...", "...", "..."],
    "g": ["....", "....", ".###", "#..#", "#..#", "#..#", ".###", "...#", ".##."],
    "h": ["#...", "#...", "###.", "#..#", "#..#", "#..#", "#..#", "....", "...."],
    "i": ["#", ".", "#", "#", "#", "#", "#", ".", "."],
    "k": ["#...", "#...", "#..#", "#.#.", "##..", "#.#.", "#..#", "....", "...."],
    "l": ["#..", "#..", "#..", "#..", "#..", "#..", ".##", "...", "..."],
    "m": [".....", ".....", "##.#.", "#.#.#", "#.#.#", "#.#.#", "#.#.#", ".....", "....."],
    "n": ["....", "....", "###.", "#..#", "#..#", "#..#", "#..#", "....", "...."],
    "o": ["....", "....", ".##.", "#..#", "#..#", "#..#", ".##.", "....", "...."],
    "p": ["....", "....", "###.", "#..#", "#..#", "#..#", "###.", "#...", "#..."],
    "r": ["....", "....", "#.##", "##..", "#...", "#...", "#...", "....", "...."],
    "s": ["....", "....", ".###", "#...", ".##.", "...#", "###.", "....", "...."],
    "t": ["...", ".#.", "###", ".#.", ".#.", ".#.", ".##", "...", "..."],
    "u": ["....", "....", "#..#", "#..#", "#..#", "#..#", ".###", "....", "...."],
    "w": [".....", ".....", "#...#", "#...#", "#.#.#", "#.#.#", "#.#.#", ".....", "....."],
    "y": ["....", "....", "#..#", "#..#", "#..#", "#..#", ".###", "...#", "###."],
    "z": ["....", "....", "####", "...#", "..#.", ".#..", "####", "....", "...."],
    "+": [".....", ".....", "..#..", "..#..", "#####", "..#..", "..#..", ".....", "....."],
    "1": [".#.", "##.", ".#.", ".#.", ".#.", ".#.", "###", "...", "..."],
    ",": [".", ".", ".", ".", ".", ".", "#", "#", "."],
    "'": ["#", "#", ".", ".", ".", ".", ".", ".", "."],
}
U, SPACE, PITCH = 3, 3, 11     # bubble pixel, columns between words, rows between lines
CLOUDS = ["...##...", ".#####..", "########"]


def wordw(w):
    return sum(len(GLYPHS[c][0]) for c in w) + len(w) - 1


def pixword(w, x0, y0, u=U):
    """A word in the pixel font as rects, one per run of lit pixels in a row; the fill comes from the group."""
    out, col = [], 0
    for ch in w:
        gl = GLYPHS[ch]
        gw = len(gl[0])
        for r, row in enumerate(gl):
            c = 0
            while c < gw:
                if row[c] != "#":
                    c += 1
                    continue
                s = c
                while c < gw and row[c] == "#":
                    c += 1
                out.append(f'<rect x="{x0 + (col + s) * u}" y="{y0 + r * u}" width="{(c - s) * u}" height="{u}"/>')
        col += gw + 1
    return "".join(out)


def bubble(fw, fh, tail=4):
    """Pixel speech bubble cells: 1-step rounded corners and a stepped tail on the left."""
    L = tail + 1
    fill = {(c, r) for r in range(1, fh + 1) for c in range(L, L + fw)}
    fill -= {(L, 1), (L + fw - 1, 1), (L, fh), (L + fw - 1, fh)}
    rt = fh - 5
    for i in range(tail):
        fill |= {(c, rt + i) for c in range(L - 1 - i, L)}
    edge = {(c + dc, r + dr) for (c, r) in fill for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1))} - fill
    return fill, edge, L, rt + tail - 1


def rects(cellset, x0, y0, col=None, u=U):
    """Cells as rects, merged along each row."""
    rows = {}
    for (c, r) in cellset:
        rows.setdefault(r, []).append(c)
    fill = f' fill="{col}"' if col else ""
    out = []
    for r, cs in sorted(rows.items()):
        cs.sort()
        s = prev = cs[0]
        for c in cs[1:] + [None]:
            if c is not None and c == prev + 1:
                prev = c
                continue
            out.append(f'<rect x="{x0 + s * u}" y="{y0 + r * u}" width="{(prev - s + 1) * u}" height="{u}"{fill}/>')
            if c is not None:
                s = prev = c
    return "".join(out)


FONTS = ("@font-face{font-family:GM;src:url(%s) format('woff2');font-weight:100 900}"
         "@font-face{font-family:GS;src:url(%s) format('woff2');font-weight:100 900}"
         % (inline("fonts/GeistMono-var.woff2", "font/woff2"), inline("fonts/Geist-var.woff2", "font/woff2")))
IMG = {n: inline(f"art/{n}.png", "image/png") for n in ("cat", "tail", "ear-l", "ear-r", "paw", "talk", "lenses", "eyes", "happy", "blink", "glasses")}

CYCLE = 12.0      # one full story, in seconds; the SVG plays it on repeat

CSS = """
.lbl{font:600 11px GM,ui-monospace,Menlo,monospace;letter-spacing:.14em;fill:@ACCENT}
.k{font:500 10.5px GM,ui-monospace,Menlo,monospace;letter-spacing:.1em;fill:@ACCENT}
.v{font:400 13px GM,ui-monospace,Menlo,monospace;fill:@TEXT}
.cap{font:400 14px GS,system-ui,-apple-system,sans-serif;fill:@SOFT}
@keyframes breathe{0%,100%{transform:translateY(0)}50%{transform:translateY(-@PIXpx)}}
.br{animation:breathe 1.4s steps(1,end) infinite}
.z{opacity:0;animation:z 1.5s ease-out infinite}
@keyframes z{0%{opacity:0;transform:translate(0,0)}25%{opacity:1}100%{opacity:0;transform:translate(12px,-30px)}}
@keyframes drift{from{transform:translateX(-12px)}to{transform:translateX(12px)}}
.cl{animation:drift 6s ease-in-out infinite alternate}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""
POP = "animation-timing-function:cubic-bezier(.3,1.5,.5,1)"
SPRING = "animation-timing-function:cubic-bezier(.3,1.6,.5,1)"
BOUNCE = "animation-timing-function:cubic-bezier(.3,0,.4,1)"
SWAY = "animation-timing-function:cubic-bezier(.45,0,.55,1)"
FALL = "animation-timing-function:cubic-bezier(.5,0,.9,.6)"
DUCK = "animation-timing-function:cubic-bezier(.5,0,.85,.4)"
OUT = "animation-timing-function:ease-out"
AWAY = "animation-timing-function:cubic-bezier(.55,0,1,.45)"


def draw(theme, st):
    W, H = 830, 330
    sx, sy, sw, sh = 28, 54, 470, 250
    ground = sy + sh
    g = GEO
    P = g["pix"]                                                    # one pixel of the cat, in display px
    hx, hy = sx + 8, ground - g["stand_h"] + 1                     # standing: its drawing ends at the screen's edge
    mouth = (hx + g["mouth"][0], hy + g["mouth"][1])
    crown = hx + g["top"][0]                                        # the middle of the top of its head
    pivot = f"transform-origin:{crown:g}px {ground}px"
    DOWN = g["stand_h"] - 7 * P                                     # napping: its ears and the top of its head show

    # the story: it naps, a commit drops in, it pops up and gulps the next one, then talks with its tail swishing and
    # a paw waving, a word at a time with its mouth opening on every syllable; the glasses drop on for
    # "software engineer building pensum", it hops, blinks while you read, then ducks back down for a nap
    T_WAKE, T_BUB, T_GLASS, T_HOP, T_OUT, T_SLEEP = 1.4, 2.35, 4.15, 6.6, 10.9, 11.3
    T_DOWN = T_SLEEP + .45
    FALLS = [(0.85, -36), (1.55, 44)]
    LINES = [[("hi,", 2.55, 1), ("i'm", 2.9, 1), ("raditya", 3.25, 3)],            # (word, when it appears, syllables)
             [("software", 4.7, 2), ("engineer", 5.05, 3)],
             [("building", 5.45, 2), ("pensum", 5.8, 2)]]
    asleep, awake = [(0, T_WAKE), (T_SLEEP, CYCLE)], [(T_WAKE, T_SLEEP)]
    chatter = [(1.8, 2.04)] + [(t + .04 + j * .12, t + .04 + j * .12 + .085)      # open to catch the commit, then talk
                               for line in LINES for _, t, n in line for j in range(n)]
    blinks = [(0, 1.62), (4.0, 4.12), (8.4, 8.52), (9.9, 10.02), (11.2, CYCLE)]  # shut while it naps and wakes
    happy = [(2.06, 2.5), (3.25, 3.75), (T_HOP, T_HOP + .7)]                     # yum, its own name, the hop

    kf = {}

    def track(*stops):
        """One looping animation from (seconds, css) stops; a stop's easing runs until the next stop."""
        body = "".join(f"{t / CYCLE * 100:.3f}%{{{css}}}" for t, css in stops)
        return f"animation:{kf.setdefault(body, f'k{len(kf)}')} {CYCLE:g}s linear infinite"

    def shown(*spans):
        """Visible inside each (start, end) span and hidden outside them, as hard cuts."""
        cuts = {0: 0}
        for a, b_ in spans:
            cuts[a] = 1
            if b_ < CYCLE:
                cuts[b_] = 0
        pts = sorted(cuts.items())
        pts.append((CYCLE, pts[-1][1]))
        return track(*[(t, f"opacity:{v};animation-timing-function:step-end") for t, v in pts])

    def between(spans):
        """The rest of the loop, outside these spans."""
        out, t = [], 0
        for a, b_ in sorted(spans):
            if a > t:
                out.append((t, a))
            t = max(t, b_)
        return out + ([(t, CYCLE)] if t < CYCLE else [])

    def ty(px, ease=""):
        return f"transform:translateY({px}px)" + (f";{ease}" if ease else "")

    def rot(deg, ease=""):
        return f"transform:rotate({deg}deg)" + (f";{ease}" if ease else "")

    def img(key, style=""):
        x, y, w_, h_ = g[key] if len(g[key]) == 4 else (0, 0, *g[key])       # the cat's own box starts at 0, 0
        return (f'<image xlink:href="{IMG[key]}" x="{hx + x:g}" y="{hy + y:g}" width="{w_:g}" height="{h_:g}"'
                + (f' style="{style}"' if style else "") + "/>")

    css = CSS
    for k in ("accent", "text", "soft"):
        css = css.replace("@" + k.upper(), theme[k])
    css = css.replace("@PIX", str(P))
    css = css.replace("\n", "")

    # the screen: stepped pixel corners, the banner's navy with a dotted pixel sky and two drifting clouds
    notch = 6
    frame = (f'M{sx + notch} {sy}H{sx + sw - notch}V{sy + notch}H{sx + sw}V{sy + sh - notch}H{sx + sw - notch}V{sy + sh}'
             f'H{sx + notch}V{sy + sh - notch}H{sx}V{sy + notch}H{sx + notch}Z')
    b = [f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="{theme["card"]}" stroke="{theme["edge"]}"/>',
         '<text class="lbl" x="28" y="38">TINY CAT</text>',
         f'<defs><pattern id="sd" width="16" height="16" patternUnits="userSpaceOnUse" x="{sx + 7}" y="{sy + 7}">'
         f'<rect width="2" height="2" fill="{DOT}"/></pattern>'
         f'<clipPath id="scr"><path d="{frame}"/></clipPath></defs>',
         f'<path d="{frame}" fill="{SKY}"/>',
         f'<g clip-path="url(#scr)"><rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="url(#sd)"/>']
    cloud = {(i, j) for j, row in enumerate(CLOUDS) for i, ch in enumerate(row) if ch == "#"}
    for cx, cy, dl in [(sx + 22, sy + 14, 0), (sx + 330, sy + 10, -3)]:
        b.append(f'<g class="cl" style="animation-delay:{dl}s" shape-rendering="crispEdges">{rects(cloud, cx, cy, CLOUD, 6)}</g>')

    def commit(t, dx, x, y):
        fall = track((0, f"opacity:0;transform:translate({dx}px,-150px)"),
                     (t, f"opacity:0;transform:translate({dx}px,-150px);{FALL}"),
                     (t + .033, f"opacity:1;{FALL}"),
                     (t + .4675, f"opacity:1;transform:translate(0,0);{FALL}"),
                     (t + .55, "opacity:0;transform:translate(0,4px)"),
                     (CYCLE, "opacity:0;transform:translate(0,4px)"))
        return (f'<g style="opacity:0;{fall}" shape-rendering="crispEdges">'
                f'<rect x="{round(x - 7)}" y="{round(y - 14)}" width="14" height="14" fill="{TILE}"/>'
                f'<rect x="{round(x - 3)}" y="{round(y - 8)}" width="6" height="2" fill="{CREAM}"/></g>')

    def plus(t, x, y):
        s = t + .47
        rise = track((0, "opacity:0;transform:translateY(4px)"),
                     (s, f"opacity:0;transform:translateY(4px);{OUT}"),
                     (s + .18, f"opacity:1;{OUT}"),
                     (s + .9, "opacity:0;transform:translateY(-22px)"),
                     (CYCLE, "opacity:0;transform:translateY(-22px)"))
        return f'<g fill="{TILE}" shape-rendering="crispEdges" style="opacity:0;{rise}">{pixword("+1", round(x), round(y) - 14, 2)}</g>'

    # asleep: pixel z's float up off the top of its head
    zx, zy = round(crown + 16), ground - 30
    zs = "".join(f'<g class="z" style="animation-delay:{k * 0.5:.1f}s" fill="{WHITE}" shape-rendering="crispEdges">'
                 f'{pixword("z", zx + k * 3, zy - k * 4, 2)}</g>' for k in range(3))
    b.append(f'<g style="opacity:0;{shown((0, T_WAKE - .3), (T_DOWN, CYCLE))}">{zs}</g>')

    # the cat: movement, sway and breathing each get a layer; the face changes and the glasses ride along
    def bumps(*ts):
        """A one-pixel hop on each word as it says it."""
        return [s for t in ts for s in ((t, ty(0, BOUNCE)), (t + .1, ty(-P, BOUNCE)), (t + .22, ty(0)))]

    moves = track((0, ty(DOWN)), (T_WAKE, ty(DOWN, POP)), (T_WAKE + .5, ty(0)),
                  (2.02, ty(0, BOUNCE)), (2.14, ty(-2 * P, BOUNCE)), (2.32, ty(0)),             # gulps the commit
                  *bumps(2.55, 2.9, 3.25),
                  (T_GLASS + .42, ty(0, BOUNCE)), (T_GLASS + .52, ty(P, BOUNCE)), (T_GLASS + .72, ty(0)),   # the glasses land
                  *bumps(5.05, 5.45, 5.8),
                  (T_HOP, ty(0, BOUNCE)), (T_HOP + .24, ty(-5 * P, BOUNCE)), (T_HOP + .6, ty(0, BOUNCE)),
                  (T_HOP + .74, ty(-2 * P, BOUNCE)), (T_HOP + .95, ty(0)),
                  (T_SLEEP, ty(0, DUCK)), (T_DOWN, ty(DOWN)), (CYCLE, ty(DOWN)))
    sway = track((0, rot(0)), (2.45, rot(0, SWAY)), (2.74, rot(-3.5, SWAY)), (3.03, rot(3.5, SWAY)), (3.32, rot(-3.5, SWAY)),
                 (3.61, rot(3.5, SWAY)), (3.9, rot(0)),
                 (7.8, rot(0, SWAY)), (8.5, rot(-3, SWAY)), (9.2, rot(3, SWAY)), (9.9, rot(-3, SWAY)), (10.6, rot(0)),
                 (CYCLE, rot(0)))
    drop = track((0, "opacity:0;" + ty(-80)), (T_GLASS, "opacity:0;" + ty(-80)), (T_GLASS + .001, "opacity:1;" + ty(-80, POP)),
                 (T_GLASS + .45, "opacity:1;" + ty(0)), (T_DOWN, "opacity:1;" + ty(0)), (T_DOWN + .001, "opacity:0;" + ty(-80)),
                 (CYCLE, "opacity:0;" + ty(-80)))
    # tail, ears and one front paw are their own sprites so each can move around its own pivot
    tail_sway = track((0, rot(-4)), (0.8, rot(6, SWAY)), (1.45, rot(-2, SWAY)), (2.05, rot(7, SWAY)),
                      (2.6, rot(-2, SWAY)), (3.15, rot(6, SWAY)), (3.7, rot(-3, SWAY)),
                      (4.25, rot(6, SWAY)), (4.8, rot(-2, SWAY)), (5.35, rot(7, SWAY)), (5.9, rot(-1, SWAY)),
                      (T_HOP, rot(7, SWAY)), (T_HOP + .45, rot(-2, SWAY)), (7.55, rot(6, SWAY)),
                      (8.1, rot(-3, SWAY)), (8.65, rot(6, SWAY)), (9.2, rot(-2, SWAY)),
                      (9.75, rot(6, SWAY)), (10.3, rot(-3, SWAY)), (T_OUT, rot(5, SWAY)),
                      (T_SLEEP, rot(-4)), (CYCLE, rot(-4)))
    ear_l = track((0, rot(-8)), (T_WAKE - .12, rot(-8)), (T_WAKE - .02, rot(8, POP)), (T_WAKE + .12, rot(-4)),
                  (T_WAKE + .26, rot(0)), (2.5, rot(0)), (2.58, rot(-10, POP)), (2.7, rot(6)), (2.82, rot(-3)),
                  (2.94, rot(0)), (T_GLASS + .27, rot(0)), (T_GLASS + .35, rot(9, POP)), (T_GLASS + .47, rot(-4)),
                  (T_GLASS + .6, rot(3)), (T_GLASS + .72, rot(0)), (T_HOP, rot(0)),
                  (T_HOP + .12, rot(-11, POP)), (T_HOP + .28, rot(6)), (T_HOP + .44, rot(-3)),
                  (T_HOP + .6, rot(0)), (8.05, rot(0)), (8.13, rot(-8, POP)), (8.27, rot(4)), (8.4, rot(0)),
                  (T_SLEEP, rot(0)), (T_DOWN, rot(-8)), (CYCLE, rot(-8)))
    ear_r = track((0, rot(8)), (T_WAKE - .08, rot(8)), (T_WAKE + .04, rot(-8, POP)), (T_WAKE + .16, rot(4)),
                  (T_WAKE + .28, rot(0)), (2.55, rot(0)), (2.63, rot(10, POP)), (2.75, rot(-6)),
                  (2.87, rot(3)), (2.99, rot(0)), (T_GLASS + .32, rot(0)), (T_GLASS + .4, rot(-9, POP)),
                  (T_GLASS + .52, rot(4)), (T_GLASS + .65, rot(-3)), (T_GLASS + .77, rot(0)), (T_HOP, rot(0)),
                  (T_HOP + .17, rot(11, POP)), (T_HOP + .33, rot(-6)), (T_HOP + .49, rot(3)),
                  (T_HOP + .65, rot(0)), (8.12, rot(0)), (8.2, rot(8, POP)), (8.34, rot(-4)), (8.46, rot(0)),
                  (T_SLEEP, rot(0)), (T_DOWN, rot(8)), (CYCLE, rot(8)))
    def paw_pose(deg, dy=0, ease=""):
        return f"transform:translateY({dy}px) rotate({deg}deg)" + (f";{ease}" if ease else "")
    paw = track((0, paw_pose(0)), (1.55, paw_pose(0)), (1.63, paw_pose(-16, -14, POP)),
                (1.8, paw_pose(12, -12, SWAY)), (1.95, paw_pose(-10, -9, SWAY)), (2.1, paw_pose(0)),
                (2.35, paw_pose(0)), (2.43, paw_pose(-22, -20, POP)), (2.56, paw_pose(12, -24, SWAY)),
                (2.69, paw_pose(-20, -23, SWAY)), (2.82, paw_pose(12, -22, SWAY)),
                (2.95, paw_pose(-10, -18, SWAY)), (3.06, paw_pose(0)),
                (T_HOP, paw_pose(0)), (T_HOP + .28, paw_pose(-20, -18, POP)),
                (T_HOP + .42, paw_pose(14, -20, SWAY)), (T_HOP + .56, paw_pose(-16, -18, SWAY)),
                (T_HOP + .72, paw_pose(10, -14, SWAY)), (T_HOP + .88, paw_pose(0)),
                (CYCLE, paw_pose(0)))
    tail_origin = f'{hx + g["tail_root"][0]:g}px {hy + g["tail_root"][1]:g}px'
    ear_l_origin = f'{hx + g["ear-l-base"][0]:g}px {hy + g["ear-l-base"][1]:g}px'
    ear_r_origin = f'{hx + g["ear-r-base"][0]:g}px {hy + g["ear-r-base"][1]:g}px'
    paw_origin = f'{hx + g["paw-base"][0]:g}px {hy + g["paw-base"][1]:g}px'

    b.append(f'<g style="{moves}"><g style="{pivot};{sway}"><g class="br">'
             + f'<g style="transform-origin:{tail_origin};{tail_sway}">{img("tail")}</g>'
             + f'<g style="transform-origin:{ear_l_origin};{ear_l}">{img("ear-l")}</g>'
             + f'<g style="transform-origin:{ear_r_origin};{ear_r}">{img("ear-r")}</g>'
             + img("cat")
             + img("talk", "opacity:0;" + shown(*chatter))
             + img("eyes", shown(*between(blinks + happy)))
             + img("happy", "opacity:0;" + shown(*happy))
             + img("blink", "opacity:0;" + shown(*blinks))
             + f'<g style="{drop}">{img("lenses")}</g>'                  # tinted lenses with glare sit over the eyes
             + f'<g style="{drop}">{img("glasses")}</g>'
             + f'<g style="transform-origin:{paw_origin};{paw}">{img("paw")}</g>'
             + "</g></g></g>")

    # the first commit lands beside it while it naps and wakes it up, the second lands in its open mouth
    t1, dx1 = FALLS[0]
    t2, dx2 = FALLS[1]
    b.append(commit(t1, dx1, crown + 122, ground - 1))
    b.append(commit(t2, dx2, mouth[0], mouth[1]))
    b.append(plus(t1, crown + 132, ground - 22))
    b.append(plus(t2, mouth[0] + 34, mouth[1] - 12))
    b.append("</g>")

    # the pixel speech bubble, one word at a time, with a hard pixel shadow
    widths = [sum(wordw(w) for w, _, _ in line) + SPACE * (len(line) - 1) for line in LINES]
    padx, padt, padb = 3, 4, 2
    fw, fh = max(widths) + 2 * padx, padt + PITCH * (len(LINES) - 1) + 9 + padb
    fill, edge, L, tip_row = bubble(fw, fh)
    bw = (L + fw + 1) * U
    bx, by = sx + sw - 8 - bw, sy + 34
    wx, wy = bx + (L + padx) * U, by + (1 + padt) * U
    words = []
    for k, line in enumerate(LINES):
        col = 0
        for w, t, _ in line:
            pop = track((0, "opacity:0;transform:translateY(6px)"),
                        (t, f"opacity:0;transform:translateY(6px);{SPRING}"),
                        (t + .24, "opacity:1;transform:translateY(0)"),
                        (CYCLE, "opacity:1;transform:translateY(0)"))
            words.append(f'<g fill="{FIELD if w == "raditya" else INK}" style="{pop}">'
                         f'{pixword(w, wx + col * U, wy + k * PITCH * U)}</g>')
            col += wordw(w) + SPACE
    bub = track((0, "opacity:0;transform:scale(.25)"),
                (T_BUB, f"opacity:0;transform:scale(.25);{POP}"),
                (T_BUB + .36, "opacity:1;transform:scale(1)"),
                (T_OUT, f"opacity:1;transform:scale(1);{AWAY}"),
                (T_OUT + .22, "opacity:0;transform:scale(.25)"),
                (CYCLE, "opacity:0;transform:scale(.25)"))
    b.append(f'<g style="transform-origin:{bx + 2 * U}px {by + tip_row * U}px;{bub}" shape-rendering="crispEdges">'
             f'<g fill="{SHADE}" fill-opacity=".45">{rects(fill | edge, bx, by + U)}</g>'
             f'{rects(fill, bx, by, WHITE)}{rects(edge, bx, by, INK)}{"".join(words)}</g>')
    b.append(f'<path d="{frame}" fill="none" stroke="{theme["bezel"]}" stroke-width="3" shape-rendering="crispEdges"/>')

    # the status panel
    rx, vx = sx + sw + 34, sx + sw + 34 + 112
    rows = [("MOOD", None), ("FED THIS WEEK", plural(st["week"], "contribution")),
            ("STREAK", plural(st["streak"], "day")), ("AGE", plural(st["age"], "day"))]
    for j, (k, v) in enumerate(rows):
        y = 92 + j * 28
        b.append(f'<text class="k" x="{rx}" y="{y}">{k}</text>')
        if v:
            b.append(f'<text class="v" x="{vx}" y="{y}">{v}</text>')
    b.append(f'<text class="v" x="{vx}" y="92" style="opacity:0;{shown(*asleep)}">sleepy</text>')
    b.append(f'<text class="v" x="{vx}" y="92" style="{shown(*awake)}">happy</text>')
    ly_ = 92 + 4 * 28
    b.append(f'<text class="k" x="{rx}" y="{ly_}">LOVE</text>')
    fills = {7: FALLS[0][0] + 0.47, 8: FALLS[1][0] + 0.47, 9: T_HOP + 0.25}
    for s in range(10):
        x = vx + s * 16
        b.append(f'<rect x="{x + .5}" y="{ly_ - 9.5}" width="11" height="11" fill="none" stroke="{theme["empty"]}"/>')
        anim = f' style="{shown((fills[s], T_SLEEP))}"' if s in fills else ""
        b.append(f'<rect{anim} x="{x}" y="{ly_ - 10}" width="12" height="12" fill="{theme["accent"]}"/>')
    b.append(f'<text class="cap" x="{rx}" y="{sy + sh - 34}">it hoards my commits</text>')
    b.append(f'<text class="cap" x="{rx}" y="{sy + sh - 12}">no commits, it naps</text>')

    title = (f"a tiny pixel orange tabby cat swishes its tail and twitches its ears, wakes when a commit drops in, "
             f"eats it, and says hi, i'm raditya, then puts on its glasses for software engineer building pensum. "
             f"it ate {plural(st['week'], 'contribution')} this week and is on a {st['streak']} day streak")
    keyframes = "".join(f"@keyframes {name}{{{body}}}" for body, name in kf.items())
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}" role="img" aria-label="{title}"><title>{title}</title>'
            f'<style>{FONTS}{css}{keyframes}</style>{"".join(b)}</svg>')


if __name__ == "__main__":
    st = stats(calendar())
    for name, theme in THEMES.items():
        with open(os.path.join(HERE, f"pet-{name}.svg"), "w", encoding="utf-8") as f:
            f.write(draw(theme, st))
    print(f"this week {st['week']}, streak {st['streak']}, age {st['age']} days")
