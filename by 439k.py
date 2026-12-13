import argparse
import ast
import dis
import importlib.util
import json
import marshal
import math
import os
import queue
import random
import re
import shutil
import struct
import subprocess
import sys
import threading
import time
import traceback
import types
import zipfile
import zlib
import base64
import bz2
import lzma
import binascii
import codecs
import io
import colorsys

VERSION = '2.1'
TITLE = 'CRACK MAGIC V.%s' % VERSION
LOGO = [
    '                                            .       ✦       .         *        .',
    '                 *           .         ·      .         .',
    '',
    '    ▄██▄  ████  ▄▄    ▄██▄  ███▀  ██▄██▓ ▄▄     ███ ██ ▄██▄   ██ █▓      ▄',
    '    ██▀█  ██▒█▒ ███   ██▀█  ███   ███▀█▒ ███   ██▀█ ██ ██▀█   ██ █▒     ██',
    '   ▓█ ▄  ██▄█▒ ██▀█  ▓█ ▄  ██▄   ██ ▓█░ ██▀█  ██▄▄ ██ ▓█ ▄   ▓█ █░      ██',
    '   ▓▓▄█▒ ███▄  ██▄██ ▓▓▄█▒ ███   ██ ▒█  ██▄██ ▓███ ██ ▓▓▄█▒   ███░      ██',
    '  ▒██▀░ ██▒█▒ ▓█ ██ ▒██▀░ ███▄  ██ ░█▒ ▓█ ██ ▒██▀ ██ ▒██▀░   ▒█░  █▓   ██ █▓',
    '  ░▒▒ ░ ░▓░▓░ ▒▒ ▓█ ░▒▒ ░ ▒▒▓▒  ░▒ ░ ░ ▒▒ ▓█ ░▒ ▒ ▓  ░▒▒ ░   ░ ░  ▓▒   ██ ▓▒',
    '   ░▒    ▒░▒░  ▒ ▒░  ░▒   ░▒▒░  ░░   ░  ▒ ▒░  ░ ░ ▒░  ░▒     ░░░  ▒    ██ ▒',
    '  ░      ░ ░   ░ ▒  ░     ░░░   ░  ░    ░ ▒  ░░ ░ ▒░ ░        ░░  ░    ██ ░',
    '  ░░     ░       ░░ ░░    ░░       ░      ░░    ░ ░  ░░        ░  ░   ███ ░',
    '  ░                 ░                                ░        ░   ░       ░',
]

try:
    import msvcrt
except ImportError:
    msvcrt = None

if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PY = sys.executable
OUT_DIR = os.path.join(BASE_DIR, 'tool', 'crackmagic', 'out')
TOOLS_FILE = os.path.join(BASE_DIR, 'tools.json')
CONFIG_FILE = os.path.join(BASE_DIR, 'crackmagic.json')

STARS = [
    '                .       ✦       .         *        .        ',
    '        *           .         ·      .         .           ',
]

COLOR = True
_INITIAL_CP = None

def setup_console():
    """Force UTF-8 + VT processing. Survives cp1252 / cp850 consoles."""
    global _INITIAL_CP
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding='utf-8', errors='replace')
        except Exception:
            pass
    if os.name == 'nt':
        try:
            import ctypes
            k32 = ctypes.windll.kernel32
            _INITIAL_CP = k32.GetConsoleOutputCP()
            k32.SetConsoleOutputCP(65001)
            k32.SetConsoleCP(65001)
        except Exception:
            pass
        try:
            import ctypes
            k32 = ctypes.windll.kernel32
            handle = k32.GetStdHandle(-11)
            mode = ctypes.c_uint32()
            if k32.GetConsoleMode(handle, ctypes.byref(mode)):
                k32.SetConsoleMode(handle, mode.value | 0x0001 | 0x0004)
        except Exception:
            pass

def restore_console():
    if os.name == 'nt' and _INITIAL_CP:
        try:
            import ctypes
            ctypes.windll.kernel32.SetConsoleOutputCP(_INITIAL_CP)
            ctypes.windll.kernel32.SetConsoleCP(_INITIAL_CP)
        except Exception:
            pass
    try:
        sys.stdout.write(reset_color() + '\n')
        sys.stdout.flush()
    except Exception:
        pass

def clear_screen():
    if os.name == 'nt':
        os.system('cls')
    else:
        sys.stdout.write('\033[2J\033[H')
        sys.stdout.flush()

_FONT_RAW = r'''
A= ▄▄▄      |▒████▄    |▒██  ▀█▄  |░██▄▄▄▄██ | ▓█   ▓██▒| ▒▒   ▓▒█░|  ▒   ▒▒ ░|  ░   ▒   |      ░  ░|
B= ▄▄▄▄   |▓█████▄ |▒██▒ ▄██|▒██░█▀  |░▓█  ▀█▓|░▒▓███▀▒|▒░▒   ░ | ░    ░ | ░      |      ░ |
C= ▄████▄  |▒██▀ ▀█  |▒▓█    ▄ |▒▓▓▄ ▄██▒|▒ ▓███▀ ░|░ ░▒ ▒  ░|  ░  ▒   |░        |░ ░      |░        |
D=▓█████▄ |▒██▀ ██▌|░██   █▌|░▓█▄   ▌|░▒████▓ | ▒▒▓  ▒ | ░ ▒  ▒ | ░ ░  ░ |   ░    | ░      |
E=▓█████ |▓█   ▀ |▒███   |▒▓█  ▄ |░▒████▒|░░ ▒░ ░| ░ ░  ░|   ░   |   ░  ░|       |
F=  █████▒|▓██   ▒ |▒████ ░ |░▓█▒  ░ |░▒█░    | ▒ ░    | ░      | ░ ░    |        |        |
G=  ▄████ | ██▒ ▀█▒|▒██░▄▄▄░|░▓█  ██▓|░▒▓███▀▒| ░▒   ▒ |  ░   ░ |░ ░   ░ |      ░ |        |
H= ██░ ██ |▓██░ ██▒|▒██▀▀██░|░▓█ ░██ |░▓█▒░██▓| ▒ ░░▒░▒| ▒ ░▒░ ░| ░  ░░ ░| ░  ░  ░|        |
I= ██▓|▓██▒|▒██▒|░██░|░██░|░▓  | ▒ ░| ▒ ░| ░  |    |
J= ▄▄▄██▀▀▀|   ▒██   |   ░██   |▓██▄██▓  | ▓███▒   | ▒▓▒▒░   | ▒ ░▒░   | ░ ░ ░   | ░   ░   |         |
K= ██ ▄█▀| ██▄█▒ |▓███▄░ |▓██ █▄ |▒██▒ █▄|▒ ▒▒ ▓▒|░ ░▒ ▒░|░ ░░ ░ |░  ░   |       |
L= ██▓    |▓██▒    |▒██░    |▒██░    |░██████▒|░ ▒░▓  ░|░ ░ ▒  ░|  ░ ░   |    ░  ░|        |
M= ███▄ ▄███▓|▓██▒▀█▀ ██▒|▓██    ▓██░|▒██    ▒██ |▒██▒   ░██▒|░ ▒░   ░  ░|░  ░      ░|░      ░   |       ░   |           |
N= ███▄    █ | ██ ▀█   █ |▓██  ▀█ ██▒|▓██▒  ▐▌██▒|▒██░   ▓██░|░ ▒░   ▒ ▒ |░ ░░   ░ ▒░|   ░   ░ ░ |         ░ |           |
O= ▒█████  |▒██▒  ██▒|▒██░  ██▒|▒██   ██░|░ ████▓▒░|░ ▒░▒░▒░ |  ░ ▒ ▒░ |░ ░ ░ ▒  |    ░ ░  |         |
P= ██▓███  |▓██░  ██▒|▓██░ ██▓▒|▒██▄█▓▒ ▒|▒██▒ ░  ░|▒▓▒░ ░  ░|░▒ ░     |░░       |         |         |
Q=  █████  |▒██▓  ██▒|▒██▒  ██░|░██  █▀ ░|░▒███▒█▄ |░░ ▒▒░ ▒ | ░ ▒░  ░ |   ░   ░ |    ░    |         |
R= ██▀███  |▓██ ▒ ██▒|▓██ ░▄█ ▒|▒██▀▀█▄  |░██▓ ▒██▒|░ ▒▓ ░▒▓░|  ░▒ ░ ▒░|  ░░   ░ |   ░     |         |
S=  ██████ |▒██    ▒ |░ ▓██▄   |  ▒   ██▒|▒██████▒▒|▒ ▒▓▒ ▒ ░|░ ░▒  ░ ░|░  ░  ░  |      ░  |         |
T=▄▄▄█████▓|▓  ██▒ ▓▒|▒ ▓██░ ▒░|░ ▓██▓ ░ |  ▒██▒ ░ |  ▒ ░░   |    ░    |  ░      |         |         |
U= █    ██ | ██  ▓██▒|▓██  ▒██░|▓▓█  ░██░|▒▒█████▓ |░▒▓▒ ▒ ▒ |░░▒░ ░ ░ | ░░░ ░ ░ |   ░     |         |
V= ██▒   █▓|▓██░   █▒| ▓██  █▒░|  ▒██ █░░|   ▒▀█░  |   ░ ▐░  |   ░ ░░  |     ░░  |      ░  |     ░   |
W= █     █░|▓█░ █ ░█░|▒█░ █ ░█ |░█░ █ ░█ |░░██▒██▓ |░ ▓░▒ ▒  |  ▒ ░ ░  |  ░   ░  |    ░    |         |
X=▒██   ██▒|▒▒ █ █ ▒░|░░  █   ░| ░ █ █ ▒ |▒██▒ ▒██▒|▒▒ ░ ░▓ ░|░░   ░▒ ░| ░    ░  | ░    ░  |         |
Y=▓██   ██▓| ▒██  ██▒|  ▒██ ██░|  ░ ▐██▓░|  ░ ██▒▓░|   ██▒▒▒ | ▓██ ░▒░ | ▒ ▒ ░░  | ░ ░     | ░ ░     |
Z=▒███████▒|▒ ▒ ▒ ▄▀░|░ ▒ ▄▀▒░ |  ▄▀▒   ░|▒███████▒|░▒▒ ▓░▒░▒|░░▒ ▒ ░ ▒|░ ░ ░ ░ ░|  ░ ░    |░        |
0= ▄▄▄▄  |▓█████▄|▒██  ▀█|░██▄▄▄█| ▓█   ▓| ▒▒   ▓|  ▒   ▒|  ░   ▒|  █████|       |
1=    ▄▄|  ▄███|    ███|    ███|    ███|    ███|    ███|    ███|  ▄█████|       |
.=   |   |   |   |██▓|▒▓▒|░▒ |░  | ░ | ░ |
 = | | | | | | | | |
'''

ROWS = 10
FONT = {}
for _line in _FONT_RAW.strip('\n').split('\n'):
    if '=' not in _line:
        continue
    _ch, _data = _line.split('=', 1)
    FONT[_ch] = _data.split('|')[:ROWS]

_SQ_PRIO = {' ': 0, '░': 1, '▒': 2, '▄': 3, '▀': 3, '▓': 4, '█': 5}

def _squeeze_glyph(glyph, factor):
    out = []
    for row in glyph:
        cells = []
        for i in range(0, len(row), factor):
            chunk = row[i:i + factor]
            cells.append(max(chunk, key=lambda c: _SQ_PRIO.get(c, 0)))
        out.append(''.join(cells).rstrip())
    return out

def render_text(text, factor=1):
    glyphs = []
    for ch in text.upper():
        glyph = FONT.get(ch, FONT[' '])
        width = max(len(g) for g in glyph)
        glyph = [r.ljust(width) for r in glyph]
        if factor > 1:
            glyph = _squeeze_glyph(glyph, factor)
        width = max(len(g) for g in glyph) if glyph else 1
        glyphs.append([r.ljust(width) for r in glyph])
    rows = [''] * ROWS
    for glyph in glyphs:
        for i in range(ROWS):
            rows[i] += glyph[i] + ' '
    return [r.rstrip() for r in rows]

def build_banner(title, author, max_width):
    factor = 1
    body = render_text(title, 1)
    while max(len(r) for r in body) > max_width - 2 and factor < 3:
        factor += 1
        body = render_text(title, factor)
    width = max(len(r) for r in body)
    if width > max_width - 2:
        return None
    out = [s.center(width)[:width].rstrip() for s in STARS]
    out.append('')
    out += [r.center(width) for r in body]
    if author:
        out += ['', author.center(width)]
    return out

def compact_banner(title, author, width):
    width = max(24, width)
    return ['', title.center(width).rstrip(), author.center(width).rstrip(), '']

def rgb_escape(r, g, b):
    if not COLOR:
        return ''
    return '\033[38;2;%d;%d;%dm' % (r, g, b)

def reset_color():
    if not COLOR:
        return ''
    return '\033[0m'

def bold(s):
    return s if not COLOR else '\033[1m' + s + '\033[0m'

def dim(s):
    return s if not COLOR else '\033[38;2;110;110;110m' + s + '\033[0m'

def blend_color(c1, c2, t):
    t = max(0.0, min(1.0, t))
    return (int(c1[0] + (c2[0] - c1[0]) * t),
            int(c1[1] + (c2[1] - c1[1]) * t),
            int(c1[2] + (c2[2] - c1[2]) * t))

def gradient(start_color, end_color, steps):
    steps = max(1, steps)
    return [blend_color(start_color, end_color, i / max(1, steps - 1)) for i in range(steps)]

THEMES = {
    'Néon':       {'banner': ((135, 206, 250), (138, 43, 226)), 'box': ((255, 140, 0), (138, 43, 226)), 'accent': (0, 255, 255)},
    'Cyber':      {'banner': ((0, 255, 200), (255, 0, 180)), 'box': ((255, 0, 120), (0, 200, 255)), 'accent': (255, 80, 200)},
    'Matrix':     {'banner': ((0, 255, 70), (0, 120, 30)), 'box': ((0, 220, 60), (0, 90, 20)), 'accent': (120, 255, 120)},
    'Feu':        {'banner': ((255, 230, 0), (255, 30, 0)), 'box': ((255, 180, 0), (200, 0, 0)), 'accent': (255, 200, 0)},
    'Glace':      {'banner': ((200, 240, 255), (0, 90, 200)), 'box': ((120, 200, 255), (0, 40, 120)), 'accent': (180, 230, 255)},
    'Or':         {'banner': ((255, 240, 150), (180, 120, 0)), 'box': ((255, 210, 90), (140, 90, 0)), 'accent': (255, 220, 120)},
    'Sang':       {'banner': ((255, 120, 120), (120, 0, 0)), 'box': ((220, 40, 40), (60, 0, 0)), 'accent': (255, 90, 90)},
    'Rainbow':    {'banner': ((255, 0, 0), (150, 0, 255)), 'box': ((0, 255, 200), (255, 0, 150)), 'accent': (255, 255, 255)},
    'Monochrome': {'banner': ((255, 255, 255), (90, 90, 90)), 'box': ((200, 200, 200), (70, 70, 70)), 'accent': (220, 220, 220)},
}
DEFAULT_THEME = 'Néon'

def resolve_theme(name):
    return THEMES.get(name) or THEMES[DEFAULT_THEME]

def animate_rainbow(steps=360):
    step = 0
    while True:
        r, g, b = colorsys.hsv_to_rgb((step % steps) / float(steps), 0.85, 1.0)
        yield (int(r * 255), int(g * 255), int(b * 255))
        step += 1

def adjust_brightness(color, factor):
    r, g, b = color
    return (max(0, min(255, int(r * factor))),
            max(0, min(255, int(g * factor))),
            max(0, min(255, int(b * factor))))

GLITCH_CHARS = '@#$%&*+=-?/\\|<>[]{}01'

def glitch_text(line, intensity):
    out = ''
    for c in line:
        if c != ' ' and random.random() < intensity:
            out += random.choice(GLITCH_CHARS)
        else:
            out += c
    return out

def ascii_glitch_intro(ascii_lines, duration=1.2):
    steps = 20
    delay = max(0.01, duration / steps)
    sys.stdout.write('\033[2J\033[H')
    for i in range(steps):
        t = i / (steps - 1)
        r, g, b = blend_color((138, 43, 226), (0, 120, 255), t)
        sys.stdout.write('\033[H')
        for line in ascii_lines:
            sys.stdout.write('%s%s%s\n' % (rgb_escape(r, g, b), glitch_text(line, 1.0 - t), reset_color()))
        sys.stdout.write('\033[J')
        sys.stdout.flush()
        time.sleep(delay)
    time.sleep(0.05)

def animate_color_cycle(c1, c2, steps=100):
    step, direction = 0, 1
    while True:
        yield blend_color(c1, c2, step / max(1, steps - 1))
        step += direction
        if step >= steps - 1:
            direction = -1
        elif step <= 0:
            direction = 1

def animate_float_cycle(a, b, steps=100):
    step, direction = 0, 1
    while True:
        yield a + (b - a) * (step / max(1, steps - 1))
        step += direction
        if step >= steps - 1:
            direction = -1
        elif step <= 0:
            direction = 1

def edge_mask_for(box_width, box_height, step, frac=0.7):
    perim = 2 * (box_width + box_height - 2)
    visible = max(1, int(perim * frac))
    return [(i - step) % perim < visible for i in range(perim)]

def build_box(title, items, box_width, box_height=None, padding=2):
    inner_w = max(8, box_width - 2)
    lines = [title.center(inner_w)[:inner_w], '─' * inner_w]
    for it in items:
        lines.append((' ' * padding + it).ljust(inner_w)[:inner_w])
    if box_height is None:
        box_height = len(lines)
    box_height = max(3, box_height)
    if len(lines) < box_height:
        lines += [' ' * inner_w] * (box_height - len(lines))
    else:
        lines = lines[:box_height]
    return lines

def _shimmer_text(text, base_rgb, phase, spread=10):
    width = len(text)
    if width == 0 or not COLOR:
        return text
    pos = phase % max(1, width)
    out = []
    for idx, ch in enumerate(text):
        dist = abs(idx - pos)
        dist = min(dist, width - dist)
        intensity = max(0.0, 1.0 - dist / max(1, spread))
        r, g, b = adjust_brightness(base_rgb, 0.65 + 0.95 * intensity)
        out.append('%s%s' % (rgb_escape(r, g, b), ch))
    out.append(reset_color())
    return ''.join(out)

