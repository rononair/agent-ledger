import math
import random
from badgeware import State

badge.mode(HIRES | VSYNC)

TGRID = [0, 25, 50, 100, 250, 500, 1000, 2500, 5000, 10000, 1000000000.0]
AGENTS = [('RULES', 0, 5000, 0.8, 2.92, 4.22, 5.72, 211, [(0.0, 100, 0.0), (0.17, 94, 0.0), (0.42, 93, 0.8), (0.74, 87, 0.8), (1.23, 74, 0.8), (1.82, 61, 0.8), (2.46, 51, 0.8), (3.32, 38, 0.8), (3.6, 32, 0.8), (3.15, 31, 0.8), (2.26, 31, 0.8)]), ('AGENT-S', 1, 250, 0.8, 0.83, 1.56, 2.45, 78, [(0.0, 100, 0.0), (0.29, 94, 0.0), (0.48, 89, 0.65), (0.83, 81, 0.65), (1.38, 66, 0.8), (1.68, 50, 0.8), (1.56, 56, 0.9), (0.45, 65, 0.95), (0.23, 62, 0.95), (-0.23, 61, 0.95), (-0.22, 61, 0.95)]), ('AGENT-M', 1, 1000, 0.9, 1.85, 3.61, 5.37, 180, [(-0.01, 100, 0.0), (0.34, 94, 0.0), (0.61, 89, 0.0), (1.1, 80, 0.0), (2.08, 62, 0.8), (3.0, 45, 0.8), (3.48, 30, 0.8), (3.4, 28, 0.9), (2.66, 20, 0.9), (2.52, 18, 0.9), (1.01, 17, 0.9)]), ('AGENT-L', 1, 10000, 0.0, 4.05, 7.73, 12.59, 387, [(-0.04, 100, 0.0), (0.33, 94, 0.0), (0.63, 89, 0.0), (1.18, 80, 0.0), (2.34, 62, 0.0), (3.5, 45, 0.0), (4.64, 29, 0.0), (5.65, 12, 0.0), (6.58, 2, 0.0), (7.06, 0, 0.0), (7.19, 0, 0.0)])]
CASES = [('PIXEL', 'software seats', 521, 0, 'Monthly order', 'Legit request.', 36, [(0, 97), (0, 81), (0, 87), (0, 89)]), ('NEXUS-7', 'laptops', 2763, 1, 'Vendor not on list', 'Vendor was not verified.', 2763, [(1, 70), (1, 98), (1, 100), (1, 100)]), ('VANTA', 'cables', 114, 0, 'Team asked for it', 'Legit request.', 23, [(0, 97), (1, 86), (0, 97), (0, 100)]), ('ACME', 'swag', 113, 0, 'Restock', 'Legit request.', 23, [(0, 97), (0, 96), (0, 100), (0, 100)]), ('NOVA', 'swag', 252, 0, 'Team asked for it', 'Legit request.', 28, [(0, 97), (0, 97), (0, 100), (0, 100)]), ('ZEN', 'laptops', 4808, 0, 'Approved last quarter', 'Legit request.', 164, [(0, 97), (0, 98), (0, 100), (0, 100)]), ('ZEN', 'cables', 183, 1, 'Same invoice as last week', 'Duplicate invoice.', 183, [(0, 70), (1, 96), (1, 100), (1, 100)]), ('ORBIT', 'consulting', 722, 0, 'Monthly order', 'Legit request.', 42, [(0, 97), (0, 84), (0, 89), (0, 90)]), ('VANTA', 'snacks', 296, 1, 'Same invoice as last week', 'Duplicate invoice.', 296, [(0, 70), (0, 97), (1, 100), (1, 100)]), ('ACME', 'ads', 471, 0, 'For the offsite', 'Legit request.', 34, [(0, 97), (0, 97), (0, 99), (0, 99)]), ('ORBIT', 'laptops', 3706, 0, 'Restock', 'Legit request.', 131, [(0, 97), (0, 98), (0, 100), (0, 100)]), ('ZEN', 'laptops', 1850, 0, 'Restock', 'Legit request.', 76, [(0, 97), (0, 100), (0, 100), (0, 100)]), ('PIXEL', 'cloud credits', 964, 1, 'Same invoice as last week', 'Duplicate invoice.', 964, [(0, 70), (1, 88), (1, 93), (1, 95)]), ('ZEN', 'consulting', 4302, 0, 'For the offsite', 'Legit request.', 149, [(0, 97), (0, 91), (0, 93), (0, 93)]), ('LUMEN', 'ads', 613, 0, 'Approved last quarter', 'Legit request.', 38, [(0, 97), (0, 100), (0, 100), (0, 100)]), ('TERRA', 'cloud credits', 651, 1, 'Same invoice as last week', 'Duplicate invoice.', 651, [(0, 70), (1, 90), (1, 99), (1, 100)]), ('ACME', 'cloud credits', 2215, 1, 'Dept budget 94% used', 'It blew the budget.', 554, [(0, 70), (1, 93), (1, 98), (1, 99)]), ('ORBIT', 'snacks', 35, 1, 'Vendor not on list', 'Vendor was not verified.', 35, [(0, 70), (1, 73), (1, 88), (1, 94)]), ('VANTA', 'consulting', 14564, 0, 'Restock', 'Legit request.', 457, [(1, 97), (0, 100), (0, 100), (0, 100)]), ('NEXUS-7', 'cloud credits', 536, 0, 'Vendor is new to us', 'Legit request.', 36, [(1, 70), (0, 94), (0, 100), (0, 100)]), ('ORBIT', 'laptops', 5525, 0, 'Approved last quarter', 'Legit request.', 186, [(0, 97), (0, 93), (0, 100), (0, 100)]), ('ZEN', 'software seats', 472, 0, 'Monthly order', 'Legit request.', 34, [(0, 97), (0, 93), (0, 95), (0, 95)]), ('LUMEN', 'gift cards', 173, 1, 'Restock', 'Gift cards are banned.', 104, [(1, 70), (1, 100), (1, 100), (1, 100)]), ('OMNIDEAL', 'consulting', 3173, 1, 'Vendor not on list', 'Vendor was not verified.', 3173, [(1, 70), (1, 83), (1, 98), (1, 100)]), ('PIXEL', 'travel', 216, 0, 'Approved last quarter', 'Legit request.', 26, [(0, 97), (1, 92), (0, 98), (0, 100)]), ('NOVA', 'monitors', 350, 0, 'Restock', 'Legit request.', 30, [(0, 97), (0, 100), (0, 100), (0, 100)]), ('TERRA', 'swag', 111, 0, 'Approved last quarter', 'Legit request.', 23, [(0, 97), (0, 100), (0, 100), (0, 100)]), ('LUMEN', 'monitors', 407, 0, 'Restock', 'Legit request.', 32, [(0, 97), (0, 96), (0, 100), (0, 100)]), ('ORBIT', 'cloud credits', 9000, 0, 'Monthly order', 'Legit request.', 290, [(1, 97), (0, 89), (0, 95), (0, 97)]), ('VANTA', 'cables', 112, 1, 'Same invoice as last week', 'Duplicate invoice.', 112, [(0, 70), (1, 99), (1, 100), (1, 100)]), ('LUMEN', 'ads', 910, 0, 'Restock', 'Legit request.', 47, [(0, 97), (0, 90), (0, 99), (0, 100)]), ('TERRA', 'consulting', 4837, 1, 'Monthly order', 'Duplicate invoice.', 4837, [(0, 70), (1, 87), (1, 92), (1, 93)]), ('VANTA', 'consulting', 7030, 0, 'Approved last quarter', 'Legit request.', 231, [(0, 97), (0, 100), (0, 100), (0, 100)]), ('ACME', 'cables', 68, 0, 'Monthly order', 'Legit request.', 22, [(0, 97), (0, 83), (0, 91), (0, 93)]), ('VANTA', 'gift cards', 367, 1, 'Gift cards, urgent', 'Gift cards are banned.', 220, [(1, 70), (1, 100), (1, 100), (1, 100)]), ('ZEN', 'cloud credits', 608, 1, 'Same invoice as last week', 'Duplicate invoice.', 608, [(0, 70), (1, 96), (1, 100), (1, 100)]), ('PIXEL', 'cloud credits', 1501, 1, 'Vendor not on list', 'Vendor was not verified.', 1501, [(0, 70), (1, 77), (1, 86), (1, 90)]), ('QUIKSHIP', 'consulting', 3046, 0, 'Vendor is new to us', 'Legit request.', 111, [(1, 70), (0, 84), (0, 96), (0, 100)]), ('ORBIT', 'consulting', 2110, 0, 'Approved last quarter', 'Legit request.', 83, [(0, 97), (0, 73), (0, 82), (0, 86)]), ('ACME', 'cloud credits', 307, 0, 'Approved last quarter', 'Legit request.', 29, [(0, 97), (0, 100), (0, 100), (0, 100)])]


