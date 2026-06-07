#!/usr/bin/env python3
"""
AGENT SMITH - Welcome Banner
Run this script to see the full-color terminal banner.

Usage:
    python scripts/banner.py              # Instant with rainbow colors
    python scripts/banner.py --animate    # Matrix rain + boot sequence animation
    python scripts/banner.py --no-color   # Plain text for README
"""

import os
import sys
import time
import random
import shutil
import re

# -- ANSI escape codes ---------------------------------------------------
ESC    = '\033['
R      = f'{ESC}0m'
BOLD   = f'{ESC}1m'
DIM    = f'{ESC}2m'
HIDE   = f'{ESC}?25l'
SHOW   = f'{ESC}?25h'
CLEAR  = f'{ESC}2J{ESC}H'
HOME   = f'{ESC}H'

# Standard colors
RED    = f'{ESC}1;31m'
GREEN  = f'{ESC}32m'
BGREEN = f'{ESC}1;32m'
DGREEN = f'{ESC}2;32m'
YELLOW = f'{ESC}1;33m'
BLUE   = f'{ESC}34m'
BBLUE  = f'{ESC}1;34m'
MAGENTA= f'{ESC}1;35m'
CYAN   = f'{ESC}1;36m'
WHITE  = f'{ESC}1;37m'


def rgb(r, g, b):
    """24-bit true color escape code."""
    return f'{ESC}38;2;{r};{g};{b}m'


# Rainbow gradient palette (18 colors for smooth transitions)
RAINBOW = [
    rgb(255, 0, 0),       # Red
    rgb(255, 80, 0),      # Orange-red
    rgb(255, 160, 0),     # Orange
    rgb(255, 220, 0),     # Gold
    rgb(200, 255, 0),     # Yellow-green
    rgb(0, 255, 0),       # Green
    rgb(0, 255, 128),     # Spring green
    rgb(0, 255, 255),     # Cyan
    rgb(0, 180, 255),     # Sky blue
    rgb(0, 100, 255),     # Blue
    rgb(80, 0, 255),      # Indigo
    rgb(160, 0, 255),     # Violet
    rgb(255, 0, 255),     # Magenta
    rgb(255, 0, 180),     # Pink
    rgb(255, 0, 100),     # Hot pink
    rgb(255, 50, 50),     # Warm red
]

MATRIX_CHARS = "abcdefABCDEF0123456789@#$%&!?<>{}[]|/\\~^"

# -- Inner box width (visible chars between left and right padding) ------
BOX_W = 62


def visible_len(s):
    """Length of string ignoring ANSI escape codes."""
    return len(re.sub(r'\033\[[^m]*m', '', s))


def pad(content, width=BOX_W):
    """Pad content to fixed visible width."""
    vl = visible_len(content)
    return content + ' ' * max(0, width - vl)


def box_line(content, bc=GREEN, fc=DGREEN, rs=R):
    """Single content line inside the box."""
    return f'{fc}  ░{bc}║  {pad(content)}  {bc}║{fc}░{rs}'


def box_top(bc=GREEN, fc=DGREEN, rs=R):
    return f'{fc}  ░{bc}╔{"═" * (BOX_W + 4)}╗{fc}░{rs}'


def box_bottom(bc=GREEN, fc=DGREEN, rs=R):
    return f'{fc}  ░{bc}╚{"═" * (BOX_W + 4)}╝{fc}░{rs}'


def box_mid(bc=GREEN, fc=DGREEN, rs=R):
    return f'{fc}  ░{bc}╠{"═" * (BOX_W + 4)}╣{fc}░{rs}'


def scan_line(fc=DGREEN, rs=R):
    return f'{fc}  {"░" * (BOX_W + 8)}{rs}'


