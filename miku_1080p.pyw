"""
=== ABA Miku Macro (Python, all in one) - ANY SCREEN VERSION ===
(made from miku.pyw: same timings/keys, circle finder sizes itself to the Roblox window.
 Uses its own MikuSongs_1080p.ini.)
Start: double-click this file (no window opens; a small label shows up in Roblox).

MOVES - press 1 or 3 yourself like normal. The macro waits for that move's first
note circle on screen (a blue circle with a 1 or a 3 in it) and taps the same
key on the timings below, counted from the moment that circle was shown.
  1 = Virtual Idol, or Sound Star when Miku is awakened (read off the hotbar).
  3 = the song's move: its name is read off the hotbar.
FOLLOW songs (list below) don't use a timing line: every circle gets its own tap
a fixed time after it shows up.

KEYS (only while Roblox is the active window):
  F1-F4      pick a song (presses 4, then 4 again to scroll):
             Magical Cure / Senbonzakura / Rolling Girl / Monitoring
  F6         auto-notes ON / OFF          F7  tap logger (copies a timing line)
  F8         what the hotbar reads        Ctrl+F8 then 0-7  teach a move name
  Ctrl+Alt+F8  forget taught names        F9  reload (after editing timings)
  click      stops notes that are playing
  /          pause (chat) - Enter, Esc or a click resumes
  Ctrl+End   exit (works anywhere) - or right-click the round teal icon
             by the clock (taskbar tray) -> Exit / Reload

Files: MikuSongs_1080p.ini next to this one (taught names). No log files.
"""

# ############################ SONG TIMINGS ############################
#
#  Read each line left to right as: wait, TAP, wait, TAP, wait, TAP ...
#    1st number = wait (ms) after the FIRST CIRCLE shows up, then tap
#                 (~300 = right when its ring closes)
#    2nd number = wait after that tap, then tap again ... and so on
#
#     A tap too EARLY?  make ITS number bigger.
#     A tap too LATE?   make ITS number smaller.
#     Changing a number also moves every tap after it - so tune from the left.
#
#  Only change the numbers inside the "quotes". Save, then press F9 in game.
#
SONG_TIMES = {
    "Virtual Idol": "250  450  450",            # move 1 - same with every song
    "Leek Spin":    "300  150  200  150",            # move 3 - no song
    "Magical Cure": "312  207  218  223",       # move 3 - M@GICAL CURE / Love Shot
    "Senbonzakura": "290  159  166  164  172",  # move 3
    "Rolling Girl": "300  290  265  425  275  250  850  275  250  565  225  215",  # used only if not in FOLLOW
    "Monitoring":   "250  404  417  415  370  480  450  340  400  400",            # move 3
    "Sound Star":   "250  433  429  428  425",   # AWAKENED move 1 - counted from when its 1st circle STARTS to show
}

# FOLLOW MODE - these songs tap EVERY circle on its own, this many ms after that
# circle shows up (taps early? bigger number; late? smaller). Delete a song's
# line here to put it back on its timing line above.
FOLLOW_SONGS = {
    "Rolling Girl": 410,       # your own tuned taps landed ~380-440 ms after each circle
    # "Sound Star": 290,     # (off: Sound Star uses its timing line - its explosion looked like a 6th circle)
}

# Most taps a move may ever send (Sound Star's explosion after note 5 looks like a circle)
MAX_TAPS = {"Sound Star": 5}

NOTE_OFFSET_MS = 0      # moves EVERY tap of EVERY song: + = later, - = earlier
KEY_HOLD_MS    = 30     # how long each tap is held down
# ######################################################################

# ---------------- OTHER SETTINGS ----------------
CIRCLE_WAIT_MS = 2500        # give up if no circle shows up this long after your press
FOLLOW_END_MS  = 1500        # follow: song over when no new circle for this long
LOG_SONGS      = ("Rolling Girl", "Monitoring", "Sound Star", "Virtual Idol", "Senbonzakura",
                  "Magical Cure", "Leek Spin")                   # written to miku_taps.log
WAIT_CLICK_GRACE_MS = 500    # while waiting for the 1st circle, clicks this soon after your press don't cancel
                             # (an M1 / camera click right after casting killed Virtual Idol + Senbonzakura)
NO_NOTES       = ("Musical Score",)               # moves the macro knows but never taps (awakened move 3)
EARLY_SONGS    = ("Sound Star", "Rolling Girl")   # time these from when blue FIRST showed at the circle's spot (look-back):
                                   # Sound Star's 1st circle usually grows in for ~209 ms, but not always;
                                   # Rolling Girl: now and then ONE circle is recognised 100-260 ms late (its tap
                                   # went late and the song failed) - normal circles are recognised at once (late 0)
LOOKBACK_LOG   = ("Sound Star", "Monitoring")   # only LOG how long these circles took to be recognised
# If a song's 2nd circle comes much sooner than this after the 1st, the 1st was
# recognised late (happened in 5 of 30 Monitoring runs, ~200 ms): the rest of the
# taps are moved earlier by the difference.
FIRST_GAP      = {"Monitoring": 415, "Sound Star": 433}
# If a song's 1st circle shows up LATER than this after your press, note 1 was
# missed (4 of ~45 Sound Star runs: note 1 ~+150 ms never seen, note 2 ~+570 was):
# that circle is note 2, tap 1 is skipped (too late) and taps 2-5 stay on time.
NOTE1_BY_MS    = {"Sound Star": 450}
LOOKBACK_MS    = 400               # how far back that first-blue search may go
SONG_KEYS      = ("F1", "F2", "F3", "F4")         # in Playlist menu order
SONG_NAMES     = ("Magical Cure", "Senbonzakura", "Rolling Girl", "Monitoring")
MENU_KEY       = 4           # Playlist key
SCROLL_GAP_MS  = 120         # gap between the 4 presses when scrolling the menu
LOG_IDLE_END_MS = 6000       # tap logger stops this long after your last tap
HUD_POLL_MS    = 50          # how often the label re-reads slot 3
HUD_POS        = (0.008, 0.075)                   # label position, fraction of the game area

# where the move names are read (fractions of the Roblox game area)
SLOT_X = {1: (0.332, 0.4035), 3: (0.508, 0.5795)}
TEXT_Y = (0.880, 0.916)
GRID_COLS, GRID_ROWS = 24, 4
MAX_DIFF, MARGIN_RATIO, WIDTH_TOL = 0.40, 0.75, 6

BUILT_IN = {   # name: (slot, fingerprint made from your screenshots)
    "Virtual Idol": (1, "64:303100200000020200200046303252530223420224424456231220220223620250250254060220224523520233533452"),
    "Leek Spin":    (3, "57:400000000200023210002000502450542231024315433536502350552532000150023203633330531203013342323203"),
    "Magical Cure": (3, "99:332232231322001032223243442332320222000022224233332333342333102032322132003500000000000000000000"),
    "Senbonzakura": (3, "87:410000300000000020000000524454543444253542202424026432422220222254404034334232443420443450344035"),
    "Rolling Girl": (3, "59:532120322121021005211023432305323503413003152313221325323502355005252303000000000000045000000000"),
    "Monitoring":   (3, "62:505212022105021023121021515431521506414416504315353442520506425506303255000000000000000000000055"),
    "Sound Star":   (1, "65:521000000000020421200000531555035344320432523434005225034022020004214620334553343024330235223420"),
    "Musical Score": (3, "81:503000010000304200000000522224224225403233343345422223422044400220204065242442424255402423434052"),
}
TEACH_ORDER = ("Leek Spin", "Magical Cure", "Senbonzakura", "Rolling Girl", "Monitoring", "Virtual Idol",
               "Sound Star", "Musical Score")

# ---------------- circle look (measured from your screenshots) ----------------
# Sizes below were measured on a maximized Roblox window whose game area was
# 1351 px high. The game area is read from the Roblox window every time you
# cast, so any monitor, taskbar size or Windows scaling sizes itself.
# Play maximized (windowed) or fullscreen.
REF_GAME_H = 1351
SCREEN_SCALE = 0.75  # only used if the game area can't be read


def game_scale(game_h):
    """How big things are in a game area this many px high, compared to the measured one."""
    if not game_h or game_h < 200:
        return SCREEN_SCALE
    return min(2.0, max(0.4, game_h / REF_GAME_H))


CELL = 16            # blue blobs are found on a 1/16 grid (a circle is ~14 cells across)
MIN_CELLS = 30
MIN_SPAN = 7
CLOSE = 60           # close-up half size (px) for reading the digit
KEEP_MS = 120        # a circle not seen for this long is gone
MATCH_PX = 120       # same circle if it moved less than this between frames
MIN_GAP_MS = 150     # two "new" circles closer than this = the same one seen twice
# ------------------------------------------------

import configparser
import ctypes
import ctypes.wintypes as wt
import math
import os
import queue
import subprocess
import sys
import threading
import time
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
ERR_LOG = TAP_LOG = os.devnull              # this version writes no log files
INI = os.path.join(HERE, "MikuSongs_1080p.ini")
PID_FILE = os.path.join(os.environ.get("TEMP") or HERE, "aba_miku_macro.pid")

if sys.stderr is None:                       # pythonw: nowhere to print to
    try:
        sys.stderr = open(os.devnull, "w")
    except OSError:
        pass

# numpy / dxcam live in the user packages folder
_us = os.path.join(os.environ.get("APPDATA") or os.path.expanduser(r"~\AppData\Roaming"),
                   "Python", f"Python{sys.version_info[0]}{sys.version_info[1]}", "site-packages")
if os.path.isdir(_us) and _us not in sys.path:
    sys.path.append(_us)

import numpy as np


def log_error(msg):
    try:
        with open(ERR_LOG, "a", encoding="utf-8") as f:
            f.write(time.strftime("%Y-%m-%d %H:%M:%S") + "  " + msg.rstrip() + "\n")
    except OSError:
        pass


# ============================================================== Win32 bits
user32 = ctypes.WinDLL("user32", use_last_error=True)
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
gdi32 = ctypes.WinDLL("gdi32")