def render_frame(ascii_lines, box, color_escape, edge_mask, box_width, box_height, padding,
                 left_margin=2, box_colors=None, selected_box=None, shimmer_phase=0, pulse=1.0,
                 ascii_offset_x=0):
    if box_colors is None:
        box_colors = [None]
    out = []
    for line in ascii_lines or []:
        out.append('%s%s%s%s' % (color_escape, ' ' * max(0, int(ascii_offset_x)), line, reset_color()))
    out.append('')
    inner_w = max(1, box_width - 2)
    for y in range(box_height + 2):
        specific_color = box_colors[0] if box_colors else None
        if isinstance(specific_color, list):
            base_rgb = specific_color[min(y, len(specific_color) - 1)]
        elif specific_color is not None:
            base_rgb = specific_color
        else:
            base_rgb = (135, 206, 250)
        if selected_box is not None:
            base_rgb = adjust_brightness(base_rgb, 1.05 + 0.35 * max(0.0, min(1.0, pulse)))
        esc = rgb_escape(*base_rgb)
        if y == 0:
            seg = ['─' if x < len(edge_mask) and edge_mask[x] else ' ' for x in range(inner_w)]
            out.append('%s╭%s╮%s' % (esc, ''.join(seg), reset_color()))
        elif y == box_height + 1:
            seg = []
            for x in range(inner_w):
                idx = inner_w + (box_height - 1) + (inner_w - x)
                seg.append('─' if idx < len(edge_mask) and edge_mask[idx] else ' ')
            out.append('%s╰%s╯%s' % (esc, ''.join(seg), reset_color()))
        else:
            row = box[y - 1] if 0 <= y - 1 < len(box) else ''
            content = row[:inner_w].ljust(inner_w)
            if y - 1 == 0 or content.lstrip().startswith('▶'):
                pad_left = len(content) - len(content.lstrip(' '))
                pad_right = len(content) - len(content.rstrip(' '))
                inner = content[pad_left:len(content) - pad_right] if pad_right > 0 else content[pad_left:]
                shimmer = _shimmer_text(inner, base_rgb, shimmer_phase, spread=8)
                out.append('%s│%s%s%s%s│%s' % (esc, ' ' * pad_left, shimmer,
                                               ' ' * pad_right, '', reset_color()))
            else:
                out.append('%s│%s│%s' % (esc, content, reset_color()))
    return '\n'.join(' ' * left_margin + line if line else line for line in out)

ANSI_RE = re.compile(r'\x1b\[[0-9;]*m')

def strip_ansi(text):
    return ANSI_RE.sub('', text)

def fit_line(line, width):
    """Tronque une ligne à 'width' caractères visibles, codes ANSI préservés."""
    if width <= 0:
        return ''
    if len(strip_ansi(line)) <= width:
        return line
    out = []
    visible = 0
    i = 0
    while i < len(line):
        match = ANSI_RE.match(line, i)
        if match:
            out.append(match.group(0))
            i = match.end()
            continue
        if visible >= width:
            break
        out.append(line[i])
        visible += 1
        i += 1
    out.append('\033[0m')
    return ''.join(out)

def paint(frame, extra='', width=None):
    """Redessine l'écran sans laisser de résidus ni de retour à la ligne parasite."""
    try:
        width = width or shutil.get_terminal_size(fallback=(120, 44)).columns
        width = max(20, width - 1)
        body = frame + (('\n' + extra) if extra else '')
        lines = []
        for line in body.split('\n'):
            line = fit_line(line, width)
            pad = width - len(strip_ansi(line))
            lines.append(line + ' ' * max(0, pad))
        sys.stdout.write('\033[H' + '\n'.join(lines) + '\n\033[J')
        sys.stdout.flush()
    except Exception:
        pass

STRING_RE = re.compile(rb'[\x20-\x7e]{5,}')
HUNT_RE = re.compile(
    r'licen|licence|trial|essai|expir|serial|activat|valid|demo|limit|unlock|'
    r'regist|enregistr|hwid|machine.?id|check.?key|crack|keygen|premium|subscri',
    re.I)
HINT_RE = re.compile(
    r'licen|licence|trial|essai|activat|auth|valid|demo|premium|subscri|'
    r'check|key|expir|serial|regist', re.I)

VENDOR_ROOTS = {
    'requests', 'urllib3', 'certifi', 'charset_normalizer', 'idna',
    'setuptools', 'packaging', 'pkg_resources', '_distutils_hack', 'distutils',
    'cryptography', 'PIL', 'cffi', 'pycparser', 'mutagen', 'webview',
    'pythonnet', 'clr_loader', 'clr', 'pip', 'wheel', 'six', 'yaml', 'lxml',
    'numpy', 'pandas', 'dateutil', 'babel', 'tkinter', 'email', 'http',
    'urllib', 'xml', 'importlib', 'json', 'logging', 'unittest', 'asyncio',
}

LICENSE_RE = re.compile(
    r'licen[cs]e|trial|expir|serial|activat|regist|enregistr|hwid|machine.?id|'
    r'subscri|premium|unlock|keygen|crack|check.?key|auth|valid|demo|essai',
    re.I)

LIVE_LINES = []


def _emit(msg):
    """Ajoute une ligne au journal live (thread-safe enough sous GIL)."""
    try:
        LIVE_LINES.append(str(msg))
        if len(LIVE_LINES) > 800:
            del LIVE_LINES[:-800]
    except Exception:
        pass


class LiveLog(list):
    """Liste de rapport qui alimente aussi le panneau de logs live."""

    def append(self, item):
        list.append(self, str(item))
        _emit(item)


def _module_root(name):
    n = str(name).replace('\\', '/')
    n = n.split('/')[-1].split(':')[0]
    return n.split('.')[0].strip().lower()

PYI_MAGIC = b'MEI\x0c\x0b\x0a\x0b\x0e'
COOKIE_LEN = 88
PYC_MAGIC = importlib.util.MAGIC_NUMBER
TOC_TYPES = set('sMmzxbdZtoa')
SWAPS = [
    (b'trial', b'valid'),
    (b'expired', b'valid  '),
    (b'expire', b'valid '),
    (b'demo', b'full'),
    (b'unlicensed', b'licensed  '),
    (b'Trial', b'Valid'),
    (b'DEMO', b'FULL'),
]

PYC_MAGICS = {
    270: b'\x03\xf3\r\n',
    350: b'\x16\x0d\r\n', 360: b'\x33\x0d\r\n',
    370: b'\xf2\x0d\r\n', 371: b'\xf2\x0d\r\n', 372: b'\xf2\x0d\r\n', 373: b'\xf2\x0d\r\n',
    380: b'\x55\x0d\r\n', 390: b'\x61\x0d\r\n', 3100: b'\x6f\x0d\r\n',
    3110: b'\xa7\x0d\r\n', 3120: b'\xcb\x0d\r\n', 3130: b'\xf3\x0d\r\n',
    3140: b'\x2b\x0e\r\n',
}

def pyc_magic_for(pyver):
    if not pyver:
        return None
    key = pyver * 10 if pyver < 1000 else pyver
    return PYC_MAGICS.get(key)

def _safe_name(name):
    name = name.replace('\\', '/').lstrip('/').replace('..', '_')
    return name or 'unnamed'

class Entry(object):
    __slots__ = ('typ', 'name', 'offset', 'csize', 'usize', 'flag')

    def __init__(self, typ, name, offset, csize, usize, flag):
        self.typ = typ
        self.name = name
        self.offset = offset
        self.csize = csize
        self.usize = usize
        self.flag = flag

    def __repr__(self):
        return 'Entry(%s,%r,%d,%d,%d,%d)' % (self.typ, self.name, self.offset, self.csize, self.usize, self.flag)

def _entry_from(blob, pos, length):
    if length < 18:
        return None
    typ = chr(blob[pos + 17])
    if typ not in TOC_TYPES:
        return None
    raw = blob[pos + 18:pos + length].split(b'\0', 1)[0]
    if not raw or any(c < 32 or c > 126 for c in raw):
        return None
    return Entry(typ, raw.decode('ascii', 'replace'),
                 int.from_bytes(blob[pos + 4:pos + 8], 'big'),
                 int.from_bytes(blob[pos + 8:pos + 12], 'big'),
                 int.from_bytes(blob[pos + 12:pos + 16], 'big'),
                 blob[pos + 16])

def _entry_at(blob, pos, limit):
    if pos < 0 or pos + 18 > limit:
        return None
    length = int.from_bytes(blob[pos:pos + 4], 'big')
    if length < 18 or pos + length > limit:
        return None
    return _entry_from(blob, pos, length)

def _parse_toc(blob, pos, end):
    """Retourne (entries, position_fin_reelle)."""
    entries = []
    while pos + 18 <= end:
        length = int.from_bytes(blob[pos:pos + 4], 'big')
        if length < 18 or pos + length > end:
            break
        entry = _entry_from(blob, pos, length)
        if entry is None:
            break
        entries.append(entry)
        pos += length
    return entries, pos

def _candidate_keys(raw, limit=64):
    """Quelques clés XOR plausibles pour les archives obfusquées."""
    yield from range(1, min(256, limit))

def _pyi_cookie_at(blob, pos):
    if pos < 0 or pos + COOKIE_LEN > len(blob) or blob[pos:pos + 8] != PYI_MAGIC:
        return None
    pkg = int.from_bytes(blob[pos + 8:pos + 12], 'big')
    toff = int.from_bytes(blob[pos + 12:pos + 16], 'big')
    tlen = int.from_bytes(blob[pos + 16:pos + 20], 'big')
    pyver = int.from_bytes(blob[pos + 20:pos + 24], 'big')
    lib = blob[pos + 24:pos + COOKIE_LEN].split(b'\0', 1)[0]
    if not (COOKIE_LEN <= pkg <= len(blob)):
        return None
    if not (0 < tlen <= 256 * 1024 * 1024):
        return None
    if not (200 <= pyver <= 4000):
        return None
    return pkg, toff, tlen, pyver, lib

def _is_plain_toc(blob, pos, end, limit):
    return _parse_toc(blob, pos, end)[1] == end

def _pyi_archive(blob):
    """Localise l'archive PyInstaller. Retourne (base, entries, key, pyver, lib)."""
    if PYI_MAGIC not in blob:
        raise ValueError("aucune signature PyInstaller (MEI)")
    seen = 0
    pos = len(blob)
    while seen < 32:
        pos = blob.rfind(PYI_MAGIC, 0, pos)
        if pos < 0:
            break
        seen += 1
        cookie = _pyi_cookie_at(blob, pos)
        if cookie is None:
            continue
        pkg, toff, tlen, pyver, lib = cookie
        cookie_end = pos + COOKIE_LEN
        candidates = [
            ('pkg', cookie_end - pkg),
            ('post', pos + COOKIE_LEN),
            ('pre', pos - pkg),
        ]
        for _tag, base in candidates:
            if base < 0:
                continue
            toc = base + toff
            if toc < 0 or toc + tlen > cookie_end:
                continue
            entries, end = _parse_toc(blob, toc, toc + tlen)
            if entries and end == toc + tlen:
                return base, entries, None, pyver, lib
            raw = blob[toc:toc + tlen]
            for key in _candidate_keys(raw):
                dec = bytes(b ^ key for b in raw)
                entries, end = _parse_toc(dec, 0, len(dec))
                if entries and end == len(dec):
                    return base, entries, key, pyver, lib
        chain = _toc_before_cookie(blob, pos)
        if chain:
            base = _base_from_chain(chain)
            if base is not None:
                return base, chain[1], None, pyver, lib
    carved = _pyi_carve(blob)
    if carved:
        return carved
    raise ValueError("archive PyInstaller illisible (cookie invalide)")

def _toc_before_cookie(blob, cookie_pos):
    """Fallback : remonte la chaîne d'entrées qui se termine au cookie."""
    cur = cookie_pos
    starts = []
    for _ in range(20000):
        found = None
        window = 256
        while window <= 16384 and found is None:
            lo = max(0, cur - window)
            for p in range(cur - 18, lo - 1, -1):
                entry = _entry_at(blob, p, cur)
                if entry is None:
                    continue
                length = int.from_bytes(blob[p:p + 4], 'big')
                if p + length == cur:
                    found = p
                    break
            if found is None:
                window *= 2
        if found is None:
            break
        starts.append(found)
        cur = found
    if not starts:
        return None
    starts.reverse()
    entries, end = _parse_toc(blob, starts[0], cookie_pos)
    if entries and end == cookie_pos:
        return starts[0], entries
    return None

def _base_from_chain(chain):
    """Déduit le début des données : la TOC suit immédiatement le dernier blob."""
    toc_start, entries = chain
    spans = [e.offset + e.csize for e in entries if e.csize > 0]
    if not spans:
        return None
    base = toc_start - max(spans)
    if base < 0 or base > toc_start:
        return None
    return base

def _pyi_carve(blob):
    """Dernier recours : repère PYZ.pyz / PYZ-00.pyz et remonte la TOC."""
    for needle in (b'PYZ-00.pyz', b'PYZ.pyz'):
        idx = blob.find(needle)
        while idx >= 0:
            p = idx - 18
            entry = _entry_at(blob, p, len(blob))
            if entry and entry.name in ('PYZ-00.pyz', 'PYZ.pyz'):
                chain = _toc_before_cookie(blob, p)
                if chain:
                    base = _base_from_chain(chain)
                    if base is not None:
                        return base, chain[1], None, 313, b'python3.dll'
            idx = blob.find(needle, idx + 1)
    return None

def _detect_blob(blob, path):
    lowered = path.lower()
    if PYI_MAGIC in blob:
        try:
            _pyi_archive(blob)
            return 'pyinstaller'
        except Exception:
            pass
    if blob[:2] == b'MZ':
        return 'pe'
    if blob[:4] == b'PYZ\0':
        return 'pyz'
    if lowered.endswith('.pyc') or blob[:4] in PYC_MAGICS.values():
        return 'pyc'
    if blob[:4] == b'PK\x03\x04':
        return 'zip'
    if lowered.endswith('.py'):
        return 'py'
    return 'unknown'

_LAUNCHER_SENTINEL = "439K CRACK launcher"