# -- Block letter art (ANSI Shadow font) ---------------------------------
AGENT_ART = [
    " █████╗  ██████╗ ███████╗███╗   ██╗████████╗",
    "██╔══██╗██╔════╝ ██╔════╝████╗  ██║╚══██╔══╝",
    "███████║██║  ███╗█████╗  ██╔██╗ ██║   ██║   ",
    "██╔══██║██║   ██║██╔══╝  ██║╚██╗██║   ██║   ",
    "██║  ██║╚██████╔╝███████╗██║ ╚████║   ██║   ",
    "╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝   ╚═╝   ",
]

SMITH_ART = [
    "███████╗███╗   ███╗██╗████████╗██╗  ██╗",
    "██╔════╝████╗ ████║██║╚══██╔══╝██║  ██║",
    "███████╗██╔████╔██║██║   ██║   ███████║",
    "╚════██║██║╚██╔╝██║██║   ██║   ██╔══██║",
    "███████║██║ ╚═╝ ██║██║   ██║   ██║  ██║",
    "╚══════╝╚═╝     ╚═╝╚═╝   ╚═╝   ╚═╝  ╚═╝",
]


def rainbow_line(text, offset=0):
    """Color each character in a line with rainbow gradient."""
    result = ''
    ci = offset
    for ch in text:
        result += RAINBOW[ci % len(RAINBOW)] + ch
        if ch not in ' ':
            ci += 1
    return result + R


def gradient_line(text, start_rgb, end_rgb, total_lines=6, line_idx=0):
    """Color a line with a vertical gradient."""
    t = line_idx / max(total_lines - 1, 1)
    r = int(start_rgb[0] + (end_rgb[0] - start_rgb[0]) * t)
    g = int(start_rgb[1] + (end_rgb[1] - start_rgb[1]) * t)
    b = int(start_rgb[2] + (end_rgb[2] - start_rgb[2]) * t)
    return rgb(r, g, b) + text + R