for fn, res, args in [
    (user32.GetDC, ctypes.c_void_p, [ctypes.c_void_p]),
    (user32.ReleaseDC, ctypes.c_int, [ctypes.c_void_p, ctypes.c_void_p]),
    (user32.GetForegroundWindow, ctypes.c_void_p, []),
    (user32.GetWindowThreadProcessId, wt.DWORD, [ctypes.c_void_p, ctypes.POINTER(wt.DWORD)]),
    (user32.GetClientRect, wt.BOOL, [ctypes.c_void_p, ctypes.POINTER(wt.RECT)]),
    (user32.ClientToScreen, wt.BOOL, [ctypes.c_void_p, ctypes.POINTER(wt.POINT)]),
    (user32.GetWindowTextW, ctypes.c_int, [ctypes.c_void_p, ctypes.c_wchar_p, ctypes.c_int]),
    (user32.GetAsyncKeyState, ctypes.c_short, [ctypes.c_int]),
    (user32.CallNextHookEx, ctypes.c_ssize_t, [ctypes.c_void_p, ctypes.c_int, wt.WPARAM, wt.LPARAM]),
    (user32.SetWindowsHookExW, ctypes.c_void_p, [ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p, wt.DWORD]),
    (user32.GetMessageW, wt.BOOL, [ctypes.c_void_p, ctypes.c_void_p, wt.UINT, wt.UINT]),
    (user32.GetParent, ctypes.c_void_p, [ctypes.c_void_p]),
    (user32.GetWindowLongW, ctypes.c_long, [ctypes.c_void_p, ctypes.c_int]),
    (user32.SetWindowLongW, ctypes.c_long, [ctypes.c_void_p, ctypes.c_int, ctypes.c_long]),
    (user32.ShowWindow, wt.BOOL, [ctypes.c_void_p, ctypes.c_int]),
    (user32.FindWindowExW, ctypes.c_void_p, [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_wchar_p, ctypes.c_wchar_p]),
    (user32.PostMessageW, wt.BOOL, [ctypes.c_void_p, wt.UINT, wt.WPARAM, wt.LPARAM]),
    (user32.SendInput, wt.UINT, [wt.UINT, ctypes.c_void_p, ctypes.c_int]),
    (kernel32.GetModuleHandleW, ctypes.c_void_p, [ctypes.c_wchar_p]),
    (kernel32.OpenProcess, ctypes.c_void_p, [wt.DWORD, wt.BOOL, wt.DWORD]),
    (kernel32.CloseHandle, wt.BOOL, [ctypes.c_void_p]),
    (kernel32.TerminateProcess, wt.BOOL, [ctypes.c_void_p, wt.UINT]),
    (kernel32.GetExitCodeProcess, wt.BOOL, [ctypes.c_void_p, ctypes.POINTER(wt.DWORD)]),
    (kernel32.QueryFullProcessImageNameW, wt.BOOL, [ctypes.c_void_p, wt.DWORD, ctypes.c_wchar_p, ctypes.POINTER(wt.DWORD)]),
    (gdi32.CreateCompatibleDC, ctypes.c_void_p, [ctypes.c_void_p]),
    (gdi32.CreateDIBSection, ctypes.c_void_p, [ctypes.c_void_p, ctypes.c_void_p, wt.UINT, ctypes.POINTER(ctypes.c_void_p), ctypes.c_void_p, wt.DWORD]),
    (gdi32.SelectObject, ctypes.c_void_p, [ctypes.c_void_p, ctypes.c_void_p]),
    (gdi32.DeleteObject, wt.BOOL, [ctypes.c_void_p]),
    (gdi32.DeleteDC, wt.BOOL, [ctypes.c_void_p]),
    (gdi32.BitBlt, wt.BOOL, [ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
                             ctypes.c_void_p, ctypes.c_int, ctypes.c_int, wt.DWORD]),
]:
    fn.restype, fn.argtypes = res, args

_freq = ctypes.c_int64()
kernel32.QueryPerformanceFrequency(ctypes.byref(_freq))
QPC_FREQ = _freq.value


def now_ms():
    """High-resolution clock (QueryPerformanceCounter, ms) - same in every process."""
    c = ctypes.c_int64()
    kernel32.QueryPerformanceCounter(ctypes.byref(c))
    return c.value * 1000.0 / QPC_FREQ


def dpi_aware():
    try:
        user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))   # per-monitor v2: real pixels
    except Exception:
        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(2)
        except Exception:
            pass


def rnd(v):
    """AutoHotkey-style rounding (halves go up), so fingerprints match the old ones."""
    return int(math.floor(v + 0.5))


# ---- keys ----
class KEYBDINPUT(ctypes.Structure):
    _fields_ = [("wVk", wt.WORD), ("wScan", wt.WORD), ("dwFlags", wt.DWORD),
                ("time", wt.DWORD), ("dwExtraInfo", ctypes.c_size_t)]


class MOUSEINPUT(ctypes.Structure):
    _fields_ = [("dx", wt.LONG), ("dy", wt.LONG), ("mouseData", wt.DWORD), ("dwFlags", wt.DWORD),
                ("time", wt.DWORD), ("dwExtraInfo", ctypes.c_size_t)]


class _INPUTU(ctypes.Union):
    _fields_ = [("ki", KEYBDINPUT), ("mi", MOUSEINPUT)]


class INPUT(ctypes.Structure):
    _fields_ = [("type", wt.DWORD), ("u", _INPUTU)]


def send_scan(sc, up):
    inp = INPUT(type=1)
    inp.u.ki = KEYBDINPUT(0, sc, 0x0008 | (0x0002 if up else 0), 0, 0)   # SCANCODE (| KEYUP)
    user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))


def digit_scan(n):        # top-row 1..9, 0
    return 0x0B if n == 0 else n + 1


def key_down(vk):
    return bool(user32.GetAsyncKeyState(vk) & 0x8000)


# ---- Roblox window ----
_proc_cache = {}


def roblox_hwnd():
    """The Roblox window if it's the active window, else None. Never raises."""
    try:
        hwnd = user32.GetForegroundWindow()
        if not hwnd:
            return None
        ok = _proc_cache.get(hwnd)
        if ok is None:
            ok = False
            pid = wt.DWORD()
            user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
            h = kernel32.OpenProcess(0x1000, False, pid.value)
            if h:
                buf = ctypes.create_unicode_buffer(520)
                n = wt.DWORD(520)
                if kernel32.QueryFullProcessImageNameW(h, 0, buf, ctypes.byref(n)):
                    ok = buf.value.lower().endswith("robloxplayerbeta.exe")
                kernel32.CloseHandle(h)
            if not ok:
                t = ctypes.create_unicode_buffer(64)
                user32.GetWindowTextW(hwnd, t, 64)
                ok = t.value == "Roblox"
            if len(_proc_cache) > 200:
                _proc_cache.clear()
            _proc_cache[hwnd] = ok
        return hwnd if ok else None
    except Exception:
        return None


def roblox_client():
    """Roblox's game area (x, y, w, h) in screen pixels, or None if it isn't active."""
    hwnd = roblox_hwnd()
    if not hwnd:
        return None
    r, p = wt.RECT(), wt.POINT(0, 0)
    if not user32.GetClientRect(hwnd, ctypes.byref(r)) or not user32.ClientToScreen(hwnd, ctypes.byref(p)):
        return None
    if r.right <= 0 or r.bottom <= 0:
        return None
    return p.x, p.y, r.right, r.bottom


# ---- reading screen pixels (GDI) ----
class GdiGrab:
    def __init__(self):
        self.screen = user32.GetDC(None)
        self.dc = gdi32.CreateCompatibleDC(self.screen)
        self.hbm = None
        self.bits = None
        self.w = self.h = 0

    def grab(self, x, y, w, h):
        """BGRA picture (h, w, 4) of a screen box, or None."""
        if w <= 0 or h <= 0 or w > 8000 or h > 8000:
            return None
        if w > self.w or h > self.h:
            if self.hbm:
                gdi32.DeleteObject(self.hbm)
            self.w, self.h = max(w, self.w), max(h, self.h)
            bi = (ctypes.c_int32 * 10)(40, self.w, -self.h, 0, 0, 0, 0, 0, 0, 0)
            ctypes.memmove(ctypes.addressof(bi) + 12, (ctypes.c_uint16 * 2)(1, 32), 4)
            bits = ctypes.c_void_p()
            self.hbm = gdi32.CreateDIBSection(self.dc, bi, 0, ctypes.byref(bits), None, 0)
            if not self.hbm:
                self.w = self.h = 0
                return None
            gdi32.SelectObject(self.dc, self.hbm)
            self.bits = bits.value
        if not gdi32.BitBlt(self.dc, 0, 0, w, h, self.screen, x, y, 0x00CC0020):
            return None
        buf = (ctypes.c_uint8 * (self.w * self.h * 4)).from_address(self.bits)
        return np.frombuffer(buf, dtype=np.uint8).reshape(self.h, self.w, 4)[:h, :w].copy()


# ============================================================== circle finding
def blue_mask(b, g, r):
    return (b > 200) & (g > 140) & (r < 120)


def middle_run(idx, mid, sc):
    if not len(idx):
        return None
    gap = max(2, int(round(3 * sc)))
    cuts = np.flatnonzero(np.diff(idx) > gap) + 1
    best, bd = None, None
    for run in np.split(idx, cuts):
        d = 0 if run[0] <= mid <= run[-1] else min(abs(run[0] - mid), abs(run[-1] - mid))
        if bd is None or d < bd or (d == bd and len(run) > len(best)):
            best, bd = run, d
    return best