_LAUNCHER_CODE = '#!/usr/bin/env python3\n# CRACKED BY @439K - 439K CRACK launcher (auto-generated)\n# Reorganise le dossier cracke puis lance l\'application.\n#   python main.py              -> reorganise + lance l\'entree detectee\n#   python main.py fichier.py   -> reorganise + lance ce fichier\nimport os\nimport sys\nimport glob\nimport runpy\nimport shutil\nimport subprocess\nimport importlib.util\nimport importlib.machinery\n\nHERE = os.path.dirname(os.path.abspath(__file__))\nNAME = os.path.basename(HERE)\nSTDLIB = set(getattr(sys, \'stdlib_module_names\', ()))\nSTDLIB_DIRS = {\'_pyrepl\', \'pydoc_data\', \'site-packages\', \'dist-packages\',\n               \'__pycache__\', \'_distutils_hack\'}\nSPECIAL = {\'_pyc\', \'_data\', \'_strings\', \'asar\', \'__pycache__\'}\nENTRY_STEMS = {\'app\', \'main\', \'__main__\', \'run\', \'start\', \'launcher\',\n               \'launch\', \'gui\', \'ui\', \'index\', \'entry\', \'_app_main\', \'app_main\'}\nMAGIC_VER = {\n    b\'\\xf2\\x0d\\x0d\\x0a\': \'3.7\',\n    b\'\\x55\\x0d\\x0d\\x0a\': \'3.8\',\n    b\'\\x61\\x0d\\x0d\\x0a\': \'3.9\',\n    b\'\\x6f\\x0d\\x0d\\x0a\': \'3.10\',\n    b\'\\xa7\\x0d\\x0d\\x0a\': \'3.11\',\n    b\'\\xcb\\x0d\\x0d\\x0a\': \'3.12\',\n    b\'\\xf3\\x0d\\x0d\\x0a\': \'3.13\',\n    b\'\\x2b\\x0e\\x0d\\x0a\': \'3.14\',\n}\n\ndef _find_python(ver):\n    try:\n        r = subprocess.run([\'py\', \'-%s\' % ver, \'-c\', \'import sys;print(sys.executable)\'],\n                           capture_output=True, text=True, timeout=10)\n        for line in (r.stdout or \'\').strip().splitlines():\n            line = line.strip()\n            if line and os.path.isfile(line):\n                return line\n    except Exception:\n        pass\n    la = os.environ.get(\'LOCALAPPDATA\', \'\')\n    cands = []\n    if la:\n        cands.append(os.path.join(la, \'Programs\', \'Python\', \'Python\' + ver.replace(\'.\', \'\'), \'python.exe\'))\n    cands.append(\'C:\\\\Python\' + ver.replace(\'.\', \'\') + \'\\\\python.exe\')\n    pf = os.environ.get(\'ProgramFiles\', \'\')\n    if pf:\n        cands.append(os.path.join(pf, \'Python\' + ver.replace(\'.\', \'\'), \'python.exe\'))\n    for c in cands:\n        if os.path.isfile(c):\n            return c\n    for name in (\'python\' + ver, \'python\' + ver.replace(\'.\', \'\')):\n        w = shutil.which(name)\n        if w:\n            return w\n    return None\n\ndef _parts(p):\n    return os.path.relpath(p, HERE).replace(\'\\\\\', \'/\').split(\'/\')\n\ndef _reorganize(root):\n    if not os.path.isdir(root):\n        return 0\n    moved = 0\n    for _ in range(3):\n        changed = 0\n        for dirpath, dirs, _files in os.walk(root):\n            for d in list(dirs):\n                if d in SPECIAL:\n                    continue\n                pkgdir = os.path.join(dirpath, d)\n                for ext in (\'.pyc\', \'.py\'):\n                    flat = os.path.join(dirpath, d + ext)\n                    init = os.path.join(pkgdir, \'__init__\' + ext)\n                    if os.path.isfile(flat):\n                        try:\n                            if not os.path.exists(init):\n                                os.replace(flat, init)\n                            else:\n                                os.remove(flat)\n                            changed += 1\n                        except Exception:\n                            pass\n                try:\n                    has_mod = any(fn.endswith((\'.py\', \'.pyc\')) for fn in os.listdir(pkgdir))\n                except Exception:\n                    has_mod = False\n                if has_mod and not any(os.path.isfile(os.path.join(pkgdir, \'__init__\' + ext))\n                                       for ext in (\'.py\', \'.pyc\')):\n                    try:\n                        open(os.path.join(pkgdir, \'__init__.py\'), \'w\').close()\n                        changed += 1\n                    except Exception:\n                        pass\n        moved += changed\n        if not changed:\n            break\n    return moved\n\ndef _merge_native():\n    """Fusionne les extensions natives de _data dans _pyc pour les packages communs."""\n    data = os.path.join(HERE, \'_data\')\n    pyc = os.path.join(HERE, \'_pyc\')\n    if not (os.path.isdir(data) and os.path.isdir(pyc)):\n        return 0\n    copied = 0\n    try:\n        tops = os.listdir(data)\n    except Exception:\n        return 0\n    for top in tops:\n        src_base = os.path.join(data, top)\n        dst_base = os.path.join(pyc, top)\n        flat = os.path.join(pyc, top + \'.pyc\')\n        if not os.path.exists(dst_base) and os.path.isdir(src_base) and os.path.isfile(flat):\n            try:\n                os.makedirs(dst_base)\n                os.replace(flat, os.path.join(dst_base, \'__init__.pyc\'))\n            except Exception:\n                pass\n        if not os.path.exists(dst_base):\n            continue\n        if os.path.isdir(src_base):\n            for dirpath, _dirs, files in os.walk(src_base):\n                rel = os.path.relpath(dirpath, data)\n                dst_dir = os.path.join(pyc, rel)\n                for f in files:\n                    sp = os.path.join(dirpath, f)\n                    dp = os.path.join(dst_dir, f)\n                    if os.path.exists(dp):\n                        continue\n                    try:\n                        if not os.path.isdir(dst_dir):\n                            os.makedirs(dst_dir)\n                        shutil.copy2(sp, dp)\n                        copied += 1\n                    except Exception:\n                        pass\n        elif os.path.isfile(src_base):\n            try:\n                if not os.path.exists(dst_base):\n                    shutil.copy2(src_base, dst_base)\n                    copied += 1\n            except Exception:\n                pass\n    return copied\n\n\n_DLL_HANDLES = []\n\n\ndef _add_dll_dirs():\n    """Ajoute _data/_pyc et chaque dossier contenant un .pyd/.dll a la recherche DLL."""\n    if os.name != \'nt\' or not hasattr(os, \'add_dll_directory\'):\n        return\n    dirs = []\n    seen = set()\n    for base in (os.path.join(HERE, \'_data\'), os.path.join(HERE, \'_pyc\'), HERE):\n        if os.path.isdir(base) and base not in seen:\n            seen.add(base)\n            dirs.append(base)\n    for base in (os.path.join(HERE, \'_pyc\'), os.path.join(HERE, \'_data\')):\n        if not os.path.isdir(base):\n            continue\n        for dirpath, _dirs, files in os.walk(base):\n            if dirpath in seen:\n                continue\n            if any(f.lower().endswith((\'.pyd\', \'.dll\')) for f in files):\n                seen.add(dirpath)\n                dirs.append(dirpath)\n    cur = os.environ.get(\'PATH\', \'\')\n    parts = cur.split(os.pathsep) if cur else []\n    missing = [d for d in dirs if d not in parts]\n    if missing:\n        new_path = os.pathsep.join(missing + parts)\n        if len(new_path) < 30000:\n            os.environ[\'PATH\'] = new_path\n    for d in dirs:\n        try:\n            _DLL_HANDLES.append(os.add_dll_directory(d))\n        except Exception:\n            pass\n\n\n\ndef _app_root():\n    try:\n        root_py = [f for f in os.listdir(HERE)\n                   if f.lower().endswith((\'.py\', \'.pyc\')) and f.lower() != \'main.py\'\n                   and os.path.isfile(os.path.join(HERE, f))]\n    except Exception:\n        root_py = []\n    if root_py:\n        return HERE\n    try:\n        subs = [d for d in os.listdir(HERE)\n                if d not in SPECIAL and os.path.isdir(os.path.join(HERE, d))]\n    except Exception:\n        subs = []\n    if len(subs) == 1:\n        return os.path.join(HERE, subs[0])\n    return HERE\n\ndef _setup():\n    root = _app_root()\n    _merge_native()\n    _reorganize(os.path.join(HERE, \'_pyc\'))\n    _reorganize(root)\n    if root != HERE:\n        _reorganize(HERE)\n    return root\n\ndef _is_junk(p):\n    if os.path.abspath(p) == os.path.abspath(__file__):\n        return True\n    parts = _parts(p)\n    stem = os.path.splitext(parts[-1])[0]\n    if stem.lower().startswith((\'pyi_\', \'pyimod\', \'pyiboot\')):\n        return True\n    idx = 1 if parts and parts[0] in (\'_pyc\', \'_data\', \'asar\') else 0\n    if idx < len(parts):\n        root = os.path.splitext(parts[idx])[0]\n        if root in STDLIB_DIRS or root in STDLIB:\n            return True\n    for d in parts[:-1]:\n        if d in STDLIB_DIRS:\n            return True\n    return False\n\ndef _marker(p):\n    try:\n        if p.lower().endswith(\'.py\'):\n            with open(p, \'r\', encoding=\'utf-8\', errors=\'ignore\') as f:\n                t = f.read()\n            return (\'__main__\' in t, \'__name__\' in t, len(t))\n        with open(p, \'rb\') as f:\n            b = f.read()\n        return (b\'__main__\' in b, b\'__name__\' in b, len(b))\n    except Exception:\n        return (False, False, 0)\n\ndef _score(p):\n    parts = _parts(p)\n    stem = os.path.splitext(parts[-1])[0]\n    has_main, has_name, size = _marker(p)\n    norm = \'\'.join(c for c in NAME.lower() if c.isalnum())\n    st = \'\'.join(c for c in stem.lower() if c.isalnum())\n    low = stem.lower()\n    s = 0.0\n    if low.startswith(\'_app_main\') or low.startswith(\'app_main\'):\n        s += 200\n    if st and norm and (st == norm or st.startswith(norm) or norm.startswith(st)):\n        s += 120\n    if low.startswith(\'patched_\'):\n        s += 70\n    if low in ENTRY_STEMS:\n        s += 60\n    if has_main and has_name:\n        s += 80\n    elif has_main:\n        s += 30\n    s -= 5 * (len(parts) - 1)\n    s += min(30.0, size / 20000.0)\n    if os.path.exists(os.path.splitext(p)[0] + \'.dis.txt\'):\n        s += 25\n    return s\n\ndef _files(root):\n    out = []\n    for base in (root, os.path.join(HERE, \'_pyc\'), HERE):\n        if os.path.isdir(base):\n            for ext in (\'.py\', \'.pyc\'):\n                out += glob.glob(os.path.join(base, \'**\', \'*\' + ext), recursive=True)\n    seen = set()\n    uniq = []\n    for p in out:\n        ap = os.path.abspath(p)\n        if ap not in seen and not _is_junk(p):\n            seen.add(ap)\n            uniq.append(p)\n    return uniq\n\ndef _pick(root):\n    for ext in (\'.py\', \'.pyc\'):\n        keep = os.path.join(root, \'_app_main\' + ext)\n        if os.path.isfile(keep):\n            if keep.lower().endswith(\'.py\'):\n                try:\n                    with open(keep, \'r\', encoding=\'utf-8\', errors=\'ignore\') as f:\n                        t = f.read(8000)\n                    if _is_launcher_text(t):\n                        continue\n                except Exception:\n                    pass\n            return keep\n    files = _files(root)\n    if not files:\n        return None\n    return max(files, key=_score)\n\nSENTINEL = \'439K CRACK launcher\'\n\n\ndef _is_launcher_text(text):\n    return (SENTINEL in text) or (\'def _setup()\' in text and \'def _pick(root)\' in text)\n\n\ndef _run(root, path):\n    try:\n        if hasattr(sys.stdout, \'reconfigure\'):\n            sys.stdout.reconfigure(encoding=\'utf-8\', errors=\'replace\')\n        if hasattr(sys.stderr, \'reconfigure\'):\n            sys.stderr.reconfigure(encoding=\'utf-8\', errors=\'replace\')\n    except Exception:\n        pass\n    if os.name == \'nt\':\n        try:\n            import ctypes\n            ctypes.windll.kernel32.SetConsoleOutputCP(65001)\n            ctypes.windll.kernel32.SetConsoleCP(65001)\n        except Exception:\n            pass\n    _add_dll_dirs()\n    folder = os.path.dirname(path)\n    for d in reversed((folder, os.path.join(HERE, \'_pyc\'), HERE, root,\n                       os.path.join(HERE, \'_data\'))):\n        if os.path.isdir(d) and d not in sys.path:\n            sys.path.insert(0, d)\n    sys.argv = [path]\n    if path.lower().endswith(\'.py\'):\n        runpy.run_path(path, run_name=\'__main__\')\n    else:\n        try:\n            with open(path, \'rb\') as f:\n                magic = f.read(4)\n        except Exception:\n            magic = importlib.util.MAGIC_NUMBER\n        if magic != importlib.util.MAGIC_NUMBER:\n            ver = MAGIC_VER.get(magic)\n            if ver:\n                if os.environ.get(\'CRACK439K_REEXEC\') != ver:\n                    interp = _find_python(ver)\n                    if interp and os.path.abspath(interp) != os.path.abspath(sys.executable):\n                        os.environ[\'CRACK439K_REEXEC\'] = ver\n                        os.environ[\'PYTHONUTF8\'] = \'1\'\n                        os.environ[\'PYTHONIOENCODING\'] = \'utf-8:replace\'\n                        os.execv(interp, [interp, os.path.abspath(__file__)] + sys.argv[1:])\n                print(\'[main.py] ce build est compile pour Python %s\' % ver)\n                print(\'[main.py] interpreteur actuel : %d.%d\' % (sys.version_info[0], sys.version_info[1]))\n                print(\'[main.py] installe Python %s ou lance : py -%s "%s"\' % (ver, ver, os.path.abspath(__file__)))\n                sys.exit(2)\n        name = \'__main__\'\n        loader = importlib.machinery.SourcelessFileLoader(name, path)\n        spec = importlib.util.spec_from_loader(name, loader)\n        mod = importlib.util.module_from_spec(spec)\n        sys.modules[name] = mod\n        loader.exec_module(mod)\n\ndef _tree():\n    for root, dirs, files in os.walk(HERE):\n        dirs[:] = [d for d in dirs if not d.startswith(\'__\')]\n        for f in sorted(files):\n            print(\'  \' + os.path.relpath(os.path.join(root, f), HERE))\n\nif __name__ == \'__main__\':\n    print(\'[main.py] CRACKED BY @439K\')\n    root = _setup()\n    if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):\n        target = sys.argv[1]\n    else:\n        target = _pick(root)\n    if not target:\n        print(\'[main.py] aucun point d entree dans\', HERE)\n        print(\'fichiers recuperes :\')\n        _tree()\n        sys.exit(1)\n    print(\'[main.py] entree detectee :\', os.path.relpath(target, HERE))\n    _run(root, target)\n'


_LAUNCHER_PATCH = r'''
def _score(p):
    parts = _parts(p)
    stem = os.path.splitext(parts[-1])[0]
    has_main, has_name, size = _marker(p)
    parent = os.path.basename(os.path.dirname(HERE))

    def _norm(x):
        return ''.join(c for c in str(x).lower() if c.isalnum())

    norm = _norm(NAME)
    pnorm = _norm(parent)
    st = _norm(stem)
    low = stem.lower()
    s = 0.0
    if low.startswith('_app_main') or low.startswith('app_main'):
        s += 500
    if st and ((pnorm and (st == pnorm or pnorm.startswith(st) or st.startswith(pnorm)))
               or (norm and (st == norm or norm.startswith(st) or st.startswith(norm)))):
        s += 300
    if low.startswith('patched_'):
        s += 80
    if low in ENTRY_STEMS:
        s += 70
    if has_main and has_name:
        s += 80
    elif has_main:
        s += 30
    if stem.lower() in VENDOR_STEMS:
        s -= 400
    s -= 5 * (len(parts) - 1)
    s += min(30.0, size / 20000.0)
    return s


def _pick(root):
    for ext in ('.py', '.pyc'):
        keep = os.path.join(root, '_app_main' + ext)
        if os.path.isfile(keep):
            try:
                with open(keep, 'r', encoding='utf-8', errors='ignore') as f:
                    t = f.read(8000)
                if _is_launcher_text(t):
                    continue
            except Exception:
                pass
            return keep
    files = [p for p in _files(root)
             if os.path.splitext(os.path.basename(p))[0].lower() not in VENDOR_STEMS]
    if not files:
        files = _files(root)
    if not files:
        return None
    return max(files, key=_score)


VENDOR_STEMS = {'typing_extensions', 'socks', 'bcrypt', 'certifi',
                'charset_normalizer', 'requests', 'urllib3', 'cryptography',
                'setuptools', 'packaging', 'idna', 'pip', 'wheel', 'six',
                'yaml', 'lxml', 'numpy', 'pandas', 'dateutil', 'babel',
                'pkg_resources', 'distutils', '_distutils_hack', 'clr_loader',
                'clr', 'webview', 'pil'}
'''

_LAUNCHER_CODE = _LAUNCHER_CODE.replace(
    "if __name__ == '__main__':",
    _LAUNCHER_PATCH + "\nif __name__ == '__main__':",
)


def _is_launcher_text(text):
    return (_LAUNCHER_SENTINEL in text) or ('def _setup()' in text and 'def _pick(root)' in text)


def write_launcher(dest):
    """Ecrit un main.py reorganisateur + lanceur. Preserve un vrai main.py en _app_main.py."""
    main_path = os.path.join(dest, 'main.py')
    keep = os.path.join(dest, '_app_main.py')
    try:
        if os.path.isfile(main_path):
            head = ''
            try:
                with open(main_path, 'r', encoding='utf-8', errors='ignore') as f:
                    head = f.read(8000)
            except Exception:
                head = ''
            if not _is_launcher_text(head) and not os.path.exists(keep):
                try:
                    os.replace(main_path, keep)
                except Exception:
                    pass
        if os.path.isfile(keep):
            try:
                with open(keep, 'r', encoding='utf-8', errors='ignore') as f:
                    body = f.read(8000)
                if _is_launcher_text(body):
                    os.remove(keep)
            except Exception:
                pass
        with open(main_path, 'w', encoding='utf-8') as f:
            f.write(_LAUNCHER_CODE)
    except Exception:
        pass
    return main_path


_ORG_GENERATED = {'main.py', 'source.py', 'rapport.txt', 'CRACKED_BY_439K.txt',
                  'dossiers.txt', 'analyse.txt', 'strings.txt'}


def _link_file(src, dst):
    """Hardlink si possible, sinon copie. Retourne True si cree."""
    try:
        if os.path.exists(dst):
            return False
        parent = os.path.dirname(dst)
        if parent:
            os.makedirs(parent, exist_ok=True)
        try:
            os.link(src, dst)
        except Exception:
            shutil.copy2(src, dst)
        return True
    except Exception:
        return False


def _mirror_tree(src, dst):
    count = 0
    if not os.path.isdir(src):
        return 0
    for dirpath, _dirs, files in os.walk(src):
        rel = os.path.relpath(dirpath, src)
        target = dst if rel == '.' else os.path.join(dst, rel)
        try:
            os.makedirs(target, exist_ok=True)
        except Exception:
            continue
        for name in files:
            if _link_file(os.path.join(dirpath, name), os.path.join(target, name)):
                count += 1
    return count


def _collect_sources(dest, skip_dirs):
    found = []
    for dirpath, dirs, files in os.walk(dest):
        dirs[:] = [d for d in dirs if d not in skip_dirs
                   and d not in ('_data', '_build', '__pycache__')]
        for name in files:
            if not name.lower().endswith('.py'):
                continue
            if name in _ORG_GENERATED:
                continue
            full = os.path.join(dirpath, name)
            try:
                if os.path.getsize(full) == 0:
                    continue
            except OSError:
                continue
            found.append(full)
    return found


def _collect_disasm(dest):
    found = []
    root = os.path.join(dest, '_disasm')
    for dirpath, _dirs, files in os.walk(root):
        for name in files:
            if name.lower().endswith('.dis.txt'):
                found.append(os.path.join(dirpath, name))
    return found


def organize_output(dest, stem, kind=None):
    """Cree crack_<stem>/ (main.py) et source_<stem>/ + source.py."""
    stem = stem or 'crack'
    crack_dir = os.path.join(dest, 'crack_' + stem)
    source_dir = os.path.join(dest, 'source_' + stem)
    os.makedirs(crack_dir, exist_ok=True)
    for sub in ('_pyc', '_data'):
        _mirror_tree(os.path.join(dest, sub), os.path.join(crack_dir, sub))
    for name in os.listdir(dest):
        full = os.path.join(dest, name)
        if not os.path.isfile(full):
            continue
        if name in _ORG_GENERATED or name.lower().endswith('.txt'):
            continue
        _link_file(full, os.path.join(crack_dir, name))
    write_launcher(crack_dir)
    if os.path.isdir(source_dir):
        shutil.rmtree(source_dir, ignore_errors=True)
    os.makedirs(source_dir, exist_ok=True)
    skip = {os.path.basename(crack_dir), os.path.basename(source_dir)}
    entries = []
    for full in _collect_sources(dest, skip):
        rel = os.path.relpath(full, dest)
        try:
            with open(full, 'r', encoding='utf-8', errors='replace') as fh:
                text = fh.read()
        except Exception:
            continue
        if not text.strip():
            continue
        clean_rel = rel
        if clean_rel.startswith('_pyc' + os.sep):
            clean_rel = clean_rel[len('_pyc' + os.sep):]
        dst = os.path.join(source_dir, clean_rel)
        try:
            parent = os.path.dirname(dst)
            if parent:
                os.makedirs(parent, exist_ok=True)
            shutil.copy2(full, dst)
        except Exception:
            pass
        entries.append((rel, text, 'source'))
    source_stems = set(os.path.splitext(os.path.basename(rel))[0].lower()
                       for rel, _text, _tag in entries)
    for full in _collect_disasm(dest):
        rel = os.path.relpath(full, dest)
        dis_stem = os.path.basename(rel).replace('.dis.txt', '').lower()
        if dis_stem in source_stems:
            continue
        try:
            with open(full, 'r', encoding='utf-8', errors='replace') as fh:
                text = fh.read()
        except Exception:
            continue
        commented = '\n'.join((line if line.startswith('#') else '# ' + line)
                              for line in text.splitlines())
        try:
            _write_text(os.path.join(source_dir,
                                     os.path.basename(rel).replace('.dis.txt', '.dis.py')),
                        commented)
        except Exception:
            pass
        entries.append((rel, commented, 'disasm'))
    lines = ['"""', 'CRACK MAGIC - source reconstruite', 'cible : %s' % stem,
             'fichiers : %d' % len(entries), '"""', '']
    for rel, text, _tag in sorted(entries, key=lambda item: item[0]):
        lines.append('# ' + '=' * 72)
        lines.append('# FILE: ' + rel.replace('\\', '/'))
        lines.append('# ' + '=' * 72)
        lines.append(text)
        if not text.endswith('\n'):
            lines.append('')
        lines.append('')
    source_py = os.path.join(dest, 'source.py')
    _write_text(source_py, '\n'.join(lines))
    _link_file(source_py, os.path.join(source_dir, 'source.py'))
    readme = [
        'CRACK MAGIC - resultat',
        '=' * 24, '',
        "Dossier crack (lance l'app) :",
        '  %s' % crack_dir,
        '  -> python main.py', '',
        'Dossier source (modules .py) :',
        '  %s' % source_dir, '',
        'Source complete (un seul fichier) :',
        '  %s' % source_py, '',
        'Extraction brute : _pyc / _data / _disasm / _strings',
        'Rapport : rapport.txt', '',
        'Fichiers source recuperes : %d' % len(entries),
    ]
    _write_text(os.path.join(dest, 'dossiers.txt'), '\n'.join(readme))
    _emit('  dossier crack : %s' % crack_dir)
    _emit('  dossier source : %s' % source_dir)
    return {'crack': crack_dir, 'source': source_dir, 'source_py': source_py,
            'files': len(entries)}


def prune_stdlib(pyc_dir, report=None):
    """Supprime les modules stdlib/techniques extraits pour alleger le dossier."""
    std = set(getattr(sys, 'stdlib_module_names', ()))
    removed = 0
    if not os.path.isdir(pyc_dir):
        return 0
    for name in list(os.listdir(pyc_dir)):
        full = os.path.join(pyc_dir, name)
        stem = name[:-4] if name.lower().endswith('.pyc') else os.path.splitext(name)[0]
        try:
            if os.path.isdir(full):
                if name in std or name in ('_pyrepl', 'site-packages', 'dist-packages'):
                    shutil.rmtree(full, ignore_errors=True)
                    removed += 1
            elif name.lower().endswith(('.pyc', '.py')):
                if stem in std or stem.startswith(('pyi_', 'pyimod', 'pyiboot')):
                    os.remove(full)
                    removed += 1
        except Exception:
            pass
    if report is not None and removed:
        report.append("  nettoyage : %d entrees stdlib/techniques supprimees" % removed)
    return removed