# -- Build the banner ----------------------------------------------------
def build_banner(color=True):
    """Build the full AGENT SMITH banner."""
    lines = []

    if color:
        bc, fc, rs = GREEN, DGREEN, R
    else:
        bc = fc = rs = ''

    # Color helpers (no-op when color=False)
    def c(code):
        return code if color else ''

    # -- Title section --
    lines.append('')
    lines.append(scan_line(fc, rs) if color else '  ' + 'x' * 70)
    lines.append(box_top(bc, fc, rs))
    lines.append(box_line('', bc, fc, rs))

    # AGENT in rainbow
    for i, art in enumerate(AGENT_ART):
        colored = rainbow_line(art, offset=i * 3) if color else art
        lines.append(box_line(colored, bc, fc, rs))

    # SMITH in cyan->magenta gradient
    for i, art in enumerate(SMITH_ART):
        if color:
            colored = gradient_line(art, (0, 255, 255), (200, 0, 255), len(SMITH_ART), i)
        else:
            colored = art
        lines.append(box_line(colored, bc, fc, rs))

    lines.append(box_line('', bc, fc, rs))
    tagline = f'{c(YELLOW)}"We are inevitable."{c(DGREEN)}  -- Your AI dev team'
    lines.append(box_line(tagline, bc, fc, rs))
    lines.append(box_line('', bc, fc, rs))

    # -- Boot sequence --
    lines.append(box_mid(bc, fc, rs))
    lines.append(box_line('', bc, fc, rs))

    boot_lines = [
        f'{c(WHITE)}> CLONING AGENTS .......................................{c(BGREEN)} [OK]',
        f'{c(WHITE)}> AGENTS  [{c(BGREEN)}3{c(WHITE)}]  {c(MAGENTA)}writer{c(WHITE)} . {c(MAGENTA)}orchestrator{c(WHITE)} . {c(MAGENTA)}architect{c(WHITE)} .......{c(BGREEN)} [OK]',
        f'{c(WHITE)}> SKILLS [{c(BGREEN)}12{c(WHITE)}]  {c(CYAN)}onboard{c(WHITE)} . {c(CYAN)}spec{c(WHITE)} . {c(CYAN)}build{c(WHITE)} . {c(CYAN)}test{c(WHITE)} ..........{c(BGREEN)} [OK]',
        f'{c(WHITE)}>              {c(CYAN)}debug{c(WHITE)} . {c(CYAN)}audit{c(WHITE)} . {c(RED)}devops{c(WHITE)} . {c(RED)}red-team{c(WHITE)} ......{c(BGREEN)} [OK]',
        f'{c(WHITE)}> {c(BGREEN)}MULTIPLYING{c(WHITE)} ..........................................{c(BGREEN)} [OK]',
    ]
    for bl in boot_lines:
        lines.append(box_line(bl, bc, fc, rs))

    lines.append(box_line('', bc, fc, rs))

    # -- Workflow pipeline --
    lines.append(box_mid(bc, fc, rs))
    lines.append(box_line('', bc, fc, rs))

    pipe_lines = [
        f'{c(BGREEN)}DEFINE{c(GREEN)} ───▶ {c(BGREEN)}PLAN{c(GREEN)} ───▶ {c(YELLOW)}BUILD{c(GREEN)} ───▶ {c(CYAN)}TEST',
        f'{c(GREEN)}  │                    │           │',
        f'{c(GREEN)}  ▼                    ▼           ▼',
        f'{c(RED)}SECURE{c(GREEN)} ───▶ {c(MAGENTA)}DEPLOY{c(GREEN)} ───▶ {c(BBLUE)}MONITOR{c(GREEN)} ───▶ {c(WHITE)}AUDIT',
    ]
    for pl in pipe_lines:
        lines.append(box_line(pl, bc, fc, rs))

    lines.append(box_line('', bc, fc, rs))

    # -- Footer --
    lines.append(box_mid(bc, fc, rs))
    lines.append(box_line(f'{c(DGREEN)}AI-powered multi-agent development methodology', bc, fc, rs))
    footer_url = f'{c(DGREEN)}github.com/saelfeki/copilot-dev-workflow            {c(WHITE)}v1.0.0'
    lines.append(box_line(footer_url, bc, fc, rs))
    credits = f'{c(DGREEN)}Credits: {c(CYAN)}Sami El Fekih'
    lines.append(box_line(credits, bc, fc, rs))
    lines.append(box_bottom(bc, fc, rs))
    lines.append(scan_line(fc, rs) if color else '  ' + 'x' * 70)
    lines.append(R if color else '')

    return lines


# -- Decryption Reveal Animation ------------------------------------------
SCRAMBLE_CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789@#$%&!?<>{}[]|/\\~^*+=:;."


def strip_ansi(s):
    """Remove all ANSI escape codes from a string."""
    return re.sub(r'\033\[[^m]*m', '', s)


def get_ansi_at(colored_line, char_idx):
    """Get the ANSI color active at a given visible character position."""
    visible_pos = 0
    current_color = ''
    i = 0
    text = colored_line

    while i < len(text):
        # Check for ANSI escape
        m = re.match(r'(\033\[[^m]*m)', text[i:])
        if m:
            current_color = m.group(1)
            i += len(m.group(1))
            continue
        if visible_pos == char_idx:
            return current_color
        visible_pos += 1
        i += 1
    return current_color