def circle_digit(img, cx, cy, sc):
    """Close-up of a blob's middle: 1 or 3 if it's a note circle with that digit, else 0."""
    half = int(round(CLOSE * sc))
    h, w = img.shape[:2]
    rows = cols = None
    for attempt in (1, 2):
        x0, y0 = max(0, int(cx) - half), max(0, int(cy) - half)
        x1, y1 = min(w, int(cx) + half), min(h, int(cy) + half)
        if x1 - x0 < half or y1 - y0 < half:
            return 0
        box = img[y0:y1, x0:x1].astype(np.int16)
        b, g, r = box[..., 0], box[..., 1], box[..., 2]
        blue = blue_mask(b, g, r)
        white = (r > 215) & (g > 215) & (b > 215)
        dark = (r + g + b < 200) & ~blue
        n = blue.size
        if blue.sum() < 0.30 * n or white.sum() < 0.05 * n or dark.sum() < 0.008 * n:
            return 0
        ink = white | dark
        need = max(2, int(3 * sc))
        rows = middle_run(np.flatnonzero(ink.sum(axis=1) >= need), (y1 - y0) / 2, sc)
        if rows is None:
            return 0
        cols = middle_run(np.flatnonzero(ink[rows[0]:rows[-1] + 1].sum(axis=0) >= need), (x1 - x0) / 2, sc)
        if cols is None:
            return 0
        edge = rows[0] == 0 or cols[0] == 0 or rows[-1] == y1 - y0 - 1 or cols[-1] == x1 - x0 - 1
        if edge and attempt == 1:
            cx, cy = x0 + (cols[0] + cols[-1]) / 2, y0 + (rows[0] + rows[-1]) / 2
            continue
        break
    if rows is None or cols is None:
        return 0
    bh, bw = rows[-1] - rows[0] + 1, cols[-1] - cols[0] + 1
    if bh < 45 * sc or bh > 112 * sc:
        return 0
    a = bw / bh
    return 1 if a < 0.63 else 3 if a < 1.1 else 0


def blue_grid(img, sc=SCREEN_SCALE):
    """Blue cells of a picture on the coarse grid (one cell = CELL px), or None if too small."""
    h, w = img.shape[:2]
    cell = CELL * sc
    gw, gh = int(round(w / cell)), int(round(h / cell))
    if gw < 8 or gh < 8:
        return None
    xs = np.minimum((np.arange(gw) * cell + cell / 2).astype(np.intp), w - 1)
    ys = np.minimum((np.arange(gh) * cell + cell / 2).astype(np.intp), h - 1)
    grid = img[ys[:, None], xs[None, :], :3].astype(np.int16)
    return blue_mask(grid[..., 0], grid[..., 1], grid[..., 2])


def first_blue(hist, gx, gy, seen, floor, base):
    """When did blue first show up at grid spot (gx, gy)? Walks back through
    earlier frames [(shown, mask), ...] while the spot's core stays blue.
    Returns the earliest such frame time, or `seen` if it can't tell."""
    r = 4
    earliest, reached_limit = seen, True
    for shown, mask in reversed(hist):
        if shown >= seen:
            continue
        if shown < seen - LOOKBACK_MS or shown <= floor:
            break
        y0, x0 = max(0, gy - r), max(0, gx - r)
        core = mask[y0:gy + r + 1, x0:gx + r + 1]
        b0 = base[y0:gy + r + 1, x0:gx + r + 1].sum() if base is not None and base.shape == mask.shape else 0
        if core.sum() >= b0 + 3:
            earliest = shown
        else:
            reached_limit = False
            break
    if reached_limit and earliest != seen:
        return seen              # blue there the whole time - not a growing circle, don't trust it
    return earliest


def find_circles(img, digit, sc=SCREEN_SCALE, mask=None):
    """img = BGR(A) picture of the game area -> [(x, y), ...] circle centres (picture px)."""
    h, w = img.shape[:2]
    cell = CELL * sc
    if mask is None:
        mask = blue_grid(img, sc)
    if mask is None:
        return []
    if mask.sum() < MIN_CELLS:
        return []
    found = []
    for n, tx, ty, x0, x1, y0, y1 in blobs(mask):
        if n < MIN_CELLS or x1 - x0 < MIN_SPAN or y1 - y0 < MIN_SPAN:
            continue
        # middle of the blue, then middle of its box (the white digit can split
        # the blue so the first guess lands off to one side at some sizes)
        for cx, cy in (((tx / n) * cell + cell / 2, (ty / n) * cell + cell / 2),
                       ((x0 + x1 + 1) / 2 * cell, (y0 + y1 + 1) / 2 * cell)):
            if circle_digit(img, cx, cy, sc) == digit:
                found.append((cx, cy))
                break
    return found


def blobs(mask):
    """Touching groups of blue cells (8-way, like a flood fill), worked out on
    stretches of each row instead of single cells - fast even when half the
    screen is blue. -> [(cells, sum x, sum y, x0, x1, y0, y1), ...] top-left first."""
    gh, gw = mask.shape
    p = np.zeros((gh, gw + 2), np.int8)
    p[:, 1:-1] = mask
    d = np.diff(p, axis=1)
    ry, ra = np.nonzero(d == 1)           # stretch starts (row, first x)
    _, rb = np.nonzero(d == -1)           # stretch ends (x after the last)
    k = len(ry)
    if not k:
        return []
    parent = list(range(k))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    starts = np.searchsorted(ry, np.arange(gh + 1)).tolist()
    a, b = ra.tolist(), rb.tolist()
    for y in range(1, gh):
        i, i1, j, j1 = starts[y - 1], starts[y], starts[y], starts[y + 1]
        while i < i1 and j < j1:
            if a[j] <= b[i] and a[i] <= b[j]:          # touching (diagonals count)
                ri, rj = root(i), root(j)
                if ri != rj:
                    if ri < rj:
                        parent[rj] = ri
                    else:
                        parent[ri] = rj
            if b[i] < b[j]:
                i += 1
            else:
                j += 1
    roots = np.fromiter((root(i) for i in range(k)), np.intp, k)
    ids, inv = np.unique(roots, return_inverse=True)    # sorted by first stretch = top-left first
    ln = (rb - ra).astype(np.float64)
    n = np.bincount(inv, ln)
    tx = np.bincount(inv, ln * (ra + rb - 1) / 2)
    ty = np.bincount(inv, ln * ry)
    g = len(ids)
    x0 = np.full(g, gw)
    x1 = np.full(g, -1)
    y0 = np.full(g, gh)
    y1 = np.full(g, -1)
    np.minimum.at(x0, inv, ra)
    np.maximum.at(x1, inv, rb - 1)
    np.minimum.at(y0, inv, ry)
    np.maximum.at(y1, inv, ry)
    return [(int(n[q]), tx[q], ty[q], int(x0[q]), int(x1[q]), int(y0[q]), int(y1[q])) for q in range(g)]


class Tracker:
    """Keeps track of the circles on screen; update() returns the NEW ones.
    Circles already there in the first frame belong to something earlier."""

    def __init__(self, sc=SCREEN_SCALE):
        self.tracks, self.first, self.last_new = [], True, -1e9
        self.keep, self.match = KEEP_MS, MATCH_PX * sc

    def update(self, found, shown):
        new = []
        for cx, cy in found:
            best, bd = None, self.match
            for tr in self.tracks:
                d = max(abs(tr[0] - cx), abs(tr[1] - cy))
                if d < bd:
                    best, bd = tr, d
            if best is not None:
                best[0], best[1], best[2] = cx, cy, shown
            else:
                self.tracks.append([cx, cy, shown])
                if not self.first and shown - self.last_new >= MIN_GAP_MS:
                    new.append((cx, cy))
                    self.last_new = shown
        self.tracks = [tr for tr in self.tracks if shown - tr[2] <= self.keep]
        self.first = False
        return new