def fix_packages(pyc_dir, report=None):
    """Reorganise : <pkg>.pyc -> <pkg>/__init__.pyc et cree les __init__ manquants."""
    moved = 0
    if not os.path.isdir(pyc_dir):
        return 0
    SPECIAL = {'_pyc', '_data', '_strings', 'asar', '__pycache__'}
    for _ in range(3):
        changed = 0
        for dirpath, dirs, _files in os.walk(pyc_dir):
            for d in list(dirs):
                if d in SPECIAL:
                    continue
                pkgdir = os.path.join(dirpath, d)
                for ext in ('.pyc', '.py'):
                    flat = os.path.join(dirpath, d + ext)
                    init = os.path.join(pkgdir, '__init__' + ext)
                    if os.path.isfile(flat):
                        try:
                            if not os.path.exists(init):
                                os.replace(flat, init)
                            else:
                                os.remove(flat)
                            changed += 1
                        except Exception:
                            pass
                try:
                    has_mod = any(fn.endswith(('.py', '.pyc')) for fn in os.listdir(pkgdir))
                except Exception:
                    has_mod = False
                if has_mod and not any(os.path.isfile(os.path.join(pkgdir, '__init__' + ext))
                                       for ext in ('.py', '.pyc')):
                    try:
                        open(os.path.join(pkgdir, '__init__.py'), 'w').close()
                        changed += 1
                    except Exception:
                        pass
        moved += changed
        if not changed:
            break
    if report is not None and moved:
        report.append("  reorganisation : %d deplacements/init corriges" % moved)
    return moved


def merge_native(folder, report=None):
    """Copie les extensions natives (.pyd/.dll/data) de _data dans _pyc
    pour chaque package qui existe des deux cotes (cryptography, PIL, webview...)."""
    data = os.path.join(folder, '_data')
    pyc = os.path.join(folder, '_pyc')
    if not (os.path.isdir(data) and os.path.isdir(pyc)):
        return 0
    copied = 0
    try:
        tops = os.listdir(data)
    except Exception:
        return 0
    for top in tops:
        src_base = os.path.join(data, top)
        dst_base = os.path.join(pyc, top)
        flat = os.path.join(pyc, top + '.pyc')
        if not os.path.exists(dst_base) and os.path.isdir(src_base) and os.path.isfile(flat):
            try:
                os.makedirs(dst_base)
                os.replace(flat, os.path.join(dst_base, '__init__.pyc'))
            except Exception:
                pass
        if not os.path.exists(dst_base):
            continue
        if os.path.isdir(src_base):
            for dirpath, _dirs, files in os.walk(src_base):
                rel = os.path.relpath(dirpath, data)
                dst_dir = os.path.join(pyc, rel)
                for f in files:
                    sp = os.path.join(dirpath, f)
                    dp = os.path.join(dst_dir, f)
                    if os.path.exists(dp):
                        continue
                    try:
                        if not os.path.isdir(dst_dir):
                            os.makedirs(dst_dir)
                        shutil.copy2(sp, dp)
                        copied += 1
                    except Exception:
                        pass
        elif os.path.isfile(src_base):
            try:
                if not os.path.exists(dst_base):
                    shutil.copy2(src_base, dst_base)
                    copied += 1
            except Exception:
                pass
    if copied:
        _emit("  natifs fusionnes : %d fichiers" % copied)
        if report is not None:
            report.append("  natifs fusionnes : %d fichiers" % copied)
    return copied



def verify_dossier(dest, report=None):
    """Detecte les .pyc malformes (mauvais magic / vides) et les met en quarantaine."""
    pyc = os.path.join(dest, '_pyc')
    if not os.path.isdir(pyc):
        return 0
    magics = set(PYC_MAGICS.values())
    magics.add(PYC_MAGIC)
    bad = []
    for dirpath, _dirs, files in os.walk(pyc):
        for f in files:
            if not f.lower().endswith('.pyc'):
                continue
            fp = os.path.join(dirpath, f)
            try:
                if os.path.getsize(fp) < 17:
                    bad.append(fp)
                    continue
                with open(fp, 'rb') as fh:
                    if fh.read(4) not in magics:
                        bad.append(fp)
            except Exception:
                bad.append(fp)
    if not bad:
        _emit("  verification : dossier propre (0 fichier malforme)")
        if report is not None:
            report.append("  verification : dossier propre (0 fichier malforme)")
        return 0
    q = os.path.join(dest, '_quarantine')
    moved = 0
    for fp in bad:
        try:
            rel = os.path.relpath(fp, pyc)
            dst = os.path.join(q, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            os.replace(fp, dst)
            moved += 1
        except Exception:
            pass
    if report is not None:
        report.append("  verification : %d .pyc malforme(s) -> _quarantine" % moved)
    _emit("  verification : %d .pyc malforme(s) -> _quarantine" % moved)
    return moved


def clean_junk(dest):
    """Range les vieux .dis.txt hors de _pyc (dossier _disasm)."""
    pyc = os.path.join(dest, '_pyc')
    dis_dir = os.path.join(dest, '_disasm')
    moved = 0
    if not os.path.isdir(pyc):
        return 0
    for dirpath, _dirs, files in os.walk(pyc):
        for f in files:
            if not f.lower().endswith('.dis.txt'):
                continue
            src = os.path.join(dirpath, f)
            rel = os.path.relpath(src, pyc)
            dst = os.path.join(dis_dir, rel)
            try:
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                os.replace(src, dst)
                moved += 1
            except Exception:
                pass
    if moved:
        _emit("  rangement : %d .dis.txt -> _disasm" % moved)
    return moved


def finalize(dest, path, kind, report=None):
    """Assure un fichier lancable + main.py + dossiers crack/source."""
    try:
        if kind == 'py':
            base = os.path.basename(path)
            patched = os.path.join(dest, 'patched_' + base)
            data = _read(patched) if os.path.isfile(patched) else _read(path)
            _write(os.path.join(dest, base), data)
        elif kind == 'pyc':
            base = os.path.basename(path)
            stem = os.path.splitext(base)[0]
            if not os.path.isfile(os.path.join(dest, stem + '.py')):
                dst = os.path.join(dest, base)
                if not os.path.exists(dst):
                    _write(dst, _read(path))
    except Exception:
        pass
    try:
        fix_packages(os.path.join(dest, '_pyc'))
    except Exception:
        pass
    try:
        merge_native(dest)
    except Exception:
        pass
    try:
        clean_junk(dest)
    except Exception:
        pass
    try:
        verify_dossier(dest)
    except Exception:
        pass
    _emit("  generation du main.py ...")
    main_path = write_launcher(dest)
    try:
        org = organize_output(dest, os.path.splitext(os.path.basename(path))[0], kind)
        if report is not None and org:
            report.append("  dossier crack : %s" % org['crack'])
            report.append("  dossier source : %s" % org['source'])
            report.append("  source complete : %s" % org['source_py'])
    except Exception as exc:
        _emit("  organisation : %s" % exc)
    return main_path


def _prepare(path, out_dir):
    if not os.path.exists(path):
        raise FileNotFoundError("introuvable : %s" % path)
    target = os.path.join(out_dir, os.path.splitext(os.path.basename(path))[0])
    os.makedirs(target, exist_ok=True)
    return target

def _read(path):
    with open(path, 'rb') as f:
        return f.read()

def _write(path, data):
    os.makedirs(os.path.dirname(os.path.abspath(path)) or '.', exist_ok=True)
    with open(path, 'wb') as f:
        f.write(data)
    return path

def _pyz_items(toc):
    items = []
    if isinstance(toc, dict):
        for name, entry in toc.items():
            items.append((str(name), entry))
    elif isinstance(toc, (list, tuple)):
        for item in toc:
            if isinstance(item, (list, tuple)) and len(item) == 2:
                name, entry = item
                if isinstance(entry, (list, tuple)) and len(entry) >= 3:
                    items.append((str(name), entry))
    return items

def _extract_pyz(data, pyc_dir, pyver=None, report=None):
    if data[:4] != b'PYZ\0':
        return 0
    try:
        toc_off = int.from_bytes(data[8:12], 'big')
        toc = marshal.loads(data[toc_off:])
    except Exception:
        return 0
    magic = pyc_magic_for(pyver) or PYC_MAGIC
    count = 0
    for name, entry in _pyz_items(toc):
        typ, offset, length = entry[0], entry[1], entry[2]
        try:
            code = zlib.decompress(data[offset:offset + length])
        except Exception:
            continue
        dst = os.path.join(pyc_dir, name.replace('.', '/') + '.pyc')
        try:
            _write(dst, magic + b'\0' * 12 + code)
            count += 1
        except Exception:
            continue
    return count

def extract_pyinstaller(path, out_dir, blob, report=None):
    base, entries, key, pyver, lib = _pyi_archive(blob)
    dest = _prepare(path, out_dir)
    pyc_dir = os.path.join(dest, '_pyc')
    data_dir = os.path.join(dest, '_data')
    os.makedirs(pyc_dir, exist_ok=True)
    written = 0
    pyz_count = 0
    data_count = 0
    for entry in entries:
        if entry.typ in ('t', 'o'):
            continue
        start = base + entry.offset
        data = blob[start:start + entry.csize]
        if key is not None:
            data = bytes(b ^ key for b in data)
        if entry.flag & 1:
            try:
                data = zlib.decompress(data)
            except Exception:
                continue
        if entry.typ == 'z':
            pyz_count += _extract_pyz(data, pyc_dir, pyver, report)
        elif entry.typ in ('s', 'm', 'M'):
            stem = entry.name[:-4] if entry.name.lower().endswith('.pyc') else entry.name
            dst = os.path.join(pyc_dir, _safe_name(stem) + '.pyc')
            _write(dst, (pyc_magic_for(pyver) or PYC_MAGIC) + b'\0' * 12 + data)
            written += 1
        elif entry.typ in ('b', 'x', 'd', 'Z', 'a'):
            dst = os.path.join(data_dir, _safe_name(entry.name))
            _write(dst, data)
            data_count += 1
    if report is not None:
        report.append("  archive : base=%d  entrées=%d  pyver=%d  lib=%s" %
                      (base, len(entries), pyver, lib.decode('ascii', 'replace') or '?'))
        if key is not None:
            report.append("  TOC obfusquée : clé XOR 0x%02x" % key)
    _emit("  extraction : %d modules, %d PYZ, %d data" % (written, pyz_count, data_count))
    return {'written': written, 'pyz': pyz_count, 'data': data_count,
            'base': base, 'entries': entries, 'key': key, 'pyver': pyver, 'lib': lib}

def _patch_pyz(data, swaps=None, deep=False):
    """Patch les modules *à l'intérieur* d'une archive PYZ. Retourne (data, touched)."""
    touched = []
    if data[:4] != b'PYZ\0':
        return data, touched
    try:
        toc_off = int.from_bytes(data[8:12], 'big')
        toc = marshal.loads(data[toc_off:])
    except Exception:
        return data, touched
    items = _pyz_items(toc)
    if not items:
        return data, touched
    offsets = [e[1] for _, e in items if e[1] > 0]
    body_start = min(offsets) if offsets else 12
    body_start = max(12, body_start)
    prefix = data[:body_start]
    body = bytearray()
    rebuilt = []
    for name, entry in items:
        typ, offset, length = entry[0], entry[1], entry[2]
        raw = data[offset:offset + length]
        if _module_root(name) not in VENDOR_ROOTS and (deep or HINT_RE.search(name)):
            try:
                code = zlib.decompress(raw)
            except Exception:
                code = None
            if code is not None:
                patched, changes = _patch_payload(code, name, swaps, deep)
                if changes:
                    raw = zlib.compress(patched)
                    touched.append((name, changes))
        rebuilt.append((name, (typ, len(prefix) + len(body), len(raw))))
        body += raw
    if not touched:
        return data, touched
    if isinstance(toc, dict):
        toc_obj = dict(rebuilt)
    else:
        toc_obj = [(name, entry) for name, entry in rebuilt]
    toc_bytes = marshal.dumps(toc_obj)
    out = bytearray(prefix) + bytes(body) + toc_bytes
    out[8:12] = struct.pack('!i', len(prefix) + len(body))
    return bytes(out), touched

def _flip_consts(code, names_re=None):
    consts = list(code.co_consts)
    flipped = 0
    target = names_re is None or names_re.search(code.co_name)
    for i, const in enumerate(consts):
        if const is False and target:
            consts[i] = True
            flipped += 1
        elif isinstance(const, types.CodeType):
            sub, n = _flip_consts(const, names_re)
            if n:
                consts[i] = sub
                flipped += n
    if flipped:
        try:
            return code.replace(co_consts=tuple(consts)), flipped
        except Exception:
            return code, 0
    return code, 0

def _text_swap_table(swaps=None, include_default=True):
    table = []
    if include_default:
        table.extend(SWAPS)
    table.extend(swaps or [])
    out = []
    for old, new in table:
        if not old or not new or len(old) != len(new):
            continue
        out.append((old, new))
    return out


def _swap_text(value, table):
    out = value
    for old, new in table:
        o = old.decode('latin-1', 'ignore')
        n = new.decode('latin-1', 'ignore')
        if o and o in out:
            out = out.replace(o, n)
    return out


def _code_is_license(code):
    if LICENSE_RE.search(code.co_name):
        return True
    if code.co_name == '<module>':
        return any(LICENSE_RE.search(n) for n in code.co_names)
    return False


def _patch_code_object(code, table, flip_bools=True):
    """Patch recursif sur : chaines de licence + drapeaux False->True."""
    changes = []
    new_consts = []
    flip_here = flip_bools and _code_is_license(code)
    for const in code.co_consts:
        if isinstance(const, types.CodeType):
            sub, sub_changes = _patch_code_object(const, table, flip_bools)
            new_consts.append(sub)
            changes.extend(sub_changes)
        elif isinstance(const, str):
            new = _swap_text(const, table)
            if new != const:
                new_consts.append(new)
                changes.append("'%s' -> '%s'" % (const[:24], new[:24]))
            else:
                new_consts.append(const)
        elif const is False and flip_here:
            new_consts.append(True)
            changes.append('%s: False -> True' % code.co_name)
        else:
            new_consts.append(const)
    if changes:
        try:
            return code.replace(co_consts=tuple(new_consts)), changes
        except Exception:
            return code, []
    return code, []


def _patch_payload(raw, name, swaps=None, deep=False):
    changes = []
    data = raw
    if _module_root(name) in VENDOR_ROOTS:
        return data, changes
    suspicious = deep or bool(HINT_RE.search(name))
    table = _text_swap_table(swaps, include_default=suspicious)
    if not table:
        return data, changes
    try:
        code = marshal.loads(data)
        if isinstance(code, types.CodeType):
            new_code, obj_changes = _patch_code_object(code, table, flip_bools=suspicious)
            if obj_changes:
                return marshal.dumps(new_code), obj_changes
    except Exception:
        pass
    for old, new in table:
        if old in data:
            count = data.count(old)
            data = data.replace(old, new)
            changes.append("%s -> %s (x%d)" % (old.decode('latin-1'), new.decode('latin-1'), count))
    return data, changes


def _rebuild(prefix, items, pyver, pylibname, key):
    """items = [(typ, name, data, usize, flag)]"""
    pylibname = pylibname or b'python3.dll'
    body = bytearray()
    toc = bytearray()
    for typ, name, data, usize, flag in items:
        pos = len(body)
        body += data
        nb = name.encode('ascii', 'replace') + b'\0'
        toc += struct.pack('!iiii', 18 + len(nb), pos, len(data), usize)
        toc += bytes([flag & 0xFF, ord(typ)]) + nb
    stored_body = bytes(body)
    stored_toc = bytes(toc)
    if key is not None:
        stored_body = bytes(b ^ key for b in stored_body)
        stored_toc = bytes(b ^ key for b in stored_toc)
    pkg = COOKIE_LEN + len(stored_body) + len(stored_toc)
    out = bytearray(prefix)
    out += stored_body
    out += stored_toc
    out += PYI_MAGIC
    out += struct.pack('!iiii', pkg, len(stored_body), len(stored_toc), pyver)
    out += pylibname.ljust(64, b'\0')[:64]
    return bytes(out)

def patch_pyinstaller(path, blob, swaps=None, deep=False):
    base, entries, key, pyver, lib = _pyi_archive(blob)
    items, touched = [], []
    for entry in entries:
        start = base + entry.offset
        data = blob[start:start + entry.csize]
        if key is not None:
            data = bytes(b ^ key for b in data)
        compressed = bool(entry.flag & 1)
        raw = data
        if compressed:
            try:
                raw = zlib.decompress(data)
            except Exception:
                raw = None
        if raw is not None and entry.typ in ('s', 'm', 'M'):
            patched, changes = _patch_payload(raw, entry.name, swaps, deep)
            if changes:
                touched.append((entry.name, changes))
            raw = patched
            if compressed:
                data = zlib.compress(raw)
            else:
                data = raw
        elif raw is not None and entry.typ == 'z':
            patched, changes = _patch_pyz(raw, swaps, deep)
            if changes:
                touched.extend(changes)
                data = zlib.compress(patched) if compressed else patched
                raw = patched
        items.append((entry.typ, entry.name, data,
                      len(raw) if raw is not None else entry.usize, entry.flag))
    if not touched:
        return None, []
    patched_blob = _rebuild(blob[:base], items, pyver, lib, key)
    root, ext = os.path.splitext(path)
    out_path = "%s_patched%s" % (root, ext or '.bin')
    _write(out_path, patched_blob)
    return out_path, touched

def _dis_dump(pyc_path, dst):
    try:
        data = _read(pyc_path)
        code = marshal.loads(data[16:])
    except Exception:
        return False
    lines = []

    def walk(co, depth=0):
        pad = '  ' * depth
        lines.append("%s# code %s  argcount=%d  varnames=%s" %
                     (pad, co.co_name, co.co_argcount, co.co_varnames[:co.co_argcount]))
        consts = []
        for const in co.co_consts:
            if isinstance(const, types.CodeType):
                continue
            consts.append(repr(const)[:120])
        if consts:
            lines.append("%s# consts: %s" % (pad, ', '.join(consts)))
        try:
            for ins in dis.get_instructions(co):
                lines.append("%s%6d  %-30s %s" % (pad, ins.offset, ins.opname, ins.argrepr))
        except Exception:
            pass
        for const in co.co_consts:
            if isinstance(const, types.CodeType):
                walk(const, depth + 1)

    walk(code)
    _write_text(dst, '\n'.join(lines))
    return True

def _write_text(path, text):
    os.makedirs(os.path.dirname(os.path.abspath(path)) or '.', exist_ok=True)
    # newline='' : preserve le texte tel quel (evite le doublement des CRLF sous Windows)
    with open(path, 'w', encoding='utf-8', errors='replace', newline='') as f:
        f.write(text)

_TOOL_CACHE = {}

def _pycdc_ok():
    if 'pycdc' not in _TOOL_CACHE:
        ok = False
        try:
            out = subprocess.run(['pycdc', '--help'], capture_output=True, timeout=10)
            blob = (out.stdout + out.stderr).decode('utf-8', 'replace').lower()
            ok = 'decompile' in blob and 'usage: pycdc' in blob
        except Exception:
            ok = False
        _TOOL_CACHE['pycdc'] = ok
    return _TOOL_CACHE['pycdc']

def _decompiler_modules():
    if 'mods' not in _TOOL_CACHE:
        _TOOL_CACHE['mods'] = [m for m in ('decompyle3', 'uncompyle6')
                               if importlib.util.find_spec(m) is not None]
    return _TOOL_CACHE['mods']

def decompile(pyc_path, dst=None):
    """Essaie pycdc, puis decompyle3/uncompyle6. Retourne le chemin ou None."""
    dst = dst or (pyc_path[:-4] if pyc_path.lower().endswith('.pyc') else pyc_path) + '.py'
    if _pycdc_ok():
        try:
            out = subprocess.run(['pycdc', pyc_path], capture_output=True, timeout=90)
            text = out.stdout.decode('utf-8', 'replace').strip()
            if text:
                _write_text(dst, text)
                return dst
        except Exception:
            pass
    for mod_name in _decompiler_modules():
        try:
            mod = importlib.import_module(mod_name)
            mod.decompile_file(pyc_path, dst)
            if os.path.exists(dst) and os.path.getsize(dst) > 0:
                return dst
        except Exception:
            continue
    return None

def _dump_strings(pyc_path, pyc_dir, out_root):
    rel = os.path.relpath(pyc_path, pyc_dir)
    dst = os.path.join(out_root, os.path.splitext(rel)[0] + '.txt')
    data = _read(pyc_path)
    _write_text(dst, '\n'.join(s.decode('latin-1') for s in STRING_RE.findall(data)))
    return dst

def interesting_pycs(paths, deep=False, limit=60):
    """Garde les modules qui sentent la licence (nom ou constantes)."""
    stdlib = getattr(sys, 'stdlib_module_names', set())
    out = []
    for path in paths:
        if len(out) >= limit:
            break
        stem = os.path.basename(path).split('.')[0]
        if not deep and stem in stdlib:
            continue
        if HINT_RE.search(stem):
            out.append(path)
            continue
        try:
            data = _read(path)
        except Exception:
            continue
        if any(HINT_RE.search(chunk.decode('latin-1')) for chunk in STRING_RE.findall(data)):
            out.append(path)
    return out

def _patch_pyc_file(pyc_path, swaps=None):
    data = _read(pyc_path)
    header, body = data[:16], data[16:]
    patched, changes = _patch_payload(body, os.path.basename(pyc_path), swaps, deep=True)
    if not changes:
        return None, []
    out = pyc_path[:-4] + '_patched.pyc' if pyc_path.lower().endswith('.pyc') else pyc_path + '_patched'
    _write(out, header + patched)
    return out, changes

def analyze_py(path, dest, patch=True, swaps=None, report=None):
    try:
        src = open(path, 'r', encoding='utf-8', errors='replace').read()
    except Exception as exc:
        return ["  [!] lecture impossible : %s" % exc]
    lines = []
    try:
        tree = ast.parse(src)
    except SyntaxError as exc:
        return ["  [!] syntaxe invalide : ligne %s : %s" % (exc.lineno, exc.msg)]
    imports = sorted({n.names[0].name.split('.')[0] for n in ast.walk(tree)
                      if isinstance(n, ast.Import)} |
                     {n.module.split('.')[0] for n in ast.walk(tree)
                      if isinstance(n, ast.ImportFrom) and n.module})
    functions = [n.name for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    classes = [n.name for n in ast.walk(tree) if isinstance(n, ast.ClassDef)]
    strings = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if 3 <= len(node.value) <= 200:
                strings.append(node.value)
    hints = [s for s in strings if HINT_RE.search(s)]
    flagged = [n.name for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
               and HINT_RE.search(n.name)]
    bools = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant):
            for target in node.targets:
                if isinstance(target, ast.Name) and isinstance(node.value.value, bool):
                    if HINT_RE.search(target.id):
                        bools.append((target.id, node.value.value))
    lines.append("  imports : %s" % (', '.join(imports[:20]) or '-'))
    lines.append("  classes : %s" % (', '.join(classes[:20]) or '-'))
    lines.append("  fonctions : %d  (%s)" % (len(functions), ', '.join(functions[:12]) or '-'))
    if flagged:
        lines.append("  fonctions sensibles : %s" % ', '.join(sorted(set(flagged))[:15]))
    if hints:
        lines.append("  chaînes suspectes :")
        for s in sorted(set(hints))[:12]:
            lines.append("    %r" % s[:100])
    if bools:
        lines.append("  drapeaux :")
        for name, value in bools[:12]:
            lines.append("    %s = %s" % (name, value))
    analysis = os.path.join(dest, 'analyse.txt')
    _write_text(analysis, '\n'.join(lines))
    lines.append("  analyse -> %s" % analysis)
    if patch:
        patched_src, changes = _patch_python_source(src)
        if changes:
            out = os.path.join(dest, 'patched_' + os.path.basename(path))
            _write_text(out, patched_src)
            lines.append("  PATCH : %s" % ', '.join(changes))
            lines.append("  source patchée -> %s" % out)
        else:
            lines.append("  PATCH : aucun motif.")
    return lines

def _patch_python_source(src):
    changes = []
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return src, changes

    def repl(text):
        out = text
        for old, new in SWAPS:
            o, n = old.decode('latin-1'), new.decode('latin-1')
            if o in out:
                out = out.replace(o, n)
        return out

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            new = repl(node.value)
            if new != node.value:
                node.value = new
                changes.append("chaine licence : %s" % new[:36])
        elif isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant) \
                and node.value.value is False:
            for target in node.targets:
                if isinstance(target, ast.Name) and LICENSE_RE.search(target.id):
                    node.value.value = True
                    changes.append("%s = False -> True" % target.id)
    if changes:
        try:
            src = ast.unparse(tree)
        except Exception:
            pass
    return src, changes