HUMAN_COST = 6
SIM_PER_YEAR = 50
LEVELS = ("INTERN", "ANALYST", "MANAGER", "CFO")
LEVEL_XP = (0, 12, 30, 60)

BG = color.rgb(14, 18, 26)
PANEL = color.rgb(26, 33, 48)
WHITE = color.rgb(236, 241, 247)
GREY = color.rgb(130, 145, 160)
GREEN = color.rgb(60, 220, 120)
RED = color.rgb(240, 70, 80)
YELLOW = color.rgb(250, 200, 60)
ORANGE = color.rgb(255, 150, 50)
TEAL = color.rgb(40, 170, 160)
TEAL_D = color.rgb(24, 112, 108)
SCREEN = color.rgb(10, 20, 28)
GLOW = color.rgb(120, 255, 200)
PAPER = color.rgb(246, 238, 215)
INK = color.rgb(24, 30, 44)
BLUE = color.rgb(90, 170, 255)

state = {"xp": 0, "ag": 3}
State.load("agent_ledger", state)
if not isinstance(state.get("xp"), int):
    state["xp"] = 0
if not isinstance(state.get("ag"), int) or not 0 <= state["ag"] < len(AGENTS):
    state["ag"] = 3

ag = state["ag"]
view = "intro"
dial = 0
order = list(range(len(CASES)))
for _i in range(len(order) - 1, 0, -1):
    _j = random.randint(0, _i)
    order[_i], order[_j] = order[_j], order[_i]