# ============================================================== circle watcher (own process)
def watcher_process(conn):
    """Runs in its own process so screen reading can never delay a tap. Watches
    every frame for the asked-for circles and sends back the exact time each new
    one was shown: ("circle", req, t) ... ("done", req)."""
    dpi_aware()
    cam, kind = None, "gdi"
    try:
        import dxcam
        cam = dxcam.create(output_color="BGRA", processor_backend="numpy")
        kind = "fast"
    except Exception:
        log_error("[circle watcher] fast capture unavailable, using the slower kind:\n" + traceback.format_exc())
    gdi = GdiGrab()
    sw, sh = (cam.width, cam.height) if cam else (99999, 99999)
    try:
        conn.send(("ready", kind))
    except Exception:
        return
    job = None
    while True:
        try:
            if job is None or conn.poll():
                msg = conn.recv()
                if msg[0] == "quit":
                    break
                if msg[0] == "cancel":
                    if job and job["req"] == msg[1]:
                        job = None
                    continue
                if msg[0] == "watch":
                    _, req, digit, press, deadline, region, early = msg
                    x, y, w, h = region
                    x0, y0, x1, y1 = max(0, x), max(0, y), min(sw, x + w), min(sh, y + h)
                    job = {"req": req, "digit": digit, "deadline": deadline, "region": (x0, y0, x1, y1),
                           "tracker": Tracker(game_scale(h)), "sc": game_scale(h), "early": early, "hist": [], "base": None,
                           "last": -1e9, "frames": 0, "work": 0.0, "worst": 0.0, "prev": None,
                           "grab": 0.0, "skipped": 0}
                    continue
            if now_ms() > job["deadline"]:
                conn.send(("done", job["req"]))
                job = None
                continue
            x0, y0, x1, y1 = job["region"]
            if cam is not None:
                g0 = now_ms()
                img = cam.grab(region=(x0, y0, x1, y1), copy=False)
                if img is None:
                    time.sleep(0.0005)
                    continue
                job["grab"] += now_ms() - g0
                job["skipped"] += max(0, int(getattr(cam._duplicator, "accumulated_frames", 1)) - 1)
                shown = cam._duplicator.latest_frame_ticks * 1000.0 / QPC_FREQ
            else:
                t0 = now_ms()
                img = gdi.grab(x0, y0, x1 - x0, y1 - y0)
                shown = (t0 + now_ms()) / 2
                if img is None:
                    time.sleep(0.005)
                    continue
            if shown == job["prev"]:
                continue                     # same frame as last time
            job["prev"] = shown
            w0 = now_ms()
            mask = blue_grid(img, job["sc"])
            found = find_circles(img, job["digit"], job["sc"], mask=mask)
            if job["early"] and mask is not None:
                if job["base"] is None:
                    job["base"] = mask
                hist = job["hist"]
                hist.append((shown, mask))
                while hist and hist[0][0] < shown - LOOKBACK_MS - 50:
                    hist.pop(0)
            new = job["tracker"].update(found, shown)
            spent = now_ms() - w0
            job["frames"] += 1
            job["work"] += spent
            job["worst"] = max(job["worst"], spent)
            for cx, cy in new:
                t = shown
                if job["early"] and mask is not None:
                    t = first_blue(job["hist"], int(cx // (CELL * job["sc"])), int(cy // (CELL * job["sc"])), shown,
                                   job["last"] + MIN_GAP_MS, job["base"])
                job["last"] = t
                conn.send(("stats", job["req"], job["frames"], job["work"] / job["frames"], job["worst"],
                           job["grab"] / job["frames"], job["skipped"], job["sc"]))
                conn.send(("circle", job["req"], t, shown))
        except (EOFError, BrokenPipeError, ConnectionError):
            break                            # the macro closed
        except Exception:
            log_error("[circle watcher] " + traceback.format_exc())
            if job:
                try:
                    conn.send(("done", job["req"]))
                except Exception:
                    break
                job = None
            try:
                if cam is not None:
                    cam.release()
                import dxcam
                cam = dxcam.create(output_color="BGRA", processor_backend="numpy")
            except Exception:
                cam = None
    try:
        if cam is not None:
            cam.release()
    except Exception:
        pass


class Watcher:
    """The macro's side of the circle watcher."""

    def __init__(self):
        import multiprocessing as mp
        self.lock = threading.Lock()
        self.events = {}           # req -> list of circle times, plus "done" flag
        self.kind = None           # "fast" / "gdi" once it's up
        self.req = 0
        self.alive = False
        self.conn, child = mp.Pipe()
        self.proc = mp.Process(target=watcher_process, args=(child,), daemon=True)
        self.proc.start()
        threading.Thread(target=self._reader, daemon=True).start()

    def _reader(self):
        while True:
            try:
                msg = self.conn.recv()
            except Exception:
                self.alive = False
                log_error("circle watcher stopped - no circle timing until F9")
                return
            if msg[0] == "ready":
                self.kind, self.alive = msg[1], True
            elif msg[0] in ("circle", "done", "stats"):
                with self.lock:
                    ev = self.events.get(msg[1])
                    if ev is not None:
                        if msg[0] == "circle":     # (req, first blue, recognised)
                            ev["times"].append(msg[2] if ev["use_early"] else msg[3])
                            ev["early"].append(msg[2])
                            ev["seen"].append(msg[3])
                        elif msg[0] == "stats":
                            ev["stats"] = msg[2:]
                        else:
                            ev["done"] = True

    def start(self, digit, press, region, wait_ms, name=""):
        use_early = name in EARLY_SONGS
        look_back = use_early or name in LOOKBACK_LOG
        with self.lock:
            self.req += 1
            req = self.req
            self.events = {req: {"times": [], "early": [], "seen": [], "stats": None, "done": False,
                                 "use_early": use_early}}
        try:
            self.conn.send(("watch", req, digit, press, press + wait_ms, region, look_back))
        except Exception:
            self.alive = False
        return req

    def times(self, req):
        with self.lock:
            ev = self.events.get(req)
            return (list(ev["times"]), ev["done"]) if ev else ([], True)

    def extra(self, req):
        """(first-blue times, recognised times, (frames, avg ms, worst ms) or None) for the log."""
        with self.lock:
            ev = self.events.get(req)
            return (list(ev["early"]), list(ev["seen"]), ev["stats"]) if ev else ([], [], None)

    def cancel(self, req):
        try:
            self.conn.send(("cancel", req))
        except Exception:
            pass

    def stop(self):
        try:
            self.conn.send(("quit",))
        except Exception:
            pass


# ============================================================== move names (fingerprints)
def sig_from_img(img):
    """Fingerprint of the white text in a picture: (width %, cells) or None."""
    h, w = img.shape[:2]
    white = (img[..., 0] >= 128) & (img[..., 1] >= 128) & (img[..., 2] >= 128)
    n = int(white.sum())
    if n < w * h * 0.03:
        return None
    rows = np.flatnonzero(white.sum(axis=1) >= 2)
    cols = np.flatnonzero(white.sum(axis=0) >= 1)
    if not len(rows) or not len(cols):
        return None
    top, bot, left, right = rows[0], rows[-1], cols[0], cols[-1]
    bw, bh = right - left + 1, bot - top + 1
    if bw < 6 or bh < 4:
        return None
    box = white[top:bot + 1, left:right + 1]
    ri = (np.arange(bh) * GRID_ROWS) // bh
    ci = (np.arange(bw) * GRID_COLS) // bw
    idx = (ri[:, None] * GRID_COLS + ci[None, :]).ravel()
    cells = np.bincount(idx, weights=box.ravel().astype(np.float64), minlength=GRID_ROWS * GRID_COLS)
    tot = np.bincount(idx, minlength=GRID_ROWS * GRID_COLS)
    vals = [rnd(c * 9 / t) if t else 0 for c, t in zip(cells, tot)]
    return rnd(bw * 100 / w), vals


def sig_diff(a, b):
    if abs(a[0] - b[0]) > WIDTH_TOL or len(a[1]) != len(b[1]):
        return 1.0
    diff = sum(abs(x - y) for x, y in zip(a[1], b[1]))
    total = sum(x + y for x, y in zip(a[1], b[1]))
    return diff / total if total else 1.0


def sig_to_str(s):
    return f"{s[0]}:" + "".join(str(v) for v in s[1])


def str_to_sig(s):
    p = s.split(":")
    if len(p) != 2 or len(p[1]) != GRID_ROWS * GRID_COLS or not p[0].isdigit():
        return None
    return int(p[0]), [int(c) for c in p[1]]


class Names:
    def __init__(self):
        self.gdi = GdiGrab()
        self.cache = {}
        self.refs = []
        self.lock = threading.Lock()         # the label and a key press can both read
        self.load()

    def load(self):
        refs = []
        taught = self._ini()
        for name, (slot, s) in BUILT_IN.items():
            refs.append((name, slot, str_to_sig(s)))
            for t in taught.get(name, "").split("|"):
                sig = str_to_sig(t)
                if sig:
                    refs.append((name, slot, sig))
        self.refs = refs

    def _ini(self):
        cp = configparser.ConfigParser()
        cp.optionxform = str
        try:
            cp.read(INI, encoding="utf-8")
            return dict(cp["Taught"]) if cp.has_section("Taught") else {}
        except Exception:
            return {}

    def slot_sig(self, slot, client, cached=True):
        cx, cy, cw, ch = client
        x, x2 = rnd(cx + SLOT_X[slot][0] * cw), rnd(cx + SLOT_X[slot][1] * cw)
        y, y2 = rnd(cy + TEXT_Y[0] * ch), rnd(cy + TEXT_Y[1] * ch)
        w, h = x2 - x, y2 - y
        if w < 8 or h < 4 or w > 4000 or h > 1000:
            return None
        with self.lock:
            img = self.gdi.grab(x, y, w, h)
            if img is None:
                return None
            key = hash(((img[..., :3] >= 128).all(axis=2)).tobytes())
            if cached and self.cache.get(slot, (None,))[0] == key:
                return self.cache[slot][1]
            sig = sig_from_img(img)
            self.cache[slot] = (key, sig)
            return sig

    def match(self, slot, sig):
        """-> (name or "", best diff, best guess, {name: diff})"""
        if sig is None:
            return "", 1.0, "", {}
        best = {}
        for name, s, ref in self.refs:
            if s == slot:
                d = sig_diff(sig, ref)
                if d < best.get(name, 2):
                    best[name] = d
        ranked = sorted(best.items(), key=lambda kv: kv[1])
        if not ranked:
            return "", 1.0, "", best
        guess, diff = ranked[0]
        second = ranked[1][1] if len(ranked) > 1 else 1.0
        ok = diff <= MAX_DIFF and diff <= second * MARGIN_RATIO
        return (guess if ok else ""), diff, guess, best

    def read(self, slot, client=None, cached=True):
        client = client or roblox_client()
        if not client:
            return "", 1.0, "", None
        sig = self.slot_sig(slot, client, cached)
        name, diff, guess, _ = self.match(slot, sig)
        return name, diff, guess, sig

    def teach(self, name):
        slot = BUILT_IN[name][0]
        client = roblox_client()
        if not client:
            return False
        sig = self.slot_sig(slot, client, cached=False)
        if sig is None:
            return False
        taught = self._ini()
        old = [s for s in taught.get(name, "").split("|") if s][:2]
        taught[name] = "|".join([sig_to_str(sig)] + old)
        cp = configparser.ConfigParser()
        cp.optionxform = str
        cp["Taught"] = taught
        with open(INI, "w", encoding="utf-8") as f:
            cp.write(f)
        self.load()
        return True

    def forget(self):
        try:
            os.remove(INI)
        except OSError:
            pass
        self.load()


# ============================================================== timings table
def load_timings():
    timings, problems = {}, []
    for name, text in SONG_TIMES.items():
        if not text.strip() and name in FOLLOW_SONGS:
            continue                         # follows its circles, no line needed
        waits = []
        for tok in text.replace(",", " ").split():
            try:
                v = float(tok)
            except ValueError:
                problems.append(f"{name}: '{tok}' is not a number - that song is OFF")
                waits = None
                break
            if v < 0:
                problems.append(f"{name}: waits can't be negative - that song is OFF")
                waits = None
                break
            waits.append(v)
        if waits is None:
            continue
        if not waits:
            problems.append(f"{name}: no numbers - that song is OFF")
            continue
        t, times = 0.0, []
        for w in waits:
            t += w
            times.append(t)
        timings[name] = times
    return timings, problems


def log_run(title, body):
    try:
        with open(TAP_LOG, "a", encoding="utf-8") as f:
            f.write(time.strftime("%H:%M:%S") + "  " + title + "\n      " + body + "\n")
    except OSError:
        pass


# ============================================================== the macro
VK = {"F1": 0x70, "F2": 0x71, "F3": 0x72, "F4": 0x73, "F5": 0x74, "F6": 0x75, "F7": 0x76,
      "F8": 0x77, "F9": 0x78, "END": 0x23, "ENTER": 0x0D, "ESC": 0x1B, "SLASH": 0xBF,
      "CTRL": 0x11, "ALT": 0x12}
NOTE = "♪ "


class Macro:
    def __init__(self, ui):
        self.ui = ui
        self.timings, self.problems = load_timings()
        self.names = Names()
        self.watcher = Watcher()
        self.events = queue.Queue()
        self.busy = False            # a move / song pick is running
        self.waiting = False         # waiting for a first circle
        self.playing = False         # taps are going out (a click stops them)
        self.following = False
        self.abort = False
        self.paused = False          # chat pause
        self.auto = True
        self.log_armed = False
        self.logging = None          # tap logger: list of tap times while logging
        self.teaching_until = 0
        self.busy_press = None       # latest move press while busy: (m, t)
        self.down = set()            # keys held (to ignore auto-repeat)
        self.hud_hold_until = 0
        self.stop_why = ""
        threading.Thread(target=self._player, daemon=True).start()

    # ---------------- keyboard (runs in the hook thread: must be quick) ----------------
    def on_key(self, vk, down, injected):
        """Return True to keep the key from the game."""
        if injected:
            return False
        if not down:
            self.down.discard(vk)
            return False
        repeat = vk in self.down
        self.down.add(vk)
        ctrl, alt = key_down(VK["CTRL"]), key_down(VK["ALT"])
        if vk == VK["END"] and ctrl:
            self.events.put(("exit",))
            return True
        if not roblox_hwnd():
            return False
        if self.paused:
            if vk in (VK["ENTER"], VK["ESC"]):
                self.resume()
            return False
        if self.teaching_until:
            if now_ms() < self.teaching_until and (0x30 <= vk <= 0x37 or vk == VK["ESC"]):
                self.teaching_until = 0
                self.events.put(("teach_key", vk - 0x30 if vk != VK["ESC"] else -1))
                return True
            if now_ms() >= self.teaching_until:
                self.teaching_until = 0
        if vk == VK["SLASH"]:
            self.paused, self.abort = True, True
            self.ui.tip("Paused (chat)", 0)
            return False
        if vk in (0x31, 0x33):                         # 1 / 3: always reaches the game
            m = vk - 0x30
            t = now_ms()
            if self.logging is not None and not repeat and m == self.logging[0]:
                self.logging[1].append(t)
            elif not repeat:
                if self.busy:
                    self.busy_press = (m, t)
                else:
                    self.events.put(("move", m, t))
            return False
        if repeat:
            return vk in (VK["F1"], VK["F2"], VK["F3"], VK["F4"], VK["F6"], VK["F7"], VK["F8"], VK["F9"])
        if vk in (VK["F1"], VK["F2"], VK["F3"], VK["F4"]):
            self.events.put(("song", vk - VK["F1"] + 1))
            return True
        if vk == VK["F6"]:
            self.auto = not self.auto
            if not self.auto:
                self.abort = True
            self.ui.tip("Auto-notes " + ("ON" if self.auto else "OFF"), 1500)
            return True
        if vk == VK["F7"]:
            self.log_armed = not self.log_armed
            self.ui.tip("Tap logger armed: use move 1 or 3, then tap its notes by hand"
                        if self.log_armed else "Tap logger off", 0 if self.log_armed else 1200)
            return True
        if vk == VK["F8"]:
            if ctrl and alt:
                self.events.put(("forget",))
            elif ctrl:
                self.teaching_until = now_ms() + 6000
                self.ui.tip("TEACH: press 0 Leek Spin, 1 Magical Cure, 2 Senbonzakura,\n"
                            "3 Rolling Girl, 4 Monitoring, 5 Virtual Idol,\n"
                            "6 Sound Star, 7 Musical Score (Esc = cancel)", 6000)
            else:
                self.events.put(("details",))
            return True
        if vk == VK["F9"]:
            self.events.put(("reload",))
            return True
        return False

    def on_click(self):
        if self.playing:
            self.abort = True
        if self.paused:
            self.resume()

    def resume(self):
        if self.paused:
            self.paused = False
            self.ui.tip("Resumed", 800)

    # ---------------- player thread ----------------
    def _player(self):
        while True:
            ev = self.events.get()
            kind = ev[0]
            try:
                if kind == "exit":
                    self.ui.quit()
                elif kind == "reload":
                    self.ui.reload()
                elif kind == "move":
                    self.move(ev[1], ev[2])
                elif kind == "song":
                    self.pick_song(ev[1])
                elif kind == "details":
                    self.details()
                elif kind == "forget":
                    self.names.forget()
                    self.ui.tip("Forgot all taught names - using the built-in ones", 1500)
                elif kind == "teach_key":
                    self.teach(ev[1])
            except Exception:
                log_error("skipped a glitch: " + traceback.format_exc())
                self.ui.tip("Macro skipped a glitch - still running", 2500)
                for n in (1, 3):
                    if not key_down(0x30 + n):
                        send_scan(digit_scan(n), True)
            finally:
                self.busy = self.waiting = self.playing = self.following = False
                self.busy_press = None

    def stopped(self, check_click=None):
        """True when the notes must stop: chat pause, F6, Roblox not active, or a click."""
        if self.abort or self.paused or not roblox_hwnd():
            self.stop_why = ("chat pause" if self.paused else "Roblox not active" if not roblox_hwnd()
                             else "F6 / cancelled")
            return True
        if check_click is not None:
            now = (key_down(0x01), key_down(0x02))
            if (now[0] and not check_click[0]) or (now[1] and not check_click[1]):
                self.stop_why = "left click" if now[0] and not check_click[0] else "right click"
                return True
            check_click[0], check_click[1] = now
        return False

    def wait_until(self, t, click):
        """Precise wait until clock time t (ms; or a function giving it, asked
        again every few ms). False if stopped meanwhile."""
        target = t if callable(t) else (lambda: t)
        while True:
            if self.stopped(click):
                return False
            r = target() - now_ms()
            if r <= 0:
                return True
            if r > 2.5:
                time.sleep(min(r - 1.5, 5) / 1000.0)
            # last ~1.5 ms: spin

    def tap(self, m):
        sc = digit_scan(m)
        send_scan(sc, False)
        t = now_ms() + KEY_HOLD_MS
        while now_ms() < t:
            r = t - now_ms()
            if r > 2.5:
                time.sleep((r - 1.5) / 1000.0)
        send_scan(sc, True)

    def hud(self, text, color, hold_ms=0):
        self.ui.hud(text, color)
        if hold_ms:
            self.hud_hold_until = now_ms() + hold_ms

    def name_for(self, m):
        if m == 1:   # Sound Star only when slot 1 clearly says so; anything else = Virtual Idol
            return "Sound Star" if self.names.read(1, cached=False)[0] == "Sound Star" else "Virtual Idol"
        return self.names.read(3, cached=False)[0]

    def move(self, m, press):
        self.busy, self.abort = True, False
        name = self.name_for(m)
        if self.log_armed:
            self.log_armed = False
            return self.tap_logger(m, name, press)
        if not self.auto or name in NO_NOTES:
            return
        if not name:
            return self.ui.tip(f"Slot {m} not recognised - no notes (F8 for details)", 1200)
        if name not in self.timings and name not in FOLLOW_SONGS:
            return self.ui.tip(f"No timings for {name} - check its line in SONG TIMINGS", 2000)
        if not self.watcher.alive:
            return self.ui.tip("Circle watcher isn't running - no notes (F9 restarts it)", 2500)
        client = roblox_client()
        if not client:
            return
        # ---- wait for the first circle (a new press restarts / switches the wait) ----
        self.waiting = True
        self.hud(NOTE + name + "  waiting for circle", "FFFF66")
        req = self.watcher.start(1 if m == 1 else 3, press, client, 120000, name)
        try:
            first = None
            click = [key_down(0x01), key_down(0x02)]   # a NEW click cancels the wait too (after the grace)
            while first is None:
                if now_ms() - press < WAIT_CLICK_GRACE_MS:
                    click[0], click[1] = key_down(0x01), key_down(0x02)   # clicks this early don't count
                    stop = self.stopped()
                else:
                    stop = self.stopped(click)
                if stop:
                    if name in LOG_SONGS:
                        log_run(f"{name} STOPPED while waiting for its 1st circle: {self.stop_why}"
                                f" {rnd(now_ms() - press)} ms after your press", "(no taps)")
                    return self.hud(NOTE + name + " stopped", "909090", 1000)
                bp, self.busy_press = self.busy_press, None
                if bp:                               # you pressed 1 or 3 again meanwhile
                    m, press = bp
                    name = self.name_for(m)
                    if name in NO_NOTES:
                        return self.hud(NOTE + name + "  (no notes)", "909090", 1000)
                    if not name or (name not in self.timings and name not in FOLLOW_SONGS):
                        return self.ui.tip(f"Slot {m} not recognised - no notes", 1200)
                    self.watcher.cancel(req)
                    req = self.watcher.start(1 if m == 1 else 3, press, client, 120000, name)
                    self.hud(NOTE + name + "  waiting for circle", "FFFF66")
                times, _ = self.watcher.times(req)
                if times:
                    first = times[0]
                elif now_ms() - press > CIRCLE_WAIT_MS:
                    if name in LOG_SONGS:
                        log_run(f"{name}: NO CIRCLE seen within {CIRCLE_WAIT_MS} ms of your press", "(no taps)")
                    return self.hud(NOTE + name + "  no circle seen", "909090", 1500)
                else:
                    time.sleep(0.001)
            self.waiting = False
            if name in FOLLOW_SONGS:
                self.follow(m, name, press, req, first)
            else:
                self.timed(m, name, press, req, first)
        finally:
            self.watcher.cancel(req)

    def timed(self, m, name, press, req, anchor):
        self.playing = True
        click = [key_down(0x01), key_down(0x02)]
        self.hud(NOTE + name + "  playing", "00FFFF")
        sent = []
        fix = {"shift": 0.0, "done": name not in FIRST_GAP, "note2": False}
        if name in FIRST_GAP and name in NOTE1_BY_MS and anchor - press > NOTE1_BY_MS[name]:
            fix["note2"], fix["shift"] = True, float(FIRST_GAP[name])   # that circle was note 2

        def due(t):
            if not fix["done"]:                       # was the 1st circle recognised late?
                times, _ = self.watcher.times(req)
                expect = FIRST_GAP[name]
                if len(times) >= 2:
                    fix["done"] = True
                    gap = times[1] - times[0]
                    if fix["note2"] and gap < 300:    # no - it was note 1 after all, just seen late
                        fix["note2"], fix["shift"] = False, 0.0
                    if not fix["note2"] and 120 <= gap <= expect - 85:
                        fix["shift"] = expect - gap
                        self.hud(NOTE + name + f"  playing (1st circle seen {rnd(fix['shift'])} late - fixed)", "00FFFF")
                elif now_ms() - anchor > expect + 400:
                    fix["done"] = True
            return anchor - fix["shift"] + NOTE_OFFSET_MS + t

        for i, t in enumerate(self.timings[name][:MAX_TAPS.get(name, 999)]):
            if i == 0 and fix["note2"]:
                continue                              # note 1 already went by unseen
            if not self.wait_until(lambda: due(t), click):
                if name in LOG_SONGS:
                    self.log_song(name, f"timed, STOPPED by {self.stop_why}" + self._fixnote(fix), press, req, anchor, sent)
                return self.hud(NOTE + name + " stopped", "909090", 1000)
            sent.append(now_ms() - anchor)
            self.tap(m)
        if name in LOG_SONGS:
            self.log_song(name, "timed" + self._fixnote(fix), press, req, anchor, sent)
        self.hud(NOTE + name + " taps: " + " / ".join(str(rnd(s)) for s in sent)
                 + f"  (circle +{rnd(anchor - press)})", "00FFFF", 2500)

    @staticmethod
    def _fixnote(fix):
        if fix.get("note2"):
            return ", note 1 not seen -> 1st circle was note 2, tap 1 skipped"
        return f", 1st circle seen {rnd(fix['shift'])} late -> taps moved" if fix["shift"] else ""

    def follow(self, m, name, press, req, first):
        self.following = self.playing = True
        delay = FOLLOW_SONGS[name] + NOTE_OFFSET_MS
        click = [key_down(0x01), key_down(0x02)]
        self.hud(NOTE + name + f"  following (circle +{rnd(first - press)})", "00FFFF")
        done, due, sent, last = 0, [], [], first
        pending = None
        while True:
            if self.stopped(click):
                self.log_song(name, f"follow {FOLLOW_SONGS[name]}, STOPPED by {self.stop_why}", press, req, first, sent)
                return self.hud(NOTE + name + " stopped", "909090", 1000)
            times, _ = self.watcher.times(req)
            while done < len(times):
                due.append(times[done] + delay)
                last = times[done]
                done += 1
            if self.busy_press:
                pending = self.busy_press
            t = now_ms()
            if due and t >= due[0]:
                due.pop(0)
                sent.append(now_ms() - first)
                self.tap(m)
                if len(sent) >= MAX_TAPS.get(name, 999):
                    break                   # that's all its notes
                continue
            if not due and (t - last > FOLLOW_END_MS or (pending and t - last > 600)):
                break
            r = due[0] - t if due else 99
            if r > 2.5:
                time.sleep(min(r - 1.5, 1) / 1000.0)
        self.log_song(name, f"follow {FOLLOW_SONGS[name]}", press, req, first, sent)
        self.hud(NOTE + name + " taps: " + " / ".join(str(rnd(s)) for s in sent)
                 + f"  ({done} circles, follow)", "00FFFF", 2500)
        if pending:                         # a move you pressed as the song ended
            self.events.put(("move",) + tuple(pending))

    def log_song(self, name, how, press, req, first, sent):
        if name not in LOG_SONGS:
            return
        times, _ = self.watcher.times(req)
        early, seen, stats = self.watcher.extra(req)
        body = ("circles at: " + "  ".join(str(rnd(t - first)) for t in times)
                + "\n      taps at:    " + "  ".join(str(rnd(s)) for s in sent))
        if name in EARLY_SONGS or name in LOOKBACK_LOG:
            body += "\n      recognised late by: " + "  ".join(str(rnd(b - a)) for a, b in zip(early, seen))
        if stats:
            body += (f"\n      watcher: {stats[0]} frames, grab {stats[3]:.1f} ms + check {stats[1]:.1f} ms each"
                     f" (worst check {stats[2]:.0f}), frames skipped: {stats[4]}"
                     + (f", size x{stats[5]:.2f}" if len(stats) > 5 else ""))
        log_run(f"{name} ({how})  circle +{rnd(first - press)}", body)

    def pick_song(self, idx):
        self.busy, self.abort = True, False
        t = now_ms()
        self.tap(MENU_KEY)
        for _ in range(idx - 1):
            if not self.wait_until(t + SCROLL_GAP_MS, None):
                return self.ui.tip("Cancelled", 1000)
            t = now_ms()
            self.tap(MENU_KEY)
        self.ui.tip(SONG_NAMES[idx - 1], 1000)

    def tap_logger(self, m, name, press):
        label = name or f"move {m} (name not recognised)"
        self.ui.tip(f"LOGGING {label}: tap the notes...", 0)
        client = roblox_client()
        req = self.watcher.start(1 if m == 1 else 3, press, client, 20000, name) if client and self.watcher.alive else None
        self.logging = (m, [])
        try:
            shown = 0
            while True:
                time.sleep(0.02)
                taps = self.logging[1]
                if self.abort or self.paused or not roblox_hwnd():
                    return self.ui.tip("Logging cancelled", 1200)
                if len(taps) != shown:
                    shown = len(taps)
                    self.ui.tip(f"LOGGING {label}: {shown} tap(s)", 0)
                if taps and now_ms() - taps[-1] > LOG_IDLE_END_MS:
                    break
                if not taps and now_ms() - press > 15000:
                    return self.ui.tip("No taps heard", 1500)
            circles = self.watcher.times(req)[0] if req else []
            base = circles[0] if circles else press
            note = "" if circles else "\n(no circle was seen - this line counts from your key press)"
            prev, waits = base, []
            for t in taps:
                waits.append(str(max(0, rnd(t - prev))))
                prev = t
            key = name or f"move {m}"
            line = f'"{key}": "{"  ".join(waits)}",'
            self.ui.clipboard(line)
            self.ui.tip(f"{label}: {len(taps)} taps logged - this line is copied:\n{line}\n"
                        f"Paste it over the {key} line in SONG_TIMES, save, press F9.{note}", 10000)
        finally:
            self.logging = None
            if req:
                self.watcher.cancel(req)

    def details(self):
        client = roblox_client()
        if not client:
            return
        msg = ""
        for slot in (1, 3):
            sig = self.names.slot_sig(slot, client, cached=False)
            name, diff, guess, allm = self.names.match(slot, sig)
            msg += f"Slot {slot}: " + (name or ("dark / no text" if sig is None else f"NOT SURE (best: {guess})"))
            if sig is not None:
                msg += f"   text width {sig[0]}%\n   " + "   ".join(f"{n} {d:.2f}" for n, d in allm.items())
            msg += "\n"
        msg += f"Circle watcher: {self.watcher.kind or 'not running'}\n"
        self.ui.tip(msg + f"Match needs <= {MAX_DIFF} and <= {MARGIN_RATIO} x the next best", 6000)
        boxes = []
        cx, cy, cw, ch = client
        for slot in (1, 3):
            x, x2 = rnd(cx + SLOT_X[slot][0] * cw), rnd(cx + SLOT_X[slot][1] * cw)
            y, y2 = rnd(cy + TEXT_Y[0] * ch), rnd(cy + TEXT_Y[1] * ch)
            boxes.append((x - 3, y - 3, x2 - x + 6, y2 - y + 6))
        self.ui.frames(boxes, 2500)

    def teach(self, k):
        if k < 0:
            return self.ui.tip("Teach cancelled", 1000)
        name = TEACH_ORDER[k]
        if self.names.teach(name):
            self.ui.tip(f"Saved how '{name}' looks on slot {BUILT_IN[name][0]} on your screen.", 2000)
        else:
            self.ui.tip(f"Slot {BUILT_IN[name][0]} looks dark / empty - is the move off cooldown? Nothing saved.", 3000)

    # ---------------- the label (called from the UI thread) ----------------
    def poll_hud(self):
        if self.busy or now_ms() < self.hud_hold_until:
            return None
        client = roblox_client()
        if not client:
            return False
        name, diff, guess, sig = self.names.read(3, client)
        star = "★ Sound Star  |  " if self.names.read(1, client)[0] == "Sound Star" else ""
        if name:
            self.ui.hud(f"{star}{NOTE}{name}  {diff:.2f}", "33FF66")
        elif sig is None:
            self.ui.hud(star + NOTE + "-  (slot 3 dark)", "909090")
        else:
            self.ui.hud(f"{star}{NOTE}? {guess}  {diff:.2f}", "FFA030")
        return client


# ============================================================== keyboard hook thread
class KBDLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [("vkCode", wt.DWORD), ("scanCode", wt.DWORD), ("flags", wt.DWORD),
                ("time", wt.DWORD), ("dwExtraInfo", ctypes.c_size_t)]


HOOKPROC = ctypes.WINFUNCTYPE(ctypes.c_ssize_t, ctypes.c_int, wt.WPARAM, wt.LPARAM)


def run_hook(macro):
    def proc(code, wparam, lparam):
        try:
            if code == 0:
                k = ctypes.cast(lparam, ctypes.POINTER(KBDLLHOOKSTRUCT)).contents
                down = wparam in (0x100, 0x104)          # WM_KEYDOWN / WM_SYSKEYDOWN
                if macro.on_key(k.vkCode, down, bool(k.flags & 0x10)):
                    return 1                             # keep this key from the game
        except Exception:
            log_error("key hook: " + traceback.format_exc())
        return user32.CallNextHookEx(None, code, wparam, lparam)

    cb = HOOKPROC(proc)
    run_hook.cb = cb                                     # keep it alive
    hook = user32.SetWindowsHookExW(13, ctypes.cast(cb, ctypes.c_void_p), kernel32.GetModuleHandleW(None), 0)
    if not hook:
        log_error(f"keyboard hook failed (error {ctypes.get_last_error()})")
        return
    msg = wt.MSG()
    while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
        pass


# ============================================================== tray icon (by the clock)
WNDPROC = ctypes.WINFUNCTYPE(ctypes.c_ssize_t, ctypes.c_void_p, wt.UINT, wt.WPARAM, wt.LPARAM)


class WNDCLASSW(ctypes.Structure):
    _fields_ = [("style", wt.UINT), ("lpfnWndProc", WNDPROC), ("cbClsExtra", ctypes.c_int),
                ("cbWndExtra", ctypes.c_int), ("hInstance", ctypes.c_void_p), ("hIcon", ctypes.c_void_p),
                ("hCursor", ctypes.c_void_p), ("hbrBackground", ctypes.c_void_p),
                ("lpszMenuName", ctypes.c_wchar_p), ("lpszClassName", ctypes.c_wchar_p)]


class NOTIFYICONDATAW(ctypes.Structure):
    _fields_ = [("cbSize", wt.DWORD), ("hWnd", ctypes.c_void_p), ("uID", wt.UINT), ("uFlags", wt.UINT),
                ("uCallbackMessage", wt.UINT), ("hIcon", ctypes.c_void_p), ("szTip", ctypes.c_wchar * 128),
                ("dwState", wt.DWORD), ("dwStateMask", wt.DWORD), ("szInfo", ctypes.c_wchar * 256),
                ("uVersion", wt.UINT), ("szInfoTitle", ctypes.c_wchar * 64), ("dwInfoFlags", wt.DWORD),
                ("guidItem", ctypes.c_ubyte * 16), ("hBalloonIcon", ctypes.c_void_p)]


class ICONINFO(ctypes.Structure):
    _fields_ = [("fIcon", wt.BOOL), ("xHotspot", wt.DWORD), ("yHotspot", wt.DWORD),
                ("hbmMask", ctypes.c_void_p), ("hbmColor", ctypes.c_void_p)]


shell32 = ctypes.WinDLL("shell32")
for fn, res, args in [
    (shell32.Shell_NotifyIconW, wt.BOOL, [wt.DWORD, ctypes.c_void_p]),
    (user32.RegisterClassW, wt.WORD, [ctypes.c_void_p]),
    (user32.CreateWindowExW, ctypes.c_void_p, [wt.DWORD, ctypes.c_wchar_p, ctypes.c_wchar_p, wt.DWORD, ctypes.c_int,
                                               ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_void_p,
                                               ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p]),
    (user32.DefWindowProcW, ctypes.c_ssize_t, [ctypes.c_void_p, wt.UINT, wt.WPARAM, wt.LPARAM]),
    (user32.RegisterWindowMessageW, wt.UINT, [ctypes.c_wchar_p]),
    (user32.CreatePopupMenu, ctypes.c_void_p, []),
    (user32.AppendMenuW, wt.BOOL, [ctypes.c_void_p, wt.UINT, ctypes.c_size_t, ctypes.c_wchar_p]),
    (user32.TrackPopupMenu, wt.BOOL, [ctypes.c_void_p, wt.UINT, ctypes.c_int, ctypes.c_int, ctypes.c_int,
                                      ctypes.c_void_p, ctypes.c_void_p]),
    (user32.DestroyMenu, wt.BOOL, [ctypes.c_void_p]),
    (user32.GetCursorPos, wt.BOOL, [ctypes.POINTER(wt.POINT)]),
    (user32.SetForegroundWindow, wt.BOOL, [ctypes.c_void_p]),
    (user32.GetSystemMetrics, ctypes.c_int, [ctypes.c_int]),
    (user32.CreateIconIndirect, ctypes.c_void_p, [ctypes.POINTER(ICONINFO)]),
    (user32.LoadIconW, ctypes.c_void_p, [ctypes.c_void_p, ctypes.c_void_p]),
    (user32.TranslateMessage, wt.BOOL, [ctypes.c_void_p]),
    (user32.DispatchMessageW, ctypes.c_ssize_t, [ctypes.c_void_p]),
    (gdi32.CreateBitmap, ctypes.c_void_p, [ctypes.c_int, ctypes.c_int, wt.UINT, wt.UINT, ctypes.c_void_p]),
]:
    fn.restype, fn.argtypes = res, args


def make_tray_icon():
    """A small teal note circle (like the game's), drawn here - no icon file needed."""
    n = user32.GetSystemMetrics(49) or 16                       # small-icon size at this DPI
    yy, xx = np.mgrid[0:n, 0:n] + 0.5
    d = np.hypot(xx - n / 2, yy - n / 2)
    disc = np.clip(n / 2 - 0.5 - d + 0.5, 0, 1)                # smooth-edged circle
    dot = np.clip(n * 0.2 - d + 0.5, 0, 1)                     # white middle
    px = np.zeros((n, n, 4), np.float64)
    teal = np.array([0xBB, 0xC5, 0x39], np.float64)            # BGR of Miku teal #39C5BB
    px[..., :3] = teal * (1 - dot[..., None]) + 255 * dot[..., None]
    px[..., 3] = 255 * disc
    px = px.round().astype(np.uint8)
    screen = user32.GetDC(None)
    bi = (ctypes.c_int32 * 10)(40, n, -n, 0, 0, 0, 0, 0, 0, 0)
    ctypes.memmove(ctypes.addressof(bi) + 12, (ctypes.c_uint16 * 2)(1, 32), 4)
    bits = ctypes.c_void_p()
    color = gdi32.CreateDIBSection(screen, bi, 0, ctypes.byref(bits), None, 0)
    user32.ReleaseDC(None, screen)
    mask = gdi32.CreateBitmap(n, n, 1, 1, None)
    icon = None
    if color and mask and bits.value:
        ctypes.memmove(bits.value, px.tobytes(), n * n * 4)
        icon = user32.CreateIconIndirect(ctypes.byref(ICONINFO(True, 0, 0, mask, color)))
    for b in (color, mask):
        if b:
            gdi32.DeleteObject(b)
    return icon or user32.LoadIconW(None, ctypes.c_void_p(32512))   # plain app icon if drawing failed


class Tray:
    """Icon by the clock: right-click (or click) it -> Reload / Exit. Runs its own thread."""
    WM_TRAY = 0x8001
    CMD_RELOAD, CMD_EXIT = 1, 2

    def __init__(self, ui):
        self.ui, self.hwnd, self.nid = ui, None, None
        self.proc = WNDPROC(self._proc)                     # keep it alive
        threading.Thread(target=self._run, daemon=True).start()

    def _run(self):
        try:
            hinst = kernel32.GetModuleHandleW(None)
            wc = WNDCLASSW(lpfnWndProc=self.proc, hInstance=hinst, lpszClassName="MikuMacroTray")
            user32.RegisterClassW(ctypes.byref(wc))
            self.hwnd = user32.CreateWindowExW(0, "MikuMacroTray", "Miku macro", 0, 0, 0, 0, 0,
                                               None, None, hinst, None)   # never shown
            if not self.hwnd:
                return log_error(f"tray icon: no window (error {ctypes.get_last_error()})")
            self.taskbar_created = user32.RegisterWindowMessageW("TaskbarCreated")
            nid = NOTIFYICONDATAW()
            nid.cbSize = ctypes.sizeof(NOTIFYICONDATAW)
            nid.hWnd, nid.uID, nid.uFlags = self.hwnd, 1, 0x1 | 0x2 | 0x4    # MESSAGE | ICON | TIP
            nid.uCallbackMessage, nid.hIcon = self.WM_TRAY, make_tray_icon()
            nid.szTip = "Miku macro - right-click to close"
            self.nid = nid
            self._add()
            msg = wt.MSG()
            while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
                user32.TranslateMessage(ctypes.byref(msg))
                user32.DispatchMessageW(ctypes.byref(msg))
        except Exception:
            log_error("tray icon: " + traceback.format_exc())

    def _add(self):
        if self.nid is not None and not shell32.Shell_NotifyIconW(0, ctypes.byref(self.nid)):   # NIM_ADD
            log_error("tray icon: Windows refused to add it")

    def remove(self):
        try:
            if self.nid is not None:
                shell32.Shell_NotifyIconW(2, ctypes.byref(self.nid))                          # NIM_DELETE
        except Exception:
            pass

    def _proc(self, hwnd, msg, wp, lp):
        try:
            if msg == self.WM_TRAY:
                if (lp & 0xFFFF) in (0x0202, 0x0205):        # left / right button released on the icon
                    self._menu()
                return 0
            if msg == getattr(self, "taskbar_created", -1):  # Explorer restarted: put the icon back
                self._add()
                return 0
        except Exception:
            log_error("tray icon: " + traceback.format_exc())
        return user32.DefWindowProcW(hwnd, msg, wp, lp)

    def _menu(self):
        m = user32.CreatePopupMenu()
        user32.AppendMenuW(m, 0x1, 0, "Miku macro")                      # greyed title
        user32.AppendMenuW(m, 0x800, 0, None)                            # separator
        user32.AppendMenuW(m, 0x0, self.CMD_RELOAD, "Reload  (F9)")
        user32.AppendMenuW(m, 0x0, self.CMD_EXIT, "Exit  (Ctrl+End)")
        p = wt.POINT()
        user32.GetCursorPos(ctypes.byref(p))
        user32.SetForegroundWindow(self.hwnd)                            # so the menu closes on click-away
        cmd = user32.TrackPopupMenu(m, 0x0100 | 0x0080 | 0x0002, p.x, p.y, 0, self.hwnd, None)  # RETURNCMD|NONOTIFY|RIGHTBUTTON
        user32.PostMessageW(self.hwnd, 0, 0, 0)
        user32.DestroyMenu(m)
        if cmd == self.CMD_EXIT:
            self.ui.quit()
        elif cmd == self.CMD_RELOAD:
            self.ui.reload()


# ============================================================== UI (label + tips)
class UI:
    def __init__(self):
        import tkinter as tk
        self.tk = tk
        self.root = tk.Tk()
        self.root.withdraw()
        self.q = queue.Queue()
        self.macro = None
        self.hud_win, self.hud_lbl = self._overlay("#000000", 0.75, ("Segoe UI", 9, "bold"))
        self.tip_win, self.tip_lbl = self._overlay("#202020", 0.92, ("Segoe UI", 9))
        self.hud_pos = None
        self.hud_text = None
        self.tip_until = 0
        self.frames_wins = [self._frame_win() for _ in range(2)]
        self.root.after(15, self._pump)
        self.root.after(HUD_POLL_MS, self._hud_tick)
        self.root.after(30, self._click_tick)
        self.tray = Tray(self)

    def _overlay(self, bg, alpha, font):
        tk = self.tk
        w = tk.Toplevel(self.root)
        w.overrideredirect(True)
        w.attributes("-topmost", True)
        w.attributes("-alpha", 0.0)
        w.configure(bg=bg)
        lbl = tk.Label(w, bg=bg, fg="#FFFFFF", font=font, justify="left", padx=5, pady=1)
        lbl.pack()
        w.geometry("+-3000+-3000")
        w.update_idletasks()
        hwnd = user32.GetParent(w.winfo_id()) or w.winfo_id()
        ex = user32.GetWindowLongW(hwnd, -20)
        user32.SetWindowLongW(hwnd, -20, ex | 0x80000 | 0x20 | 0x80 | 0x08000000)   # layered, click-through, toolwindow, no-activate
        user32.ShowWindow(hwnd, 4)                       # show without taking focus
        w.alpha = alpha
        return w, lbl

    # ---- thread-safe requests (from the player / hook threads) ----
    def hud(self, text, color):
        self.q.put(("hud", text, color))

    def tip(self, text, ms):
        self.q.put(("tip", text, ms))

    def frames(self, boxes, ms):
        self.q.put(("frames", boxes, ms))

    def clipboard(self, text):
        self.q.put(("clip", text))

    def quit(self):
        self.q.put(("quit",))

    def reload(self):
        self.q.put(("reload",))

    # ---- UI thread ----
    def _pump(self):
        try:
            while True:
                item = self.q.get_nowait()
                kind = item[0]
                if kind == "hud":
                    self._set_hud(item[1], item[2])
                elif kind == "tip":
                    self.tip_lbl.configure(text=item[1])
                    self.tip_win.geometry("+20+20")
                    self.tip_win.attributes("-alpha", self.tip_win.alpha)
                    self.tip_until = now_ms() + (item[2] if item[2] else 10 ** 9)
                elif kind == "frames":
                    self._show_frames(item[1], item[2])
                elif kind == "clip":
                    self.root.clipboard_clear()
                    self.root.clipboard_append(item[1])
                elif kind == "quit":
                    return self._quit()
                elif kind == "reload":
                    return self._reload()
        except queue.Empty:
            pass
        except Exception:
            log_error("UI: " + traceback.format_exc())
        if self.tip_until and now_ms() > self.tip_until:
            self.tip_win.attributes("-alpha", 0.0)
            self.tip_until = 0
        self.root.after(15, self._pump)

    def _set_hud(self, text, color):
        if text != self.hud_text:
            self.hud_lbl.configure(text=text, fg="#" + color)
            self.hud_text = text

    def _hud_tick(self):
        try:
            if self.macro:
                client = self.macro.poll_hud()
                if client is False:                      # Roblox not active: hide the label
                    self.hud_win.attributes("-alpha", 0.0)
                    self.hud_pos = None
                elif client:
                    pos = (rnd(client[0] + HUD_POS[0] * client[2]), rnd(client[1] + HUD_POS[1] * client[3]))
                    if pos != self.hud_pos:
                        self.hud_win.geometry(f"+{pos[0]}+{pos[1]}")
                        self.hud_win.attributes("-alpha", self.hud_win.alpha)
                        self.hud_pos = pos
        except Exception:
            log_error("label: " + traceback.format_exc())
        self.root.after(HUD_POLL_MS, self._hud_tick)

    def _click_tick(self):
        # clicks: stop playing notes / end a chat pause (no mouse hook needed)
        try:
            if self.macro and (self.macro.playing or self.macro.paused):
                pass   # the player checks clicks itself while playing
            if self.macro and self.macro.paused and roblox_hwnd() and (key_down(0x01) or key_down(0x02)):
                self.macro.resume()
        except Exception:
            pass
        self.root.after(30, self._click_tick)

    def _frame_win(self):
        """A click-through green outline (for F8), hidden until used."""
        tk = self.tk
        f = tk.Toplevel(self.root)
        f.overrideredirect(True)
        f.attributes("-topmost", True)
        f.configure(bg="#00FF00")
        f.attributes("-transparentcolor", "#010101")
        f.inner = tk.Frame(f, bg="#010101")
        f.inner.place(x=2, y=2, width=10, height=10)
        f.attributes("-alpha", 0.0)
        f.geometry("20x20+-3000+-3000")
        f.update_idletasks()
        hwnd = user32.GetParent(f.winfo_id()) or f.winfo_id()
        user32.SetWindowLongW(hwnd, -20, user32.GetWindowLongW(hwnd, -20) | 0x80000 | 0x20 | 0x80 | 0x08000000)
        user32.ShowWindow(hwnd, 4)
        return f

    def _show_frames(self, boxes, ms):
        for f, (x, y, w, h) in zip(self.frames_wins, boxes):
            f.geometry(f"{w}x{h}+{x}+{y}")
            f.inner.place(x=2, y=2, width=w - 4, height=h - 4)
            f.attributes("-alpha", 1.0)
        self.root.after(ms, self._clear_frames)

    def _clear_frames(self):
        for f in self.frames_wins:
            f.attributes("-alpha", 0.0)

    def _quit(self):
        self.tray.remove()
        try:
            self.macro.watcher.stop()
        except Exception:
            pass
        try:
            os.remove(PID_FILE)
        except OSError:
            pass
        self.root.destroy()
        os._exit(0)

    def _reload(self):
        self.tray.remove()
        try:
            self.macro.watcher.stop()
            os.remove(PID_FILE)
        except Exception:
            pass
        subprocess.Popen([sys.executable, os.path.abspath(__file__)], cwd=HERE)
        self.root.destroy()
        os._exit(0)


# ============================================================== start
def close_old_copies():
    """Only one macro at a time: close an older copy of this one, and the old
    AutoHotkey version (miku_songs.ahk) so they don't both tap."""
    try:
        with open(PID_FILE) as f:
            old = int(f.read().strip() or 0)
        if old and old != os.getpid():
            h = kernel32.OpenProcess(0x0001 | 0x1000, False, old)
            if h:
                buf = ctypes.create_unicode_buffer(520)
                n = wt.DWORD(520)
                if kernel32.QueryFullProcessImageNameW(h, 0, buf, ctypes.byref(n)) and "python" in buf.value.lower():
                    kernel32.TerminateProcess(h, 0)
                kernel32.CloseHandle(h)
    except (OSError, ValueError):
        pass
    try:
        with open(PID_FILE, "w") as f:
            f.write(str(os.getpid()))
    except OSError:
        pass
    closed = 0
    hwnd = None
    while True:   # AutoHotkey scripts each have a hidden window titled with their path
        hwnd = user32.FindWindowExW(None, hwnd, "AutoHotkey", None)
        if not hwnd:
            break
        t = ctypes.create_unicode_buffer(512)
        user32.GetWindowTextW(hwnd, t, 512)
        if "miku_songs.ahk" in t.value.lower():
            user32.PostMessageW(hwnd, 0x0010, 0, 0)      # WM_CLOSE: it exits normally
            closed += 1
    return closed


def main():
    dpi_aware()
    sys.setswitchinterval(0.0005)            # hand the CPU between threads quickly (tap timing)
    closed_ahk = close_old_copies()
    ui = UI()
    macro = Macro(ui)
    ui.macro = macro
    threading.Thread(target=run_hook, args=(macro,), daemon=True).start()
    msg = "Miku macro (Python) loaded - auto-notes ON"
    if closed_ahk:
        msg += "\n(closed the old AutoHotkey version)"
    for p in macro.problems:
        msg += "\n!! " + p
    msg += "\nF8 = reading details  |  F9 = reload  |  Ctrl+End = exit"
    ui.tip(msg, 10000 if macro.problems else 3500)

    def check_watcher():
        if not macro.watcher.alive:
            log_error("circle watcher didn't start within 10 s")
            ui.tip("!! Circle watcher didn't start - notes are off. Try START again", 10000)
        elif macro.watcher.kind != "fast":
            ui.tip("Note: fast screen capture isn't available - using the slower kind (+-10 ms)", 6000)
    ui.root.after(10000, check_watcher)
    ui.root.mainloop()


def selftest():
    """py miku.pyw --selftest : checks the parts work on this PC, then exits."""
    dpi_aware()
    print("Python", sys.version.split()[0], sys.executable)
    print("numpy", np.__version__)
    t, problems = load_timings()
    print("timings ok for:", ", ".join(t), "| problems:", problems or "none")
    w = Watcher()
    t0 = time.time()
    while not w.alive and time.time() - t0 < 15:
        time.sleep(0.05)
    print(f"circle watcher: {'UP (' + w.kind + ')' if w.alive else 'DID NOT START'} after {time.time() - t0:.1f} s")
    h = user32.SetWindowsHookExW(13, ctypes.cast(HOOKPROC(lambda c, wp, lp: user32.CallNextHookEx(None, c, wp, lp)), ctypes.c_void_p),
                                 kernel32.GetModuleHandleW(None), 0)
    print("keyboard hook:", "ok" if h else f"FAILED ({ctypes.get_last_error()})")
    if h:
        user32.UnhookWindowsHookEx(ctypes.c_void_p(h))
    w.stop()
    print("SELFTEST DONE")


if __name__ == "__main__":
    import multiprocessing
    multiprocessing.freeze_support()
    if "--selftest" in sys.argv:
        selftest()
        sys.exit(0)
    try:
        main()
    except Exception:
        log_error("macro stopped:\n" + traceback.format_exc())
        raise