def _asar_walk(node, path, blob, base, dest, counter):
    for name, meta in node.get('files', {}).items():
        if not isinstance(meta, dict):
            continue
        if 'files' in meta:
            _asar_walk(meta, path + [name], blob, base, dest, counter)
        elif 'offset' in meta:
            try:
                off = int(meta['offset'])
                size = int(meta.get('size', 0))
            except Exception:
                continue
            target = os.path.join(dest, *(path + [name]))
            _write(target, blob[base + off:base + off + size])
            counter[0] += 1

def extract_asar(blob, dest):
    for match in re.finditer(rb'\x04\x00\x00\x00', blob):
        p = match.start()
        try:
            jlen = int.from_bytes(blob[p + 4:p + 8], 'little')
            if not (10 < jlen < 50_000_000) or p + 8 + jlen > len(blob):
                continue
            header = json.loads(blob[p + 8:p + 8 + jlen])
        except Exception:
            continue
        if not isinstance(header, dict) or 'files' not in header:
            continue
        counter = [0]
        _asar_walk(header, [], blob, p + 8 + jlen, dest, counter)
        if counter[0]:
            return counter[0], p
    return 0, -1

def repack_asar(src, out_path):
    tree = {}
    blobs = []
    off = 0
    for dirpath, _, names in os.walk(src):
        for name in names:
            full = os.path.join(dirpath, name)
            parts = os.path.relpath(full, src).replace('\\', '/').split('/')
            node = tree
            for part in parts[:-1]:
                node = node.setdefault(part, {'files': {}})['files']
            data = _read(full)
            node[parts[-1]] = {'size': len(data), 'offset': str(off)}
            blobs.append(data)
            off += len(data)
    header = json.dumps({'files': tree}, separators=(',', ':')).encode('utf-8')
    with open(out_path, 'wb') as f:
        f.write(struct.pack('<III', 4, len(header), len(header)))
        f.write(header)
        for chunk in blobs:
            f.write(chunk)
    return off

def patch_asar_files(root, swaps=None):
    touched = 0
    for dirpath, _, files in os.walk(root):
        for fn in files:
            if not fn.lower().endswith(('.js', '.json', '.html')):
                continue
            fp = os.path.join(dirpath, fn)
            data = _read(fp)
            new = data
            for old, new_s in list(SWAPS) + list(swaps or []):
                if len(old) == len(new_s):
                    new = new.replace(old, new_s)
            if new != data:
                _write(fp, new)
                touched += 1
    return touched

def carve_pe(blob, dest, report=None):
    zips = 0
    for match in re.finditer(rb'PK\x03\x04', blob):
        p = match.start()
        eocd = blob.find(b'PK\x05\x06', p)
        if eocd < 0:
            continue
        end = eocd + 22 + int.from_bytes(blob[eocd + 20:eocd + 22], 'little')
        if end > len(blob):
            continue
        zpath = os.path.join(dest, 'archive_%x.zip' % p)
        _write(zpath, blob[p:end])
        try:
            with zipfile.ZipFile(zpath) as z:
                z.extractall(os.path.join(dest, 'zip_%x' % p))
            zips += 1
        except Exception:
            try:
                os.remove(zpath)
            except OSError:
                pass
    asar, asar_pos = extract_asar(blob, os.path.join(dest, 'asar'))
    return zips, asar, asar_pos

def _pe_diag(blob):
    out = ['', '  Analyse du binaire :']
    marks = [
        (b'app.asar', 'app.asar (Electron)'),
        (b'PYZ-00.pyz', 'PYZ PyInstaller (ancien)'),
        (b'PYZ.pyz', 'PYZ PyInstaller (>= 6)'),
        (b'mscoree.dll', '.NET'),
        (b'Nuitka', 'Nuitka'),
        (b'py2exe', 'py2exe'),
        (b'MEIPASS', 'bootloader PyInstaller'),
        (b'PK\x03\x04', 'archives ZIP'),
    ]
    for needle, label in marks:
        n = blob.count(needle)
        if n:
            out.append("    %s : %d" % (label, n))
    return out

HUNT_SKIP_DIRS = {'__pycache__', '.git', 'node_modules', '_strings', '_disasm',
                  'sboms', 'dist-info', 'site-packages'}


def _hunt_skip(rel):
    low = rel.replace('\\', '/').lower()
    parts = low.split('/')
    if any(p in HUNT_SKIP_DIRS for p in parts):
        return True
    if '.dist-info' in low or 'sbom' in low or 'cyclonedx' in low:
        return True
    base = parts[-1]
    if base in ('rapport.txt', 'cracked_by_439k.txt', 'main.py', 'analyse.txt',
                'strings.txt'):
        return True
    if parts and parts[0] in VENDOR_ROOTS:
        return True
    if parts and parts[0] == '_data' and len(parts) > 1:
        root = parts[1].split('-')[0].split('.')[0]
        if root in VENDOR_ROOTS:
            return True
    if parts and parts[0] == '_pyc' and len(parts) > 1:
        root = parts[1].split('.')[0]
        if root in VENDOR_ROOTS:
            return True
    return False


def hunt(root, max_hits=25, report=None):
    hits = []
    exts = ('.py', '.pyc', '.txt', '.js', '.json', '.ts', '.html')
    for dirpath, _, files in os.walk(root):
        for fn in files:
            if not fn.lower().endswith(exts):
                continue
            fp = os.path.join(dirpath, fn)
            rel = os.path.relpath(fp, root)
            if _hunt_skip(rel):
                continue
            try:
                if os.path.getsize(fp) > 4_000_000:
                    continue
            except OSError:
                continue
            if fn.lower().endswith('.pyc'):
                top = fn.split('.')[0]
                if top in getattr(sys, 'stdlib_module_names', ()):
                    continue
                try:
                    data = _read(fp)
                except Exception:
                    continue
                for chunk in STRING_RE.findall(data):
                    text = chunk.decode('latin-1')
                    if HUNT_RE.search(text):
                        hits.append((os.path.relpath(fp, root), 0, text[:110]))
                        if len(hits) >= max_hits:
                            return hits
                continue
            try:
                with open(fp, 'r', encoding='utf-8', errors='ignore') as f:
                    for i, line in enumerate(f, 1):
                        line = line.strip()
                        if line and HUNT_RE.search(line):
                            hits.append((os.path.relpath(fp, root), i, line[:110]))
                            if len(hits) >= max_hits:
                                return hits
            except Exception:
                continue
    return hits

def scan_dir(root, max_hits=200, report=None):
    lines = []
    hits = hunt(root, max_hits)
    if not hits:
        return ["  Aucune piste trouvée dans %s" % root]
    lines.append("  %d piste(s) dans %s" % (len(hits), root))
    for rel, ln, txt in hits:
        lines.append("    %s:%d  %s" % (rel, ln, txt))
    return lines

def write_marker(dest):
    txt = ("CRACKED BY @439K\n"
           + "=" * 24 + "\n\n"
           + "CRACK MAGIC V.%s\n" % VERSION
           + time.strftime('%Y-%m-%d %H:%M:%S') + "\n")
    _write_text(os.path.join(dest, 'CRACKED_BY_439K.txt'), txt)
    _emit("  marqueur : CRACKED BY @439K")

def write_report(dest, lines):
    try:
        _write_text(os.path.join(dest, 'rapport.txt'), '\n'.join(lines))
    except Exception:
        pass

def _has_signature(blob):
    """True/False si un binaire PE a un certificat Authenticode, None sinon."""
    try:
        if blob[:2] != b'MZ':
            return None
        e = int.from_bytes(blob[0x3c:0x40], 'little')
        if blob[e:e + 4] != b'PE\0\0':
            return None
        opt = e + 24
        magic = int.from_bytes(blob[opt:opt + 2], 'little')
        dd = opt + (96 if magic == 0x10b else 112)
        size = int.from_bytes(blob[dd + 4 * 8 + 4:dd + 4 * 8 + 8], 'little')
        return size > 0
    except Exception:
        return None


def _why_crackable(path, blob, kind):
    """Explique pourquoi la cible est crackable (protections, exposition)."""
    out = ['', "  == POURQUOI C'EST CRACKABLE =="]
    add = out.append
    if kind == 'pyinstaller':
        add("  . Archive PyInstaller non chiffree : PYZ + .pyc recuperables sans cle.")
        add("  . Bytecode Python en clair : desassemblable, souvent decompilable.")
    elif kind == 'pyc':
        add("  . .pyc direct : en-tete + bytecode lisibles.")
    elif kind == 'py':
        add("  . Source Python livre tel quel : tout est lisible.")
    elif kind == 'zip':
        add("  . ZIP non chiffre : contenu extrait sans mot de passe.")
    else:
        add("  . Binaire non protege : chaines et ressources lisibles.")
    low = blob.lower()
    prot = []
    for mark, label in ((b'pyarmor', 'PyArmor'), (b'nuitka', 'Nuitka'),
                        (b'py2exe', 'py2exe'), (b'themida', 'Themida'),
                        (b'vmprotect', 'VMProtect'), (b'enigma', 'Enigma'),
                        (b'upx!', 'UPX'), (b'obfuscat', 'obfuscation')):
        if mark in low:
            prot.append(label)
    if prot:
        add("  . Protections reperees : %s (contournables, voir pistes)."
            % ', '.join(sorted(set(prot))))
    else:
        add("  . Aucune protection lourde (pas de PyArmor/Nuitka/Themida/VMProtect).")
    sig = _has_signature(blob)
    if sig is False:
        add("  . Pas de signature Authenticode : binaire modifiable et redistribuable.")
    elif sig is True:
        add("  . Signature Authenticode presente (a verifier apres patch).")
    try:
        strs = [x.decode('latin-1') for x in STRING_RE.findall(blob[:20_000_000])]
    except Exception:
        strs = []
    urls = {x for x in strs if re.match(r'(?i)^https?://', x)}
    secl = {x for x in strs
            if re.search(r'(?i)(pass(word|wd)?|api[_-]?key|secret|token|bearer)', x)}
    if urls:
        add("  . %d URL/endpoints en clair." % len(urls))
    if secl:
        add("  . %d chaine(s) sensible(s) en clair (mot de passe / cle / token)." % len(secl))
    return out


def _why_crackable_detail(pycs, pyc_dir=None):
    out = []
    if not pycs:
        return out
    out.append("  . %d modules .pyc recuperes : desassemblage complet, decompilation selon version."
               % len(pycs))
    lic = set()
    for x in pycs:
        if pyc_dir:
            try:
                rel = os.path.relpath(x, pyc_dir)
            except Exception:
                rel = os.path.basename(x)
        else:
            rel = os.path.basename(x)
        root = rel.replace('\\', '/').split('/')[0].split('.')[0].lower()
        if root in VENDOR_ROOTS:
            continue
        name = os.path.splitext(os.path.basename(x))[0]
        if LICENSE_RE.search(name):
            lic.add(name)
    if lic:
        out.append("  . Verifications de licence/activation cote client : %s"
                   % ', '.join(sorted(lic)[:8]))
    return out