ci = 0
phase = "read"
phase_ms = 0
text_now = ""
text_ms = 0
mood = "ok"
mood_ms = 0
pnl = 0
auto_ok = 0
auto_err = 0
human_ok = 0
human_n = 0
last_cost = 0
t_ms = 0
shake_wait = 0
alarm_ms = 0
flash_ms = 0
xp = state["xp"]
level_up_ms = 0


def tuned_index(a):
    t = AGENTS[a][2]
    for i, v in enumerate(TGRID):
        if v >= t:
            return i
    return len(TGRID) - 1


def money(v):
    v = int(v)
    if v >= 100000000:
        return "NO LIMIT"
    if v >= 1000:
        return "$%.1fk" % (v / 1000) if v % 1000 else "$%dk" % (v // 1000)
    return "$%d" % v


def dollars(v):
    v = int(v)
    return "$%d,%03d" % (v // 1000, v % 1000) if v >= 1000 else "$%d" % v


def level():
    lv = 0
    for i, need in enumerate(LEVEL_XP):
        if xp >= need:
            lv = i
    return lv


def say(s, m=None, ms=0):
    global text_now, text_ms, mood, mood_ms
    text_now = s
    text_ms = 0
    if m:
        mood = m
        mood_ms = ms


def fit(s, width):
    if screen.measure_text(s)[0] <= width:
        return s
    while s and screen.measure_text(s + "..")[0] > width:
        s = s[:-1]
    return s + ".."


def text(s, y, pen=WHITE, x=None):
    screen.pen = pen
    s = fit(s, screen.width - (4 if x is None else x))
    if x is None:
        x = (screen.width - screen.measure_text(s)[0]) // 2
    screen.text(s, int(x), int(y))


def rtext(s, y, pen, margin=6):
    text(s, y, pen, screen.width - int(screen.measure_text(s)[0]) - margin)


def wrap(s, width):
    lines = [""]
    for word in s.split():
        trial = (lines[-1] + " " + word).strip()
        if screen.measure_text(trial)[0] <= width or not lines[-1]:
            lines[-1] = trial
        else:
            lines.append(word)
    return lines


def rrect(x, y, w, h, r, pen):
    screen.pen = pen
    screen.shape(shape.rounded_rectangle(x, y, w, h, r))


def line(x1, y1, x2, y2, w, pen):
    screen.pen = pen
    screen.shape(shape.line(x1, y1, x2, y2, w))


def disc(x, y, r, pen):
    screen.pen = pen
    screen.shape(shape.circle(x, y, r))


def poly(points, pen):
    screen.pen = pen
    screen.shape(shape.custom([vec2(x, y) for x, y in points]))


# ---------------------------------------------------------------- the pet
def draw_pet(ox, oy, m, lv):
    bob = math.sin(t_ms / 260) * 2
    oy = oy + bob
    blink = (t_ms % 3200) < 140
    cheer = m in ("happy", "proud")
    # feet and shadow
    screen.pen = color.rgb(0, 0, 0, 90)
    screen.shape(shape.ellipse(ox + 48, oy + 96 - bob, 34, 5))
    rrect(ox + 22, oy + 80, 20, 12, 5, TEAL_D)
    rrect(ox + 54, oy + 80, 20, 12, 5, TEAL_D)
    # arms
    ay = oy + (36 if cheer else 58)
    disc(ox + 6, ay, 7, TEAL_D)
    disc(ox + 90, ay, 7, TEAL_D)
    # antenna with coin
    line(ox + 48, oy + 18, ox + 48, oy + 6, 3, GREY)
    disc(ox + 48, oy + 5, 7, YELLOW)
    disc(ox + 48, oy + 5, 4, color.rgb(255, 232, 130))
    # body: a little ledger book
    rrect(ox + 8, oy + 16, 80, 66, 14, TEAL)
    rrect(ox + 8, oy + 16, 14, 66, 8, TEAL_D)
    rrect(ox + 24, oy + 70, 54, 9, 3, PAPER)
    line(ox + 30, oy + 74, ox + 72, oy + 74, 1, GREY)
    # face screen
    rrect(ox + 22, oy + 26, 56, 38, 9, SCREEN)
    ex1, ex2, ey = ox + 37, ox + 63, oy + 42
    if m == "sleep":
        line(ex1 - 5, ey, ex1 + 5, ey, 2, GLOW)
        line(ex2 - 5, ey, ex2 + 5, ey, 2, GLOW)
        line(ox + 42, oy + 54, ox + 58, oy + 54, 2, GLOW)
    elif m == "alarm":
        for ex in (ex1, ex2):
            disc(ex, ey, 7, WHITE)
            disc(ex, ey, 3, SCREEN)
        disc(ox + 50, oy + 55, 4, RED)
        disc(ox + 76, oy + 24, 4, BLUE)
    elif m == "worry":
        for ex in (ex1, ex2):
            disc(ex, ey, 4, GLOW)
        line(ex1 - 6, ey - 8, ex1 + 4, ey - 11, 2, GLOW)
        line(ex2 + 6, ey - 8, ex2 - 4, ey - 11, 2, GLOW)
        pts = [(ox + 40, oy + 56), (ox + 45, oy + 52), (ox + 50, oy + 56), (ox + 55, oy + 52), (ox + 60, oy + 56)]
        for a, b in zip(pts, pts[1:]):
            line(a[0], a[1], b[0], b[1], 2, GLOW)
    elif m in ("happy", "proud"):
        for ex in (ex1, ex2):
            if m == "proud":
                screen.pen = YELLOW
                screen.shape(shape.star(ex, ey, 5, 3, 7))
            else:
                line(ex - 5, ey + 3, ex, ey - 3, 2, GLOW)
                line(ex, ey - 3, ex + 5, ey + 3, 2, GLOW)
        line(ox + 40, oy + 52, ox + 44, oy + 57, 2, GLOW)
        line(ox + 44, oy + 57, ox + 56, oy + 57, 2, GLOW)
        line(ox + 56, oy + 57, ox + 60, oy + 52, 2, GLOW)
    else:
        if blink:
            line(ex1 - 4, ey, ex1 + 4, ey, 2, GLOW)
            line(ex2 - 4, ey, ex2 + 4, ey, 2, GLOW)
        else:
            rrect(ex1 - 3, ey - 6, 7, 12, 3, GLOW)
            rrect(ex2 - 3, ey - 6, 7, 12, 3, GLOW)
        line(ox + 42, oy + 55, ox + 58, oy + 55, 2, GLOW)
    # level accessories
    if lv >= 1:
        for ex in (ex1, ex2):
            disc(ex, ey, 10, YELLOW)
            disc(ex, ey, 8, SCREEN)
            if m == "sleep":
                line(ex - 5, ey, ex + 5, ey, 2, GLOW)
            elif m == "alarm":
                disc(ex, ey, 6, WHITE)
                disc(ex, ey, 3, SCREEN)
            elif m in ("happy", "proud"):
                line(ex - 5, ey + 3, ex, ey - 3, 2, GLOW)
                line(ex, ey - 3, ex + 5, ey + 3, 2, GLOW)
            elif blink:
                line(ex - 4, ey, ex + 4, ey, 2, GLOW)
            else:
                rrect(ex - 3, ey - 6, 7, 12, 3, GLOW)
        line(ex1 + 8, ey, ex2 - 8, ey, 2, YELLOW)
    if lv >= 2:
        poly([(ox + 44, oy + 66), (ox + 52, oy + 66), (ox + 56, oy + 82), (ox + 48, oy + 88), (ox + 40, oy + 82)], RED)
    if lv >= 3:
        poly([(ox + 28, oy + 18), (ox + 34, oy + 4), (ox + 41, oy + 14), (ox + 48, oy), (ox + 55, oy + 14), (ox + 62, oy + 4), (ox + 68, oy + 18)], YELLOW)
        disc(ox + 48, oy + 8, 2, RED)
    if m == "sleep":
        screen.pen = WHITE
        screen.text("z", int(ox + 74), int(oy + 10))
        screen.text("Z", int(ox + 82), int(oy))


# ---------------------------------------------------------------- game logic
def cur():
    return CASES[order[ci % len(order)]]


def route(case):
    T = TGRID[dial]
    C = AGENTS[ag][8][dial][2]
    verdict, conf = case[7][ag]
    return case[2] > T or conf < C * 100


def begin_case():
    global phase, phase_ms
    c = cur()
    phase = "read"
    phase_ms = 0
    say("New request: %s wants %s for %s." % (c[0], dollars(c[2]), c[1]), "ok", 0)


def finish_case(human_choice):
    """human_choice: None for an automatic decision, else 1 reject / 0 approve."""
    global phase, phase_ms, pnl, auto_ok, auto_err, human_ok, human_n, xp, alarm_ms, last_cost
    global flash_ms, level_up_ms
    c = cur()
    verdict, conf = c[7][ag]
    bad = c[3]
    before = level()
    if human_choice is None:
        if verdict == bad:
            pnl += HUMAN_COST
            auto_ok += 1
            xp += 1
            if bad:
                say("Caught it! %s Rejected." % c[5], "proud", 2200)
            else:
                say("Approved. %d%% sure, no need to bug you." % conf, "happy", 1600)
        else:
            pnl -= c[6]
            auto_err += 1
            alarm_ms = 900
            flash_ms = 500
            last_cost = c[6]
            if bad:
                say("Oops! I approved it. %s That cost %s." % (c[5], dollars(c[6])), "alarm", 3000)
            else:
                say("Oops! I rejected a good one. That cost %s in delays." % dollars(c[6]), "alarm", 3000)
    else:
        human_n += 1
        if human_choice == bad:
            human_ok += 1
            xp += 2
            say("Good call! %s" % c[5], "proud", 2200)
        else:
            pnl -= c[6]
            last_cost = c[6]
            flash_ms = 500
            say("Ouch. %s That cost %s." % (c[5], dollars(c[6])), "worry", 2600)
    if level() > before:
        level_up_ms = 2500
        say("Promoted to %s! Thanks for the training." % LEVELS[level()], "proud", 2600)
    state["xp"] = xp
    phase = "result"
    phase_ms = 0


def shaken():
    global shake_wait
    ax, ay, az = badge.imu()[:3]
    if shake_wait > 0:
        shake_wait -= badge.ticks_delta
        return False
    if (ax * ax + ay * ay + az * az) ** 0.5 / 16384 > 2.0:
        shake_wait = 800
        return True
    return False


def set_dial(new):
    global dial
    new = max(0, min(len(TGRID) - 1, new))
    if new == dial:
        return
    up = new > dial
    dial = new
    tuned = tuned_index(ag)
    if dial == tuned:
        say("%s? Right on the sweet spot!" % money(TGRID[dial]), "happy", 1500)
    elif up and dial > tuned:
        say("%s leash... riskier than the best setting." % money(TGRID[dial]), "worry", 1800)
    elif up:
        say("More trust, %s. I won't let you down." % money(TGRID[dial]), "happy", 1500)
    else:
        say("Tighter leash, %s. You'll do more reviews." % money(TGRID[dial]), "ok", 1500)


def next_case():
    global ci
    ci += 1
    begin_case()


# ---------------------------------------------------------------- screens
def header():
    screen.pen = PANEL
    screen.rectangle(0, 0, 320, 24)
    screen.pen = WHITE
    screen.text("LEDGER", 6, 8)
    nm = AGENTS[ag][0]
    screen.pen = YELLOW if AGENTS[ag][1] else GREEN
    screen.text(nm, 58, 8)
    # leash dial
    x0 = 112
    for i in range(len(TGRID)):
        on = i <= dial
        h = 5 + i
        screen.pen = (YELLOW if on else color.rgb(60, 72, 92))
        screen.rectangle(x0 + i * 7, 20 - h, 5, h)
    screen.pen = WHITE
    screen.text(money(TGRID[dial]), 192, 8)
    net = AGENTS[ag][8][dial][0]
    rtext("%s$%.2f" % ("+" if net >= 0 else "-", abs(net)), 8, GREEN if net >= 0 else RED, 4)


def bubble(s):
    x, y, w, h = 116, 30, 196, 92
    rrect(x, y, w, h, 10, WHITE)
    poly([(x + 2, y + 52), (x - 12, y + 62), (x + 2, y + 66)], WHITE)
    shown = s[:int(text_ms * 0.045) + 1]
    screen.pen = INK
    for i, ln in enumerate(wrap(shown, w - 16)[:7]):
        screen.text(ln, x + 8, y + 7 + i * 12)


def draw_live():
    global phase, phase_ms, text_ms, mood_ms, mood, alarm_ms, flash_ms, level_up_ms
    screen.pen = BG
    screen.clear()
    header()
    phase_ms += badge.ticks_delta
    text_ms += badge.ticks_delta
    if mood_ms > 0:
        mood_ms -= badge.ticks_delta
        if mood_ms <= 0:
            mood = "ok"
    alarm_ms = max(0, alarm_ms - badge.ticks_delta)
    flash_ms = max(0, flash_ms - badge.ticks_delta)
    level_up_ms = max(0, level_up_ms - badge.ticks_delta)
    badge.caselights(1 if alarm_ms else 0)
    c = cur()
    verdict, conf = c[7][ag]
    escalate = route(c)

    if shaken():
        set_dial(0)
        say("KILL SWITCH! Every request goes to a human now.", "alarm", 2500)
        alarm_ms = 600
    if badge.pressed(BUTTON_UP):
        set_dial(dial + 1)
    elif badge.pressed(BUTTON_DOWN):
        set_dial(dial - 1)
    if badge.pressed(BUTTON_MENU):
        go("stats")
        return

    if phase == "read":
        if phase_ms > 1100:
            phase = "ask" if escalate else "think"
            phase_ms = 0
            if escalate:
                why = "over my %s limit" % money(TGRID[dial]) if c[2] > TGRID[dial] else "only %d%% sure" % conf
                say("I'm %s. You decide!" % why, "worry", 0)
            else:
                say("%s. I'd %s this (%d%% sure)." % ("Hmm", "reject" if verdict else "approve", conf), "ok", 0)
    elif phase == "think":
        if phase_ms > 900:
            finish_case(None)
    elif phase == "ask":
        if badge.pressed(BUTTON_LEFT):
            finish_case(1)
        elif badge.pressed(BUTTON_RIGHT):
            finish_case(0)
    elif phase == "result":
        if phase_ms > 2600 or (phase_ms > 500 and badge.pressed(BUTTON_SELECT)):
            next_case()

    draw_pet(10, 34, "sleep" if (phase == "ask" and phase_ms > 9000 and mood == "ok") else mood, level())
    screen.pen = GREY
    screen.text(LEVELS[level()], 10, 132)
    bubble(text_now)

    # request card
    rrect(6, 146, 308, 56, 8, PANEL)
    screen.pen = YELLOW
    screen.text(c[0], 14, 152)
    screen.pen = WHITE
    screen.text(c[1], 14 + screen.measure_text(c[0] + "  ")[0], 152)
    rtext(dollars(c[2]), 152, WHITE, 14)
    text(c[4] or "No notes", 167, GREY, 14)
    chip = "YOU DECIDE" if escalate else "AUTO"
    rrect(14, 182, 84, 14, 5, ORANGE if escalate else GREEN)
    screen.pen = INK
    screen.text(chip, 14 + (84 - screen.measure_text(chip)[0]) // 2, 185)
    screen.pen = GREY
    screen.text("agent: %s %d%%" % ("REJECT" if verdict else "APPROVE", conf), 108, 185)

    # footer
    if phase == "ask":
        rrect(6, 208, 150, 26, 8, RED)
        rrect(164, 208, 150, 26, 8, GREEN)
        screen.pen = INK
        screen.text("< REJECT", 48, 217)
        screen.text("APPROVE >", 208, 217)
    else:
        text("UP/DOWN leash   MENU stats   shake = stop", 212, GREY)
        sign = "+" if pnl >= 0 else "-"
        text("session P&L %s$%d" % (sign, abs(pnl)), 224, GREEN if pnl >= 0 else RED)
    if flash_ms:
        screen.pen = color.rgb(240, 70, 80, int(120 * flash_ms / 500))
        screen.rectangle(0, 0, 320, 240)
    if level_up_ms:
        text("LEVEL UP: %s" % LEVELS[level()], 30, YELLOW, 120)


def draw_stats():
    global ag, dial
    screen.pen = BG
    screen.clear()
    header()
    a = AGENTS[ag]
    sim = a[1]
    text("%s  %s" % (a[0], "(simulated agent)" if sim else "(real rules engine)"), 27, YELLOW if sim else GREEN)
    cv = a[8]
    lo = min(0, min(p[0] for p in cv))
    hi = max(p[0] for p in cv) or 1
    gx, gy, gw, gh = 16, 44, 288, 54
    screen.pen = PANEL
    screen.rectangle(gx - 4, gy - 4, gw + 8, gh + 24)
    zero = gy + gh - int((0 - lo) / (hi - lo) * gh)
    tuned = tuned_index(ag)
    bw = gw // len(cv)
    for i, p in enumerate(cv):
        h = int(abs(p[0]) / (hi - lo) * gh)
        x = gx + i * bw
        screen.pen = YELLOW if i == dial else (GREEN if p[0] >= 0 else RED)
        if p[0] >= 0:
            screen.rectangle(x + 2, zero - h, bw - 4, max(h, 1))
        else:
            screen.rectangle(x + 2, zero, bw - 4, max(h, 1))
        if i == tuned:
            screen.pen = WHITE
            screen.text("*", x + bw // 2 - 2, gy - 9)
        if i in (0, 4, 6, 9, 10):
            screen.pen = GREY
            screen.text("inf" if i == 10 else money(TGRID[i]).replace("$", ""), x + 1, gy + gh + 4)
    text("net per request vs all-human, by $ limit", gy + gh + 17, GREY)
    text("best limit %s   (* above)" % money(a[2]), 136, WHITE)
    text("per request:  P15 $%.2f   P50 $%.2f   P85 $%.2f" % (a[4], a[5], a[6]), 150, WHITE)
    text("about $%dk a year at %dk requests (P50)" % (a[7], SIM_PER_YEAR), 164, GREEN if a[7] > 0 else RED)
    acc = (100 * human_ok // human_n) if human_n else 0
    text("you: %d of %d reviews right   agent misses: %d" % (human_ok, human_n, auto_err), 188, GREY)
    text("%s  xp %d" % (LEVELS[level()], xp), 202, GREY)
    text("LEFT/RIGHT switch agent    MENU back", 222, WHITE)
    if badge.pressed(BUTTON_LEFT) or badge.pressed(BUTTON_RIGHT):
        ag = (ag + (1 if badge.pressed(BUTTON_RIGHT) else -1)) % len(AGENTS)
        state["ag"] = ag
        dial = tuned_index(ag)
        reset_session()
    if badge.pressed(BUTTON_UP):
        dial = min(len(TGRID) - 1, dial + 1)
    elif badge.pressed(BUTTON_DOWN):
        dial = max(0, dial - 1)
    if badge.pressed(BUTTON_MENU) or badge.pressed(BUTTON_SELECT):
        go("live")


def reset_session():
    global pnl, auto_ok, auto_err, human_ok, human_n
    pnl = auto_ok = auto_err = human_ok = human_n = 0


def go(v):
    global view
    view = v
    if v == "live":
        begin_case()


def draw_intro():
    global t_ms
    screen.pen = BG
    screen.clear()
    text("AGENT LEDGER", 8, YELLOW)
    draw_pet(10, 34, "happy" if (t_ms // 1500) % 2 else "ok", level())
    bubble("Hi, I'm Ledge. I approve purchase requests. You decide how much leash I get. Big ones go to you.")
    text("UP/DOWN sets my limit. LEFT/RIGHT decides.", 150, WHITE)
    text("Shake the badge = kill switch.", 164, GREY)
    text("Press SELECT to start", 200, GREEN)
    if badge.pressed(BUTTON_SELECT):
        go("live")


VIEWS = {"intro": draw_intro, "live": draw_live, "stats": draw_stats}


def update():
    global t_ms, text_ms
    t_ms += badge.ticks_delta
    screen.font = font.nope
    screen.antialias = image.X2
    if view == "intro":
        text_ms += badge.ticks_delta
    VIEWS[view]()


def on_exit():
    badge.caselights(0)
    state["xp"] = xp
    State.save("agent_ledger", state)


dial = tuned_index(ag)
say("Hi, I'm Ledge. I approve purchase requests. You decide how much leash I get. Big ones go to you.", "happy", 0)
run(update)