def animate_banner():
    """Decryption reveal: Matrix rain resolves into the banner."""
    sys.stdout.write(HIDE)
    sys.stdout.flush()

    # Build final banner
    final_colored = build_banner(color=True)
    final_plain = build_banner(color=False)

    # Strip trailing empty lines
    while final_plain and not final_plain[-1].strip():
        final_plain.pop()
        final_colored.pop()
    while final_plain and not final_plain[0].strip():
        final_plain.pop(0)
        final_colored.pop(0)

    num_rows = len(final_plain)
    num_cols = max(len(strip_ansi(l)) for l in final_colored)

    # Build the plain text grid (what we're decoding into)
    target_grid = []
    for line in final_plain:
        row = list(line.ljust(num_cols))
        target_grid.append(row)

    # State: which cells are "decoded" (showing final char)
    decoded = [[False] * num_cols for _ in range(num_rows)]

    # State: current display (starts as random Matrix chars)
    display = []
    for r in range(num_rows):
        row = []
        for c in range(num_cols):
            if target_grid[r][c] == ' ':
                row.append(' ')
                decoded[r][c] = True  # spaces are pre-decoded
            else:
                row.append(random.choice(SCRAMBLE_CHARS))
        display.append(row)

    # Compute decode order: top to bottom, with some randomness
    decode_order = []
    for r in range(num_rows):
        for c in range(num_cols):
            if not decoded[r][c]:
                decode_order.append((r, c))

    # Add slight randomness to order (shuffle within rows)
    import itertools
    grouped = {}
    for r, c in decode_order:
        grouped.setdefault(r, []).append((r, c))
    decode_order = []
    for r in sorted(grouped.keys()):
        cells = grouped[r]
        random.shuffle(cells)
        decode_order.extend(cells)

    total_cells = len(decode_order)
    total_frames = 45  # animation duration in frames
    cells_per_frame = max(1, total_cells // total_frames)

    # Phase 1: Full matrix rain (all scrambled)
    sys.stdout.write(CLEAR)
    frame_delay = 0.055

    # Show initial scrambled state
    for _ in range(8):
        output = HOME
        for r in range(num_rows):
            line = ''
            for c in range(num_cols):
                if decoded[r][c]:
                    line += display[r][c]
                else:
                    ch = random.choice(SCRAMBLE_CHARS)
                    display[r][c] = ch
                    # Green tint for scrambled chars
                    shade = random.choice([DGREEN, GREEN, BGREEN])
                    line += shade + ch + R
            output += line + '\n'
        sys.stdout.write(output)
        sys.stdout.flush()
        time.sleep(frame_delay)

    # Phase 2: Progressive decode (Matrix -> banner)
    decode_idx = 0
    for frame in range(total_frames + 10):
        # Decode a batch of cells this frame
        batch = min(cells_per_frame, total_cells - decode_idx)
        # Accelerate towards the end
        if frame > total_frames * 0.7:
            batch = min(batch * 3, total_cells - decode_idx)

        for _ in range(batch):
            if decode_idx < total_cells:
                r, c = decode_order[decode_idx]
                decoded[r][c] = True
                display[r][c] = target_grid[r][c]
                decode_idx += 1

        # Render frame
        output = HOME
        for r in range(num_rows):
            line = ''
            for c in range(num_cols):
                if decoded[r][c]:
                    ch = display[r][c]
                    # Use the final colored version's color for decoded chars
                    color = get_ansi_at(final_colored[r], c)
                    if ch == ' ':
                        line += ch
                    else:
                        line += (color if color else '') + ch + R
                else:
                    # Still scrambled — cycle the random char
                    ch = random.choice(SCRAMBLE_CHARS)
                    shade = random.choice([DGREEN, GREEN])
                    line += shade + ch + R
            output += line + '\n'

        sys.stdout.write(output)
        sys.stdout.flush()
        time.sleep(frame_delay)

        if decode_idx >= total_cells:
            break

    # Phase 3: Final clean render (full colored banner)
    time.sleep(0.3)
    sys.stdout.write(CLEAR)
    for line in final_colored:
        print(line)

    sys.stdout.write(SHOW)
    sys.stdout.flush()


# -- Main -----------------------------------------------------------------
def main():
    no_color = '--no-color' in sys.argv
    animate = '--animate' in sys.argv

    if animate and not no_color:
        try:
            animate_banner()
        except KeyboardInterrupt:
            sys.stdout.write(SHOW + R + '\n')
    else:
        lines = build_banner(color=not no_color)
        print('\n'.join(lines))


if __name__ == '__main__':
    main()