def _crack_impl(path, out_dir=None, patch=True, decompile_mods=True, strings=True,
          deep=False, max_hits=25, swaps=None, report=None, build=False,
          onefile=True, windowed=False, build_args=None):
    out_dir = out_dir or OUT_DIR
    os.makedirs(out_dir, exist_ok=True)
    path = normalize_path(path)
    rep = report if report is not None else []
    rep.append("  CRACKED BY @439K")
    _emit("  analyse : %s" % os.path.basename(str(path)))
    if build:
        entry = find_entry(path)
        if entry is None:
            rep.append("  [!] aucun point d'entrée exploitable dans : %s" % path)
            rep.append("      (attendu : main.py / app.py / un seul .py)")
            return '\n'.join(rep)
        rep.append("  Projet : %s" % entry)
        exe = build_from_python(entry, out_dir, onefile, windowed, build_args, rep)
        if not exe:
            return '\n'.join(rep)
        path = exe
        rep.append("")
    try:
        blob = _read(path)
    except Exception as exc:
        rep.append("  [!] lecture impossible : %s" % exc)
        return '\n'.join(rep)

    kind = _detect_blob(blob, path)
    rep.append("  Type : %s" % kind)
    rep.extend(_why_crackable(path, blob, kind))
    swaps = swaps or []

    if kind == 'pyinstaller':
        dest = _prepare(path, out_dir)
        rep.append("  Extraction de l'archive ...")
        info = extract_pyinstaller(path, out_dir, blob, rep)
        rep.append("  %d modules + %d fichiers PYZ + %d data -> %s" %
                   (info['written'], info['pyz'], info['data'], dest))
        write_marker(dest)

        pyc_dir = os.path.join(dest, '_pyc')
        prune_stdlib(pyc_dir, rep)
        fix_packages(pyc_dir, rep)
        pycs = [os.path.join(d, f) for d, _, fs in os.walk(pyc_dir) for f in fs if f.endswith('.pyc')]
        rep.extend(_why_crackable_detail(pycs, pyc_dir))
        _emit("  modules .pyc : %d" % len(pycs))
        if decompile_mods:
            done, failed = 0, []
            for idx, pyc in enumerate(pycs, 1):
                if decompile(pyc):
                    done += 1
                else:
                    failed.append(pyc)
                if idx % 25 == 0:
                    _emit("  decompilation %d/%d" % (idx, len(pycs)))
            rep.append("  %d/%d modules décompilés" % (done, len(pycs)))
            if failed:
                interesting = interesting_pycs(failed, deep)
                rep.append("  %d modules ciblés (sur %d non décompilés) : disasm + chaînes" %
                           (len(interesting), len(failed)))
                for pyc in interesting:
                    try:
                        rel = os.path.relpath(pyc, pyc_dir)
                    except Exception:
                        rel = os.path.basename(pyc)
                    dst = os.path.join(dest, '_disasm', os.path.splitext(rel)[0] + '.dis.txt')
                    os.makedirs(os.path.dirname(dst), exist_ok=True)
                    _dis_dump(pyc, dst)
                    _dump_strings(pyc, pyc_dir, os.path.join(dest, '_strings'))
        if patch:
            _emit("  patch des modules applicatifs ...")
            try:
                out_path, touched = patch_pyinstaller(path, blob, swaps, deep)
            except Exception as exc:
                out_path, touched = None, []
                rep.append("  [!] patch : %s" % exc)
            if touched:
                rep.append("  PATCH sur %d module(s) :" % len(touched))
                for name, changes in touched[:10]:
                    rep.append("    %s -> %s" % (name, ', '.join(changes)))
                rep.append("  Exe patché : %s" % out_path)
            else:
                rep.append("  PATCH : aucun motif, rien modifié.")
        hits = hunt(dest, max_hits)
        if hits:
            rep.append("")
            rep.append("  Pistes :")
            for rel, ln, txt in hits[:10]:
                rep.append("    %s:%d  %s" % (rel, ln, txt))
        finalize(dest, path, kind, rep)
        write_report(dest, rep)
        return '\n'.join(rep)

    if kind == 'pyz':
        dest = _prepare(path, out_dir)
        pyc_dir = os.path.join(dest, '_pyc')
        os.makedirs(pyc_dir, exist_ok=True)
        count = _extract_pyz(blob, pyc_dir, None, rep)
        prune_stdlib(pyc_dir, rep)
        fix_packages(pyc_dir, rep)
        rep.append("  %d modules extraits -> %s" % (count, pyc_dir))
        finalize(dest, path, kind, rep)
        return '\n'.join(rep)

    if kind == 'pyc':
        dest = _prepare(path, out_dir)
        if decompile_mods:
            dst = decompile(path, os.path.join(dest, os.path.splitext(os.path.basename(path))[0] + '.py'))
            if dst:
                rep.append("  Décompilé : %s" % dst)
            else:
                dis_path = os.path.join(dest, 'disasm.txt')
                if _dis_dump(path, dis_path):
                    rep.append("  Décompilation impossible (bytecode récent) -> %s" % dis_path)
                else:
                    rep.append("  [!] bytecode illisible")
        if strings:
            data = _read(path)
            dump = os.path.join(dest, 'strings.txt')
            _write_text(dump, '\n'.join(s.decode('latin-1') for s in STRING_RE.findall(data)))
            rep.append("  chaînes -> %s" % dump)
        if patch:
            out, changes = _patch_pyc_file(path, swaps)
            if changes:
                rep.append("  PATCH : %s" % ', '.join(changes))
                rep.append("  .pyc patché : %s" % out)
            else:
                rep.append("  PATCH : aucun motif.")
        finalize(dest, path, kind, rep)
        return '\n'.join(rep)

    if kind == 'py':
        dest = _prepare(path, out_dir)
        rep.extend(analyze_py(path, dest, patch, swaps, rep))
        try:
            with open(path, 'r', encoding='utf-8', errors='replace') as _fh:
                _src = _fh.read(200000)
        except Exception:
            _src = ''
        if _deobf_looks_loader(_src):
            rep.append("  source obfusquee detectee -> deobfuscation automatique ...")
            rep.append(deobfuscate_file(path, dest))
            cand = os.path.join(dest, os.path.splitext(os.path.basename(path))[0] + '_deobf.py')
            if os.path.isfile(cand):
                rep.append("  analyse de la source deobfusquee :")
                rep.extend(analyze_py(cand, dest, patch, swaps, rep))
        if strings:
            data = _read(path)
            dump = os.path.join(dest, 'strings.txt')
            _write_text(dump, '\n'.join(s.decode('latin-1') for s in STRING_RE.findall(data)))
            rep.append("  chaînes -> %s" % dump)
        finalize(dest, path, kind, rep)
        return '\n'.join(rep)

    if kind == 'zip':
        dest = _prepare(path, out_dir)
        with zipfile.ZipFile(path) as z:
            z.extractall(dest)
            rep.append("  %d entrées extraites -> %s" % (len(z.namelist()), dest))
        write_marker(dest)
        if patch:
            touched = 0
            for dirpath, _, files in os.walk(dest):
                for fn in files:
                    if fn.lower().endswith(('.py', '.js', '.json')):
                        fp = os.path.join(dirpath, fn)
                        data = _read(fp)
                        new = data
                        for old, new_s in list(SWAPS) + swaps:
                            if len(old) == len(new_s):
                                new = new.replace(old, new_s)
                        if new != data:
                            _write(fp, new)
                            touched += 1
            if touched:
                rep.append("  PATCH : %d fichier(s)." % touched)
        hits = hunt(dest, max_hits)
        if hits:
            rep.append("")
            rep.append("  Pistes :")
            for rel, ln, txt in hits[:10]:
                rep.append("    %s:%d  %s" % (rel, ln, txt))
        finalize(dest, path, kind, rep)
        return '\n'.join(rep)

    dest = _prepare(path, out_dir)
    rep.extend(_pe_diag(blob))
    rep.append("")
    zips, asar, asar_pos = carve_pe(blob, dest)
    if zips:
        rep.append("  %d ZIP extraite(s) -> zip_*/" % zips)
    if asar:
        rep.append("  %d fichiers Electron -> asar/" % asar)
        write_marker(dest)
        if patch:
            touched = patch_asar_files(os.path.join(dest, 'asar'), swaps)
            if touched:
                tmp = os.path.join(dest, '_app.asar')
                repack_asar(os.path.join(dest, 'asar'), tmp)
                root, ext = os.path.splitext(path)
                out_path = "%s_patched%s" % (root, ext)
                patched = blob[:asar_pos] + _read(tmp)
                _write(out_path, patched)
                rep.append("  PATCH JS sur %d fichier(s)" % touched)
                rep.append("  Exe patché : %s" % out_path)
    if strings:
        data = blob
        dump = os.path.join(dest, 'strings.txt')
        _write_text(dump, '\n'.join(s.decode('latin-1') for s in STRING_RE.findall(data)))
        rep.append("  chaînes -> %s" % dump)
    hits = hunt(dest, max_hits)
    if hits:
        rep.append("")
        rep.append("  Pistes :")
        for rel, ln, txt in hits[:10]:
            rep.append("    %s:%d  %s" % (rel, ln, txt))
    finalize(dest, path, kind, rep)
    write_report(dest, rep)
    return '\n'.join(rep)

def crack(path, out_dir=None, patch=True, decompile_mods=True, strings=True,
          deep=False, max_hits=25, swaps=None, report=None, build=False,
          onefile=True, windowed=False, build_args=None):
    """Wrapper : garantit un dossier reorganise + un main.py, meme si le crack plante."""
    out_dir = out_dir or OUT_DIR
    if not build:
        try:
            norm0 = normalize_path(path)
            stem0 = os.path.splitext(os.path.basename(norm0))[0]
            dest0 = os.path.join(out_dir, stem0)
            os.makedirs(dest0, exist_ok=True)
            write_launcher(dest0)
            organize_output(dest0, stem0)
        except Exception:
            pass
    try:
        return _crack_impl(path, out_dir=out_dir, patch=patch, decompile_mods=decompile_mods,
                           strings=strings, deep=deep, max_hits=max_hits, swaps=swaps,
                           report=report, build=build, onefile=onefile, windowed=windowed,
                           build_args=build_args)
    finally:
        try:
            norm = normalize_path(path)
            dest = os.path.join(out_dir, os.path.splitext(os.path.basename(norm))[0])
            if not os.path.isdir(dest) and os.path.isdir(out_dir):
                cands = [os.path.join(out_dir, d) for d in os.listdir(out_dir)
                         if os.path.isdir(os.path.join(out_dir, d)) and d != '_build']
                if cands:
                    dest = max(cands, key=os.path.getmtime)
            if os.path.isdir(dest):
                try:
                    fix_packages(os.path.join(dest, '_pyc'))
                except Exception:
                    pass
                try:
                    merge_native(dest)
                except Exception:
                    pass
                try:
                    clean_junk(dest)
                    verify_dossier(dest)
                except Exception:
                    pass
                try:
                    write_launcher(dest)
                except Exception:
                    pass
                try:
                    organize_output(dest, os.path.basename(dest))
                except Exception:
                    pass
        except Exception:
            pass


ENTRY_NAMES = ('main.py', 'app.py', '__main__.py', 'run.py', 'start.py')

def find_entry(path):
    """Retourne le script d'entrée d'un projet (dossier) ou le .py donné."""
    path = normalize_path(path)
    if os.path.isfile(path):
        return path if path.lower().endswith('.py') else None
    if not os.path.isdir(path):
        return None
    for name in ENTRY_NAMES:
        cand = os.path.join(path, name)
        if os.path.isfile(cand):
            return cand
    py = sorted(f for f in os.listdir(path)
                if f.lower().endswith('.py') and not f.startswith('_'))
    if len(py) == 1:
        return os.path.join(path, py[0])
    return None

def build_from_python(entry, out_dir, onefile=True, windowed=False, extra=None, report=None):
    """Compile un .py en binaire avec PyInstaller. Retourne le chemin de l'exe."""
    if importlib.util.find_spec('PyInstaller') is None:
        if report is not None:
            report.append("  [!] PyInstaller absent : python -m pip install pyinstaller")
        return None
    work = os.path.join(out_dir, '_build')
    os.makedirs(work, exist_ok=True)
    dist = os.path.join(work, 'dist')
    cmd = [PY, '-m', 'PyInstaller', '--noconfirm', '--clean', '--log-level', 'WARN',
           '--distpath', dist,
           '--workpath', os.path.join(work, 'build'),
           '--specpath', work,
           '--onefile' if onefile else '--onedir',
           '--console' if not windowed else '--windowed']
    cmd += list(extra or [])
    cmd.append(os.path.abspath(entry))
    if report is not None:
        report.append("  build : %s" % ' '.join(cmd[:1] + ['-m', 'PyInstaller', entry]))
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, errors='replace',
                              cwd=os.path.dirname(os.path.abspath(entry)) or '.', timeout=1800)
    except Exception as exc:
        if report is not None:
            report.append("  [!] build interrompu : %s" % exc)
        return None
    stem = os.path.splitext(os.path.basename(entry))[0]
    exe = os.path.join(dist, stem + ('.exe' if os.name == 'nt' else ''))
    if not os.path.exists(exe):
        if report is not None:
            tail = (proc.stderr or proc.stdout or '').strip().splitlines()[-6:]
            report.append("  [!] build échoué (code %s)" % proc.returncode)
            for line in tail:
                report.append("    %s" % line[:160])
        return None
    if report is not None:
        report.append("  build ok -> %s" % exe)
    return exe

def normalize_path(path):
    path = os.path.expandvars(os.path.expanduser(path.strip().strip('"').strip("'")))
    if not os.path.isabs(path) and not os.path.exists(path):
        alt = os.path.join(BASE_DIR, path)
        if os.path.exists(alt):
            return alt
    return path

DEFAULT_CONFIG = {
    'patch': True,
    'decompile': True,
    'strings': True,
    'deep': False,
    'build': False,
    'max_hits': 25,
    'last_target': '',
    'history': [],
    'theme': DEFAULT_THEME,
}

def load_config():
    cfg = dict(DEFAULT_CONFIG)
    try:
        with open(CONFIG_FILE, encoding='utf-8') as f:
            cfg.update(json.load(f))
    except Exception:
        pass
    return cfg

def save_config(cfg):
    try:
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(cfg, f, indent=2, ensure_ascii=False)
    except Exception:
        pass

def load_tools():
    if not os.path.exists(TOOLS_FILE):
        return []
    try:
        with open(TOOLS_FILE, encoding='utf-8') as f:
            return [(str(n), str(p)) for n, p in json.load(f)]
    except Exception:
        return []

def save_tools(tools):
    try:
        with open(TOOLS_FILE, 'w', encoding='utf-8') as f:
            json.dump([list(t) for t in tools], f, indent=2, ensure_ascii=False)
    except Exception:
        pass

def launch(path):
    exe = path if os.path.isabs(path) else os.path.join(BASE_DIR, path)
    if not os.path.exists(exe):
        return "  [!] Introuvable : %s" % path
    try:
        if exe.lower().endswith('.py'):
            subprocess.run([PY, '-u', exe], cwd=os.path.dirname(exe) or BASE_DIR)
        else:
            subprocess.run([exe], cwd=os.path.dirname(exe) or BASE_DIR)
        return None
    except Exception as exc:
        return "  [!] %s" % exc

def _try_unwrap_all(data):
    out = []
    s = data.strip()
    for dec in (lambda x: base64.b64decode(x, validate=False),
                lambda x: base64.urlsafe_b64decode(x),
                lambda x: base64.b32decode(x),
                lambda x: base64.b16decode(x)):
        try:
            d = dec(s)
            if d and d != data:
                out.append(d)
        except Exception:
            pass
    for cutoff in (15, -15, 31):
        try:
            out.append(zlib.decompress(data, cutoff))
        except Exception:
            pass
    if data[:3] == b'BZh':
        try:
            out.append(bz2.decompress(data))
        except Exception:
            pass
    try:
        out.append(lzma.decompress(data))
    except Exception:
        pass
    try:
        if re.fullmatch(rb'(?:[0-9a-fA-F]{2}){8,}', s):
            out.append(binascii.unhexlify(s))
    except Exception:
        pass
    return out


def obfuscate_file(path, out_dir=None, layers=2):
    path = normalize_path(path)
    if not os.path.isfile(path):
        return "  [!] fichier introuvable : %s" % path
    data = _read(path)
    try:
        layers = max(1, min(6, int(layers or 2)))
    except Exception:
        layers = 2
    for i in range(layers):
        comp = zlib.compress(data, 9)
        xored = bytes(b ^ 0x5A for b in comp)
        b64 = base64.b64encode(xored)
        loader = ("import zlib as _z, base64 as _b\n"
                  "_p = _b.b64decode(%r)\n"
                  "_p = bytes(_c ^ 0x5A for _c in _p)\n"
                  "exec(compile(_z.decompress(_p), '<obf>', 'exec'))\n") % (b64,)
        data = loader.encode('utf-8')
        _emit("  obfuscation : couche %d/%d" % (i + 1, layers))
    out_dir = out_dir or OUT_DIR
    os.makedirs(out_dir, exist_ok=True)
    stem = os.path.splitext(os.path.basename(path))[0]
    out = os.path.join(out_dir, stem + '_obf.py')
    _write(out, data)
    return "  OBFUSCATION (%d couches)\n  source : %s\n  sortie : %s" % (layers, path, out)


def _deobf_b64_variants(s):
    out = []
    if isinstance(s, str):
        raw = s.encode('latin-1', 'ignore')
    elif isinstance(s, (bytes, bytearray)):
        raw = bytes(s)
    else:
        return out
    if not raw or len(raw) > 4_000_000:
        return out
    compact = b''.join(raw.split())
    if len(compact) < 8 or not re.fullmatch(rb'[A-Za-z0-9+/=_-]+', compact):
        return out
    pad = b'=' * ((4 - len(compact) % 4) % 4)
    for fn in (base64.b64decode, base64.urlsafe_b64decode):
        try:
            d = fn(compact + pad)
            if d:
                out.append(d)
        except Exception:
            pass
    for fn in (base64.b32decode, base64.b16decode, base64.b85decode, base64.a85decode):
        try:
            d = fn(compact)
            if d:
                out.append(d)
        except Exception:
            pass
    return out


def _deobf_bytes_variants(blob):
    out = []
    if not isinstance(blob, (bytes, bytearray)) or not blob:
        return out
    blob = bytes(blob)
    for wbits in (15, -15, 31, 47):
        try:
            out.append(zlib.decompress(blob, wbits))
        except Exception:
            pass
    if blob[:3] == b'BZh':
        try:
            out.append(bz2.decompress(blob))
        except Exception:
            pass
    try:
        out.append(lzma.decompress(blob))
    except Exception:
        pass
    return out


def _deobf_is_source(blob):
    if isinstance(blob, str):
        text = blob
    else:
        try:
            text = bytes(blob).decode('utf-8')
        except Exception:
            return None
    if not text or '\x00' in text[:4000]:
        return None
    try:
        compile(text, '<deobf>', 'exec')
    except Exception:
        return None
    return text


def _deobf_looks_loader(text):
    low = text.lower()
    if 'exec' not in low and 'eval' not in low:
        return False
    keys = ('b64decode', 'b32decode', 'b16decode', 'b85decode', 'a85decode',
            'fromhex', 'unhexlify', 'a2b_hex', 'decompress', 'codecs.decode',
            'marshal.loads', 'rot13', 'rot_13')
    return any(k in low for k in keys)


def _deobf_is_zlib(head):
    return len(head) >= 2 and (head[0] & 0x0f) == 8 and ((head[0] << 8 | head[1]) % 31) == 0


def _deobf_xor_variants(blob):
    out = []
    if not isinstance(blob, (bytes, bytearray)) or not blob:
        return out
    blob = bytes(blob)
    if len(blob) > 3000000:
        return out
    probe = blob[:4096]
    for key in range(1, 256):
        x = bytes(c ^ key for c in probe)
        head = x[:8]
        looks = (_deobf_is_zlib(head) or head[:2] == b'\x1f\x8b'
                 or head[:3] == b'BZh' or head[:6] == b'\xfd7zXZ\x00'
                 or head[:4] == b'PK\x03\x04'
                 or b'import ' in x[:512] or b'exec(' in x[:512]
                 or b'def ' in x[:512] or b'from ' in x[:512])
        if looks:
            out.append(bytes(c ^ key for c in blob))
            if len(out) >= 8:
                break
    return out


def _deobf_pyc_variants(blob):
    out = []
    if not isinstance(blob, (bytes, bytearray)) or len(blob) < 17:
        return out
    blob = bytes(blob)
    magics = set(PYC_MAGICS.values())
    magics.add(PYC_MAGIC)
    if blob[:4] not in magics:
        return out
    try:
        code = marshal.loads(blob[16:])
    except Exception:
        return out
    try:
        buf = io.StringIO()
        dis.dis(code, file=buf)
        out.append(buf.getvalue())
    except Exception:
        pass
    return out


