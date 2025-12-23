# simple colormap utilities and several test colormaps + print helper

def _rgb_escape(r, g, b):
    # truecolor ANSI foreground
    return f"\033[38;2;{int(r)};{int(g)};{int(b)}m"

def _linear_gradient(colors, n=32):
    """
    colors: list of (r,g,b) tuples (0-255)
    returns list of ANSI escape strings length n
    """
    if n <= 1:
        return [_rgb_escape(*colors[-1])]
    out = []
    segs = max(1, len(colors) - 1)
    # distribute steps across segments
    base = n // segs
    rem = n % segs
    steps = [base + (1 if i < rem else 0) for i in range(segs)]
    for si in range(segs):
        a = colors[si]
        b = colors[si + 1]
        step = max(1, steps[si])
        for i in range(step):
            t = i / max(1, step - 1)
            r = a[0] + (b[0] - a[0]) * t
            g = a[1] + (b[1] - a[1]) * t
            bb = a[2] + (b[2] - a[2]) * t
            out.append(_rgb_escape(r, g, bb))
    # trim or pad to exact n
    if len(out) >= n:
        return out[:n]
    else:
        return out + [out[-1]] * (n - len(out))

# basic colormap palettes (tuples are R,G,B 0-255)
_test_colors = [
    (0, 0, 180),
    (0, 180, 255),
    (0, 200, 0),
    (255, 200, 0),
    (200, 0, 0),
]

_viridis_colors = [
    (68,1,84),
    (59,82,139),
    (33,145,140),
    (94,201,98),
    (253,231,37),
]

_hot_colors = [
    (20,0,0),
    (200,0,0),
    (255,180,0),
    (255,255,200),
]

_cool_colors = [
    (0,0,255),
    (0,255,255),
    (255,0,255),
]

_gray_colors = [
    (0,0,0),
    (255,255,255),
]

CMAPS = {
    "test": _linear_gradient(_test_colors, n=32),
    "viridis_like": _linear_gradient(_viridis_colors, n=64),
    "hot": _linear_gradient(_hot_colors, n=32),
    "cool": _linear_gradient(_cool_colors, n=32),
    "gray": _linear_gradient(_gray_colors, n=32),
}

_RESET = "\033[0m"

def print_all(length: int = 40, sep: int = 2):
    """
    Print all available colormaps horizontally.
    Each colormap is printed as a horizontal gradient of `length` characters,
    with the colormap name centered on top of its block. Blocks are separated
    by `sep` spaces.
    """
    if length < 1:
        raise ValueError("length must be >= 1")
    names = list(CMAPS.keys())
    sep_str = " " * sep

    # build header line with each name centered in a block of `length`
    header_parts = [name.center(length) for name in names]
    header = sep_str.join(header_parts)

    # build gradient line for each cmap
    bars = []
    for name in names:
        cmap = CMAPS[name]
        L = len(cmap)
        bar_chars = []
        if length == 1:
            idxs = [0]
        else:
            idxs = [int(round(i * (L - 1) / (length - 1))) for i in range(length)]
        for idx in idxs:
            color = cmap[max(0, min(L - 1, idx))]
            bar_chars.append(f"{color}█{_RESET}")
        bars.append("".join(bar_chars))


    for i in range(len(CMAPS)):
        print(header_parts[i])
        print(bars[i])