class _DeobfEval(object):
    """Evaluateur statique : suit les chaines b64/zlib/xor des loaders."""

    MAX_ITEMS = 4000000

    def __init__(self, env=None):
        self.env = env if env is not None else {}
        self.aliases = {}

    def bind_imports(self, tree):
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.asname:
                        self.aliases[alias.asname] = alias.name
                    else:
                        root = alias.name.split('.')[0]
                        self.aliases[root] = root
            elif isinstance(node, ast.ImportFrom) and node.module:
                for alias in node.names:
                    if alias.name == '*':
                        continue
                    self.aliases[alias.asname or alias.name] = node.module + '.' + alias.name

    def ev(self, node):
        try:
            return self._ev(node, 0)
        except Exception:
            return None

    def _ev(self, node, depth):
        if depth > 60 or node is None:
            return None
        if isinstance(node, ast.Constant):
            value = node.value
            return value if isinstance(value, (str, bytes, int, bool)) else None
        if isinstance(node, ast.Name):
            return self.env.get(node.id)
        if isinstance(node, ast.BinOp):
            left = self._ev(node.left, depth + 1)
            right = self._ev(node.right, depth + 1)
            if isinstance(node.op, ast.Add):
                if isinstance(left, (bytes, bytearray)) and isinstance(right, (bytes, bytearray)):
                    return bytes(left) + bytes(right)
                if isinstance(left, str) and isinstance(right, str):
                    return left + right
            elif isinstance(node.op, ast.BitXor):
                if isinstance(left, int) and isinstance(right, int):
                    return left ^ right
            elif isinstance(node.op, ast.BitAnd):
                if isinstance(left, int) and isinstance(right, int):
                    return left & right
            elif isinstance(node.op, ast.BitOr):
                if isinstance(left, int) and isinstance(right, int):
                    return left | right
            elif isinstance(node.op, ast.Mod):
                if isinstance(left, bytes) and isinstance(right, (bytes, tuple)):
                    try:
                        return left % right
                    except Exception:
                        return None
            elif isinstance(node.op, ast.Mult):
                if isinstance(left, (str, bytes)) and isinstance(right, int) and 0 <= right <= 100000:
                    return left * right
                if isinstance(right, (str, bytes)) and isinstance(left, int) and 0 <= left <= 100000:
                    return right * left
            return None
        if isinstance(node, (ast.List, ast.Tuple)):
            return [self._ev(item, depth + 1) for item in node.elts]
        if isinstance(node, ast.JoinedStr):
            parts = []
            for value in node.values:
                if isinstance(value, ast.Constant):
                    parts.append(str(value.value))
                else:
                    return None
            return ''.join(parts)
        if isinstance(node, (ast.GeneratorExp, ast.ListComp, ast.SetComp)):
            return self._comprehension(node, depth)
        if isinstance(node, ast.Subscript):
            base = self._ev(node.value, depth + 1)
            if not isinstance(base, (str, bytes, bytearray, list, tuple)):
                return None
            index = node.slice
            if isinstance(index, ast.Slice):
                lo = self._ev(index.lower, depth + 1) if index.lower is not None else None
                hi = self._ev(index.upper, depth + 1) if index.upper is not None else None
                try:
                    return base[lo:hi]
                except Exception:
                    return None
            pos = self._ev(index, depth + 1)
            if isinstance(pos, int):
                try:
                    return base[pos]
                except Exception:
                    return None
            return None
        if isinstance(node, ast.IfExp):
            cond = self._ev(node.test, depth + 1)
            if cond is None:
                return None
            return self._ev(node.body if cond else node.orelse, depth + 1)
        if isinstance(node, ast.UnaryOp):
            value = self._ev(node.operand, depth + 1)
            if isinstance(value, int):
                if isinstance(node.op, ast.USub):
                    return -value
                if isinstance(node.op, ast.Invert):
                    return ~value
            return None
        if isinstance(node, ast.Call):
            return self._call(node, depth)
        return None

    def _comprehension(self, node, depth):
        if len(node.generators) != 1:
            return None
        gen = node.generators[0]
        seq = self._ev(gen.iter, depth + 1)
        if not isinstance(seq, (str, bytes, bytearray, list, tuple)):
            return None
        seq = list(seq)
        if len(seq) > self.MAX_ITEMS:
            return None
        target = gen.target
        name = target.id if isinstance(target, ast.Name) else None
        had = name in self.env if name else False
        saved = self.env.get(name) if name else None
        out = []
        try:
            for item in seq:
                if name:
                    self.env[name] = item
                if all(self._ev(cond, depth + 1) for cond in gen.ifs):
                    out.append(self._ev(node.elt, depth + 1))
                    if len(out) > self.MAX_ITEMS:
                        break
        finally:
            if name:
                if had:
                    self.env[name] = saved
                else:
                    self.env.pop(name, None)
        return out

    def _module_of(self, node, depth):
        if isinstance(node, ast.Name):
            return self.aliases.get(node.id, node.id)
        if isinstance(node, ast.Attribute):
            base = self._module_of(node.value, depth)
            return (base + '.' + node.attr) if base else node.attr
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                and node.func.id == '__import__' and node.args):
            value = self._ev(node.args[0], depth + 1)
            if isinstance(value, str):
                return value
        return None

    def _call(self, node, depth):
        fn = node.func
        name = None
        mod = None
        if isinstance(fn, ast.Name):
            name = fn.id
        elif isinstance(fn, ast.Attribute):
            name = fn.attr
            mod = self._module_of(fn.value, depth)
        args = [self._ev(arg, depth + 1) for arg in node.args]

        def as_bytes(value):
            if isinstance(value, str):
                return value.encode('latin-1', 'ignore')
            if isinstance(value, (bytes, bytearray)):
                return bytes(value)
            if isinstance(value, list) and all(isinstance(i, int) and 0 <= i <= 255 for i in value):
                return bytes(value)
            return None

        def as_text(value):
            if isinstance(value, str):
                return value
            if isinstance(value, (bytes, bytearray)):
                return bytes(value).decode('latin-1', 'ignore')
            return None

        if name in ('b64decode', 'urlsafe_b64decode', 'standard_b64decode', 'a2b_base64'):
            data = as_bytes(args[0] if args else None)
            if data is None:
                return None
            data = b''.join(data.split())
            try:
                alt = as_bytes(args[1]) if len(args) > 1 else None
                return base64.b64decode(data + b'=' * ((4 - len(data) % 4) % 4), altchars=alt)
            except Exception:
                return None
        if name == 'b32decode':
            data = as_bytes(args[0] if args else None)
            if data is None:
                return None
            try:
                return base64.b32decode(b''.join(data.split()))
            except Exception:
                return None
        if name == 'b16decode':
            data = as_bytes(args[0] if args else None)
            if data is None:
                return None
            try:
                return base64.b16decode(data.upper())
            except Exception:
                return None
        if name in ('b85decode', 'a85decode'):
            data = as_bytes(args[0] if args else None)
            if data is None:
                return None
            try:
                return (base64.b85decode if name == 'b85decode' else base64.a85decode)(data)
            except Exception:
                return None
        if name in ('unhexlify', 'a2b_hex', 'fromhex'):
            data = as_bytes(args[0] if args else None)
            if data is None:
                return None
            try:
                return binascii.unhexlify(re.sub(rb'\s+', b'', data))
            except Exception:
                return None
        if name == 'decompress' and mod in ('zlib', 'bz2', 'lzma', 'gzip'):
            data = as_bytes(args[0] if args else None)
            if data is None:
                return None
            try:
                if mod == 'zlib':
                    wbits = args[1] if len(args) > 1 and isinstance(args[1], int) else 15
                    return zlib.decompress(data, wbits)
                if mod == 'bz2':
                    return bz2.decompress(data)
                if mod == 'gzip':
                    return zlib.decompress(data, 31)
                return lzma.decompress(data)
            except Exception:
                return None
        if name == 'decode' and mod == 'codecs':
            data = args[0] if args else None
            encoding = args[1] if len(args) > 1 else None
            if isinstance(data, (str, bytes, bytearray)) and isinstance(encoding, str):
                try:
                    if isinstance(data, (bytes, bytearray)):
                        data = bytes(data).decode('latin-1')
                    return codecs.decode(data, encoding)
                except Exception:
                    return None
            return None
        if name == 'decode' and isinstance(fn, ast.Attribute):
            data = as_bytes(self._ev(fn.value, depth + 1))
            if data is not None and args and isinstance(args[0], str):
                try:
                    return data.decode(args[0], 'ignore')
                except Exception:
                    return None
            return None
        if name == 'encode' and isinstance(fn, ast.Attribute):
            data = self._ev(fn.value, depth + 1)
            if isinstance(data, str):
                encoding = args[0] if args and isinstance(args[0], str) else 'utf-8'
                try:
                    return data.encode(encoding)
                except Exception:
                    return None
            return None
        if name in ('replace', 'strip', 'lstrip', 'rstrip') and isinstance(fn, ast.Attribute):
            data = self._ev(fn.value, depth + 1)
            if isinstance(data, (str, bytes)) and args:
                try:
                    if name == 'replace':
                        return data.replace(args[0], args[1] if len(args) > 1 else (b'' if isinstance(data, bytes) else ''))
                    default = b' \t\r\n' if isinstance(data, bytes) else ' \t\r\n'
                    stripped = args[0] if args else default
                    return getattr(data, name)(stripped)
                except Exception:
                    return None
            return None
        if name == 'join' and isinstance(fn, ast.Attribute):
            sep = self._ev(fn.value, depth + 1)
            parts = args[0] if args else None
            if isinstance(parts, list) and all(isinstance(p, (str, bytes)) for p in parts):
                try:
                    if isinstance(sep, bytes):
                        return sep.join(p if isinstance(p, bytes) else p.encode('latin-1', 'ignore') for p in parts)
                    if isinstance(sep, str):
                        return sep.join(p if isinstance(p, str) else p.decode('latin-1', 'ignore') for p in parts)
                except Exception:
                    return None
            return None
        if name == 'chr' and args and isinstance(args[0], int):
            try:
                return chr(args[0])
            except Exception:
                return None
        if name == 'ord' and args:
            value = as_text(args[0])
            if value:
                return ord(value[0])
            return None
        if name in ('bytes', 'bytearray') and args:
            value = args[0]
            if isinstance(value, str):
                encoding = args[1] if len(args) > 1 and isinstance(args[1], str) else 'utf-8'
                try:
                    return value.encode(encoding)
                except Exception:
                    return None
            return as_bytes(value)
        if name == 'str' and args:
            value = args[0]
            if isinstance(value, (bytes, bytearray)):
                return bytes(value).decode('latin-1', 'ignore')
            return value if isinstance(value, (int, str)) else None
        if name == 'int' and args:
            try:
                return int(args[0], args[1]) if len(args) > 1 and isinstance(args[1], int) else int(args[0])
            except Exception:
                return None
        if name in ('compile', 'exec', 'eval'):
            return args[0] if args else None
        return None


def _deobf_static_payloads(text):
    out = []
    try:
        tree = ast.parse(text)
    except Exception:
        return out
    env = {}
    ev = _DeobfEval(env)
    ev.bind_imports(tree)

    def assign(node):
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)):
            value = ev.ev(node.value)
            if isinstance(value, (str, bytes, bytearray, list)):
                env[node.targets[0].id] = value
            return
        if (isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name)
                and node.value is not None):
            value = ev.ev(node.value)
            if isinstance(value, (str, bytes, bytearray, list)):
                env[node.target.id] = value

    for node in tree.body:
        assign(node)
    for node in ast.walk(tree):
        assign(node)

    for node in ast.walk(tree):
        if not isinstance(node, ast.Call) or not node.args:
            continue
        fn = node.func
        nm = fn.id if isinstance(fn, ast.Name) else (fn.attr if isinstance(fn, ast.Attribute) else None)
        if nm not in ('exec', 'eval', 'compile'):
            continue
        value = ev.ev(node.args[0])
        if isinstance(value, (bytes, bytearray)):
            out.append(bytes(value))
        elif isinstance(value, str):
            out.append(value)
        elif isinstance(value, list):
            out.extend(x for x in value if isinstance(x, (str, bytes, bytearray)))
    return out


def _deobf_literal_payloads(text):
    out = []
    for m in re.finditer(r"""(?:b|rb|br)?['"]([A-Za-z0-9+/=%\r\n]{20,})['"]""", text):
        out.extend(_deobf_b64_variants(m.group(1)))
    for m in re.finditer(r"""(?i)(?:fromhex|unhexlify|a2b_hex)\(\s*(?:b|rb|br)?['"]([0-9a-fA-F\s]{20,})['"]""", text):
        try:
            out.append(binascii.unhexlify(re.sub(r'\s+', '', m.group(1)).encode('ascii')))
        except Exception:
            pass
    return out


def _deobf_rot13_payloads(text):
    out = []
    low = text.lower()
    if 'rot13' not in low and 'rot_13' not in low:
        return out
    for m in re.finditer(r"""['"]([^'"]{8,})['"]""", text):
        s = m.group(1)
        try:
            d = codecs.decode(s, 'rot13')
        except Exception:
            continue
        if d != s:
            out.append(d)
    return out


def deobfuscate_file(path, out_dir=None):
    path = normalize_path(path)
    if not os.path.isfile(path):
        return "  [!] fichier introuvable : %s" % path
    data = _read(path)
    out_dir = out_dir or OUT_DIR
    os.makedirs(out_dir, exist_ok=True)
    stem = os.path.splitext(os.path.basename(path))[0]
    seen = set()
    results = []
    budget = [0]

    def walk(blob, depth):
        budget[0] += 1
        if budget[0] > 20000 or depth > 20 or blob is None:
            return
        if isinstance(blob, str):
            key = ('s', len(blob), hash(blob))
            if key in seen:
                return
            seen.add(key)
            text = _deobf_is_source(blob)
            if text is None:
                try:
                    blob = blob.encode('utf-8')
                except Exception:
                    return
            else:
                loader = _deobf_looks_loader(text)
                results.append((depth, text, loader))
                if not loader:
                    return
                for cand in (_deobf_static_payloads(text)
                             + _deobf_literal_payloads(text)
                             + _deobf_rot13_payloads(text)):
                    walk(cand, depth + 1)
                return
        if not isinstance(blob, (bytes, bytearray)):
            return
        blob = bytes(blob)
        key = ('b', len(blob), hash(blob))
        if key in seen:
            return
        seen.add(key)
        disc = _deobf_pyc_variants(blob)
        if disc:
            results.append((depth, disc[0], False))
            return
        text = _deobf_is_source(blob)
        if text is not None:
            loader = _deobf_looks_loader(text)
            results.append((depth, text, loader))
            if not loader:
                return
            for cand in (_deobf_static_payloads(text)
                         + _deobf_literal_payloads(text)
                         + _deobf_rot13_payloads(text)):
                walk(cand, depth + 1)
            return
        for cand in _deobf_bytes_variants(blob):
            walk(cand, depth + 1)
        for cand in _deobf_b64_variants(blob):
            walk(cand, depth + 1)
        for cand in _deobf_xor_variants(blob):
            walk(cand, depth + 1)
        try:
            if re.fullmatch(rb'(?:[0-9a-fA-F\s]{8,})', blob[:200000]):
                walk(binascii.unhexlify(re.sub(rb'\s+', b'', blob[:200000])), depth + 1)
        except Exception:
            pass

    _emit("  deobfuscation : analyse couche 0")
    walk(data, 0)
    if not results:
        for key in range(1, 256):
            probe = bytes(b ^ key for b in data[:8192])
            if b'import ' in probe or b'def ' in probe or b'exec' in probe:
                try:
                    text = _deobf_is_source(bytes(b ^ key for b in data))
                except Exception:
                    text = None
                if text is not None:
                    results.append((0, text, False))
                    break
    if not results:
        return "  [!] aucune source recuperee depuis : %s" % path

    plain = [item for item in results if not item[2]]
    pool = plain or results
    ordered = sorted(results, key=lambda item: (item[0], len(item[1])))
    saved = 0
    for idx, (depth, text, loader) in enumerate(ordered):
        try:
            compile(text, '<deobf>', 'exec')
        except Exception:
            continue
        dst = os.path.join(out_dir, '%s_layer%02d.py' % (stem, idx))
        _write_text(dst, text)
        saved += 1
    best = max(pool, key=lambda item: (item[0], len(item[1])))
    dst = os.path.join(out_dir, stem + '_deobf.py')
    _write_text(dst, best[1])
    layers = max(item[0] for item in results) + 1
    _emit("  deobfuscation : %d couche(s) -> %s" % (layers, os.path.basename(dst)))
    msg = ("  DEOBFUSCATION (%d couche(s))\n  source : %s\n  sortie : %s"
           % (layers, path, dst))
    if saved > 1:
        msg += "\n  couches : %d fichier(s) '%s_layerXX.py'" % (saved, stem)
    return msg


class TUI(object):
    def __init__(self):
        self.cfg = load_config()
        self.tools = load_tools()
        self.mode = 'menu'; self.screen_title = TITLE
        self.typed = ''
        self.report = ''
        self.ask_list = []
        self.answers = []
        self.sel = 0
        self.pending = 'crack'
        self.sel_tool = 0
        self.scroll = 0
        self.status = ''
        self.tick = 0
        self._banner_cols = 0
        self.cols, self.rows = shutil.get_terminal_size(fallback=(120, 44))
        self.box_w = max(40, self.cols - 3)
        self.screen_title = TITLE
        self._banner_title = 'CRACK MAGIC'
        self._banner_is_logo = True
        _lw = max(len(l) for l in LOGO) if LOGO else 1
        self.banner = list(LOGO) + (['', 'by @439K'.center(_lw)] if LOGO else [])
        self.theme_name = self.cfg.get('theme') or DEFAULT_THEME
        self._apply_theme(self.theme_name)
        self.bright = animate_float_cycle(0.5, 1.2, steps=100)
        self.options = [
            ('Patch automatique', 'patch'),
            ('Décompilation', 'decompile'),
            ('Extraction des chaînes', 'strings'),
            ('Mode profond (tout patcher)', 'deep'),
            ('Compiler les .py avant crack', 'build'),
        ]

    def _apply_theme(self, name, save=False):
        self.theme_name = name if name in THEMES else DEFAULT_THEME
        palette = resolve_theme(self.theme_name)
        self.theme_box = palette['box']
        self.theme_accent = palette['accent']
        if self.theme_name == 'Rainbow':
            self.colors = animate_rainbow()
        else:
            self.colors = animate_color_cycle(palette['banner'][0], palette['banner'][1], steps=100)
        self.cfg['theme'] = self.theme_name
        self._banner_cols = 0
        if save:
            save_config(self.cfg)

    def menu_items(self):
        return [
            '[01] Cracker un fichier',
            '[02] Ajouter un outil',
            '[03] Ouvrir un outil',
            '[04] Dernier fichier',
            '[05] Options',
            '[06] Obfuscateur',
            '[07] Deobfuscateur',
            '[08] Theme / couleurs',
            '[09] Quitter',
        ]

    def draw(self):
        term = shutil.get_terminal_size(fallback=(self.cols, self.rows))
        self.cols = max(40, term.columns)
        self.rows = max(12, term.lines)
        if self.mode == 'done':
            self._draw_report()
            return
        self.cols = max(40, term.columns)
        self.rows = max(12, term.lines)
        btitle = 'CRACK MAGIC' if self.screen_title == TITLE else self.screen_title
        if self._banner_cols != self.cols or self._banner_title != btitle:
            if btitle == 'CRACK MAGIC':
                _lw = max(len(l) for l in LOGO) if LOGO else 1
                self.banner = list(LOGO) + (['', 'by @439K'.center(_lw)] if LOGO else [])
                self._banner_is_logo = True
            else:
                self.banner = build_banner(btitle, 'by @439K', self.cols)
                if self.banner is None:
                    self.banner = compact_banner(btitle, 'by @439K',
                                                 min(self.cols - 2, self.box_w + 10))
                self._banner_is_logo = False
            self._banner_cols = self.cols
            self._banner_title = btitle
        self.box_w = max(40, self.cols - 3)
        r, g, b = next(self.colors)
        bright = next(self.bright)
        self.tick += 1

        if self.mode == 'tools':
            if self.tools:
                items = [name for name, _ in self.tools] + ['.. Retour']
            else:
                items = ['(aucun outil ajouté)', '.. Retour']
            depth = 0
        elif self.mode == 'options':
            items = []
            for label, key in self.options:
                items.append(('[x] ' if self.cfg.get(key) else '[ ] ') + label)
            items.append('.. Retour')
            depth = 0
        elif self.mode == 'theme':
            items = []
            for theme_name in THEMES:
                items.append(('[•] ' if theme_name == self.theme_name else '[ ] ') + theme_name)
            items.append('.. Retour')
            depth = 0
        else:
            items = self.menu_items()
            depth = self.sel

        box_h = len(items) + 2
        box = build_box(self.screen_title, items, self.box_w, box_h)

        if self.mode in ('menu', 'tools', 'options', 'theme') and 0 <= depth < len(box) - 2:
            idx = 2 + depth
            if idx < len(box):
                box[idx] = '▶' + box[idx][1:]

        budget = self.rows - 1
        base = box_h + 3
        reserve = 2 if self.mode == 'input' else 1
        full = list(self.banner or [])
        compact = compact_banner(btitle, 'by @439K', min(self.cols - 2, self.box_w + 10))
        trimmed = (full[3:13] + ([full[14]] if len(full) > 14 else [])) if len(full) >= 13 else full
        glyphs = full[3:13] if len(full) >= 13 else full
        def _fits(cand, rsv):
            return len(cand) + base + rsv <= budget
        if getattr(self, '_banner_is_logo', False):
            _lw2 = max(len(l) for l in LOGO) if LOGO else 1
            logo2 = list(LOGO) + ['by @439K'.center(_lw2)]
            logo3 = list(LOGO)
            if _fits(full, reserve):
                banner = full
            elif _fits(logo2, reserve):
                banner = logo2
            elif _fits(logo3, 0):
                banner = logo3
            elif _fits(compact, 0):
                banner = compact
            else:
                banner = []
        else:
            banner = full
            if not _fits(banner, reserve):
                banner = trimmed
            if not _fits(banner, reserve):
                banner = glyphs
            if not _fits(banner, 0):
                banner = compact
            if not _fits(banner, 0):
                banner = []
        max_extra = max(0, budget - (len(banner) + base))

        mask = [True] * (2 * (self.box_w + box_h - 2))
        colors = [[adjust_brightness(c, 1.7 - bright)
                   for c in gradient(self.theme_box[0], self.theme_box[1], box_h + 2)]]
        frame = render_frame(banner, box, rgb_escape(r, g, b), mask, self.box_w, box_h, 2, 2,
                             colors, 0, self.tick, (bright - 0.5) / 0.7, 0)

        lines_extra = []
        if self.mode == 'busy':
            dots = '.' * (1 + self.tick % 3)
            room = max(4, max_extra)
            width = max(24, min(self.cols - 8, 76))
            lines_extra = ['  ' + rgb_escape(0, 255, 255) + self.status + dots + reset_color()]
            lines_extra.append('  +-- CRACK LOG ' + '-' * max(0, width - 16) + '+')
            body = LIVE_LINES[-max(1, room - 4):]
            for line in body:
                lines_extra.append('  | ' + fit_line(line.strip(), width - 4))
            lines_extra.append('  +' + '-' * max(0, width - 3) + '+')
        elif self.mode == 'input':
            prompt = self.ask_list[min(len(self.answers), len(self.ask_list) - 1)] if self.ask_list else ''
            lines_extra = ['  ' + rgb_escape(0, 255, 255) + prompt + ' :' + reset_color() + ' ' + self.typed + '█',
                           '  Entrée valider   Échap annuler']
        elif self.mode == 'done':
            lines = self.report.split('\n')
            limit = max(1, max_extra - 2)
            self.scroll = max(0, min(self.scroll, max(0, len(lines) - limit)))
            shown = lines[self.scroll:self.scroll + limit]
            if len(lines) > limit:
                shown.append('  ... %d/%d lignes (↑↓ défiler)' %
                             (self.scroll + len(shown), len(lines)))
            lines_extra = [fit_line(line, self.cols - 2) for line in shown]
            lines_extra.append('  [Entrée] retour   [Q] quitter')
        elif self.mode == 'tools':
            lines_extra = ['  ↑↓ choisir   Entrée lancer   Échap retour']
        elif self.mode == 'options':
            lines_extra = ['  ↑↓ choisir   Entrée basculer   Échap retour']
        elif self.mode == 'theme':
            lines_extra = ['  ↑↓ choisir   Entrée appliquer   Échap retour']
        else:
            lines_extra = ['  ↑↓ naviguer   Entrée valider   Q quitter']

        lines_extra = lines_extra[:max_extra]
        extra = ('\n' + '\n'.join(lines_extra)) if lines_extra else ''
        paint(frame, extra, self.cols)

    def _draw_report(self):
        """Rapport plein écran : la boîte de menu n'a plus besoin de place."""
        next(self.colors)
        next(self.bright)
        self.tick += 1
        lines = self.report.split('\n')
        budget = self.rows - 2
        compact = compact_banner(self.screen_title, 'by @439K', min(self.cols - 2, self.box_w + 10))
        banner = compact if len(compact) + 8 <= budget else []
        room = max(1, budget - len(banner) - 2 - 1)
        limit = room
        self.scroll = max(0, min(self.scroll, max(0, len(lines) - limit)))
        shown = lines[self.scroll:self.scroll + limit]
        accent = rgb_escape(*self.theme_accent)
        title = '── RAPPORT '
        title += '─' * max(0, min(self.cols - len(title) - 12, 44))
        body = list(banner)
        if body:
            body.append('')
        body.append('  ' + accent + title + reset_color())
        body.extend(fit_line(line, self.cols - 2) for line in shown)
        pos = min(self.scroll + limit, len(lines))
        counter = ('%d/%d ' % (pos, len(lines))) if len(lines) > limit else ''
        body.append('  %s[Entrée] retour   [Q] quitter   ↑↓ défiler%s' % (dim(counter), ''))
        body = body[:max(1, budget)]
        paint('\n'.join(body), '', self.cols)

    def start_crack(self, target):
        target = normalize_path(target)
        report = LiveLog()
        self.run_job(lambda: crack(target, OUT_DIR,
                                   patch=self.cfg.get('patch', True),
                                   decompile_mods=self.cfg.get('decompile', True),
                                   strings=self.cfg.get('strings', True),
                                   deep=self.cfg.get('deep', False),
                                   max_hits=self.cfg.get('max_hits', 25),
                                   build=self.cfg.get('build', False),
                                   report=report))

    def run_job(self, fn):
        del LIVE_LINES[:]
        box = queue.Queue()

        def work():
            try:
                box.put(('ok', fn()))
            except BaseException as exc:
                box.put(('err', exc))

        thread = threading.Thread(target=work, daemon=True)
        self.mode = 'busy'
        self.status = 'Traitement en cours'
        thread.start()
        while thread.is_alive():
            self.draw()
            time.sleep(0.08)
        kind, value = box.get()
        self.mode = 'done'
        self.scroll = 0
        if kind == 'ok':
            self.report = value or '(vide)'
        else:
            self.report = "  [!] %s : %s" % (type(value).__name__, value)

    def handle_input(self, ch):
        if ch == '\x1b':
            self.mode = 'menu'; self.screen_title = TITLE
            self.ask_list = []
            self.answers = []
            self.typed = ''
            return
        if ch in ('\r', '\n'):
            self.answers.append(self.typed.strip().strip('"').strip("'"))
            self.typed = ''
            if len(self.answers) >= len(self.ask_list):
                if self.pending == 'add':
                    name, path = self.answers[0], self.answers[1]
                    self.tools.append((name, path))
                    save_tools(self.tools)
                    self.report = "  Ajouté : %s\n  -> %s" % (name, path)
                    self.mode = 'done'
                else:
                    target = self.answers[0]
                    self.cfg['last_target'] = target
                    hist = self.cfg.setdefault('history', [])
                    hist.insert(0, target)
                    self.cfg['history'] = hist[:10]
                    save_config(self.cfg)
                    self.answers = []
                    self.ask_list = []
                    if self.pending == 'obf':
                        self.run_job(lambda t=target: obfuscate_file(t, OUT_DIR))
                    elif self.pending == 'deobf':
                        self.run_job(lambda t=target: deobfuscate_file(t, OUT_DIR))
                    else:
                        self.start_crack(target)
            return
        if ch in ('\x08', '\x7f'):
            self.typed = self.typed[:-1]
            return
        if ch >= ' ':
            self.typed += ch

    def run(self):
        clear_screen()
        ascii_glitch_intro(self.banner, 0.9)
        while True:
            self.draw()
            if msvcrt is None:
                key = sys.stdin.read(1)
            else:
                if not msvcrt.kbhit():
                    time.sleep(0.05)
                    continue
                key = msvcrt.getwch()
            if key == '':
                time.sleep(0.05)
                continue

            if key == '\x03':
                return

            if self.mode == 'busy':
                continue

            if self.mode == 'input':
                if key in ('\x00', '\xe0'):
                    if msvcrt:
                        msvcrt.getwch()
                    continue
                self.handle_input(key)
                continue

            if self.mode == 'done':
                if key in ('\r', '\n', ' '):
                    self.mode = 'menu'; self.screen_title = TITLE
                elif key in ('q', 'Q'):
                    return
                elif key in ('\x00', '\xe0'):
                    sub = msvcrt.getwch() if msvcrt else ''
                    if sub == 'H':
                        self.scroll = max(0, self.scroll - 1)
                    elif sub == 'P':
                        self.scroll += 1
                continue

            if self.mode in ('tools', 'options', 'theme'):
                if self.mode == 'tools':
                    count = len(self.tools) if self.tools else 1
                elif self.mode == 'options':
                    count = len(self.options)
                else:
                    count = len(THEMES)
                if key in ('\x00', '\xe0'):
                    sub = msvcrt.getwch() if msvcrt else ''
                    if sub == 'H':
                        self.sel_tool = (self.sel_tool - 1) % max(1, count + 1)
                    elif sub == 'P':
                        self.sel_tool = (self.sel_tool + 1) % max(1, count + 1)
                elif key in ('\x1b', 'q', 'Q'):
                    self.mode = 'menu'; self.screen_title = TITLE
                elif key in ('\r', '\n'):
                    if self.mode == 'options':
                        if self.sel_tool < len(self.options):
                            label, cfg_key = self.options[self.sel_tool]
                            self.cfg[cfg_key] = not self.cfg.get(cfg_key, False)
                            save_config(self.cfg)
                        else:
                            self.mode = 'menu'; self.screen_title = TITLE
                    elif self.mode == 'theme':
                        names = list(THEMES)
                        if self.sel_tool < len(names):
                            self._apply_theme(names[self.sel_tool], save=True)
                        else:
                            self.mode = 'menu'; self.screen_title = TITLE
                    else:
                        if not self.tools or self.sel_tool >= len(self.tools):
                            self.mode = 'menu'; self.screen_title = TITLE
                        else:
                            err = launch(self.tools[self.sel_tool][1])
                            clear_screen()
                            if err:
                                self.report, self.mode = err, 'done'
                continue

            if key in ('\x00', '\xe0'):
                sub = msvcrt.getwch() if msvcrt else ''
                if sub == 'H':
                    self.sel = (self.sel - 1) % len(self.menu_items())
                elif sub == 'P':
                    self.sel = (self.sel + 1) % len(self.menu_items())
                continue

            low = key.lower()
            if low in ('w', 'k'):
                self.sel = (self.sel - 1) % len(self.menu_items())
            elif low in ('s', 'j'):
                self.sel = (self.sel + 1) % len(self.menu_items())
            elif low == 't':
                names = list(THEMES)
                idx = (names.index(self.theme_name) + 1) % len(names) if self.theme_name in names else 0
                self._apply_theme(names[idx], save=True)
            elif low == 'q':
                return
            elif key in ('\r', '\n'):
                if self.sel == 0:
                    self.screen_title = 'CRACKER'
                    self.pending = 'crack'
                    self.ask_list, self.answers, self.typed, self.mode = ['Chemin (fichier, .py, dossier)'], [], '', 'input'
                elif self.sel == 1:
                    self.screen_title = 'AJOUTER'
                    self.pending = 'add'
                    self.ask_list, self.answers, self.typed, self.mode = ['Nom du bouton', 'Chemin du script'], [], '', 'input'
                elif self.sel == 2:
                    self.screen_title = 'OUTILS'
                    self.tools = load_tools()
                    self.sel_tool = 0
                    self.mode = 'tools'
                elif self.sel == 3:
                    self.screen_title = 'CRACKER'
                    last = self.cfg.get('last_target') or ''
                    if last and os.path.exists(normalize_path(last)):
                        self.start_crack(last)
                    else:
                        self.report = "  [!] Aucun fichier précédent valide."
                        self.mode = 'done'
                elif self.sel == 4:
                    self.screen_title = 'OPTIONS'
                    self.sel_tool = 0
                    self.mode = 'options'
                elif self.sel == 5:
                    self.screen_title = 'OBFUSCATEUR'
                    self.pending = 'obf'
                    self.ask_list, self.answers, self.typed, self.mode = ['Chemin du .py a obfusquer'], [], '', 'input'
                elif self.sel == 6:
                    self.screen_title = 'DEOBFUSCATEUR'
                    self.pending = 'deobf'
                    self.ask_list, self.answers, self.typed, self.mode = ['Chemin du fichier obfusque (loader .py)'], [], '', 'input'
                elif self.sel == 7:
                    self.screen_title = 'THEME'
                    self.sel_tool = list(THEMES).index(self.theme_name) if self.theme_name in THEMES else 0
                    self.mode = 'theme'
                else:
                    return

def run_tui():
    setup_console()
    tui = TUI()
    try:
        tui.run()
    except KeyboardInterrupt:
        pass
    finally:
        restore_console()

def build_parser():
    p = argparse.ArgumentParser(
        prog='message.py',
        description='CRACK MAGIC v%s — analyse / extraction / patch' % VERSION,
        epilog='Sans argument : interface animée. Avec une cible : mode CLI.',
        formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('target', nargs='?', help='fichier à analyser (.exe, .py, .pyc, .zip, .pyz)')
    p.add_argument('-o', '--out', default=None, help='dossier de sortie (défaut : tool/crackmagic/out)')
    p.add_argument('--patch', dest='patch', action='store_true', default=True, help='active le patch (défaut)')
    p.add_argument('--no-patch', dest='patch', action='store_false', help='désactive le patch')
    p.add_argument('--no-decompile', dest='decompile', action='store_false', default=True,
                   help='désactive la décompilation')
    p.add_argument('--no-strings', dest='strings', action='store_false', default=True,
                   help='désactive le dump de chaînes')
    p.add_argument('--deep', action='store_true',
                   help='mode profond : patche et analyse tous les modules, pas seulement les suspects')
    p.add_argument('--build', action='store_true',
                   help='compile la cible (.py ou dossier) en exe puis la cracke')
    p.add_argument('--onedir', action='store_true', help='build en dossier au lieu de onefile')
    p.add_argument('--windowed', action='store_true', help='build sans console')
    p.add_argument('--build-arg', action='append', default=[], metavar='ARG',
                   help="argument supplémentaire pour PyInstaller (répétable)")
    p.add_argument('--max-hits', type=int, default=25, help='nombre max de pistes (défaut 25)')
    p.add_argument('--swap', action='append', default=[], metavar='OLD=NEW',
                   help='remplacement supplémentaire (même longueur) — répétable')
    p.add_argument('--scan', metavar='DIR', help='scanne un dossier (chasse aux licences)')
    p.add_argument('--fixdir', metavar='DIR', help='genere main.py + crack_<nom>/ + source_<nom>/ + source.py')
    p.add_argument('--add', nargs=2, metavar=('NOM', 'CHEMIN'), help='ajoute un outil au lanceur')
    p.add_argument('--list', action='store_true', help='liste les outils enregistrés')
    p.add_argument('--open', metavar='NOM', help='lance un outil enregistré')
    p.add_argument('--deobf', action='store_true', help='force la deobfuscation de la cible (.py)')
    p.add_argument('--theme', metavar='NOM', help='choisit le theme de couleurs (voir --themes)')
    p.add_argument('--themes', action='store_true', help='liste les themes disponibles')
    p.add_argument('--json', action='store_true', help='sortie JSON')
    p.add_argument('--no-color', action='store_true', help='désactive les couleurs')
    p.add_argument('--version', action='version', version='CRACK MAGIC %s' % VERSION)
    return p

def parse_swaps(pairs):
    swaps = []
    for pair in pairs:
        if '=' not in pair:
            print("  [!] --swap ignoré (format OLD=NEW) : %s" % pair, file=sys.stderr)
            continue
        old, new = pair.split('=', 1)
        ob, nb = old.encode('latin-1', 'replace'), new.encode('latin-1', 'replace')
        if len(ob) != len(nb):
            print("  [!] --swap ignoré (longueurs différentes) : %s" % pair, file=sys.stderr)
            continue
        swaps.append((ob, nb))
    return swaps

def cli(argv):
    global COLOR
    args = build_parser().parse_args(argv)
    if args.no_color:
        COLOR = False
    setup_console()

    if args.themes:
        for idx, theme_name in enumerate(THEMES, 1):
            print("  [%02d] %s" % (idx, theme_name))
        return 0
    if args.theme:
        cfg = load_config()
        cfg['theme'] = args.theme if args.theme in THEMES else DEFAULT_THEME
        save_config(cfg)

    if args.fixdir:
        dest = normalize_path(args.fixdir)
        if not os.path.isdir(dest):
            print("  [!] dossier introuvable : %s" % dest)
            return 1
        moved = fix_packages(os.path.join(dest, '_pyc'))
        native = merge_native(dest)
        malformed = 0
        try:
            clean_junk(dest)
            malformed = verify_dossier(dest)
        except Exception:
            pass
        write_launcher(dest)
        try:
            org = organize_output(dest, os.path.basename(dest))
        except Exception:
            org = None
        print("  reorganise (%d) + natifs (%d) + malformes (%d) + main.py -> %s"
              % (moved, native, malformed, dest))
        if org:
            print("  crack    : %s" % org['crack'])
            print("  source   : %s" % org['source'])
            print("  source.py: %s" % org['source_py'])
        return 0

    if args.list:
        tools = load_tools()
        if not tools:
            print("  Aucun outil enregistré.")
        for i, (name, path) in enumerate(tools, 1):
            print("  [%02d] %s -> %s" % (i, name, path))
        return 0

    if args.add:
        name, path = args.add
        tools = load_tools()
        tools.append((name, path))
        save_tools(tools)
        print("  Ajouté : %s -> %s" % (name, path))
        return 0

    if args.open:
        tools = dict(load_tools())
        if args.open.isdigit() and 1 <= int(args.open) <= len(tools):
            name = list(tools)[int(args.open) - 1]
        else:
            name = args.open
        if name not in tools:
            print("  [!] outil inconnu : %s" % name, file=sys.stderr)
            return 1
        err = launch(tools[name])
        if err:
            print(err, file=sys.stderr)
            return 1
        return 0

    if args.scan:
        for line in scan_dir(args.scan, args.max_hits):
            print(line if COLOR else line)
        return 0

    if not args.target:
        run_tui()
        return 0

    if args.deobf:
        print(deobfuscate_file(args.target, args.out))
        return 0

    swaps = parse_swaps(args.swap)
    lines = []
    started = time.time()
    report = crack(args.target, args.out, patch=args.patch, decompile_mods=args.decompile,
                   strings=args.strings, deep=args.deep, max_hits=args.max_hits,
                   swaps=swaps, report=lines, build=args.build,
                   onefile=not args.onedir, windowed=args.windowed,
                   build_args=args.build_arg)
    elapsed = time.time() - started
    if args.json:
        payload = {
            'target': args.target,
            'out': args.out or OUT_DIR,
            'elapsed': round(elapsed, 2),
            'lines': report.split('\n'),
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        print(report)
        print("  terminé en %.2fs" % elapsed)
    return 0

def main():
    setup_console()
    try:
        return cli(sys.argv[1:])
    except KeyboardInterrupt:
        return 130
    except Exception:
        traceback.print_exc()
        return 1
    finally:
        restore_console()

if __name__ == '__main__':
    sys.exit(main())
