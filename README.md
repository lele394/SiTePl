# SiTePl — Terminal plotting utilities

Small, dependency-light utilities to draw simple terminal plots and colored heatmaps.

Requirements
- Python 3.7+
- numpy (see [SiTePl/requirements.txt](SiTePl/requirements.txt))

Quick overview
- Terminal heatmaps: [`SiTePl.Heatmap`](SiTePl/heatmap.py)
- Colormaps: [`SiTePl.cmap.CMAPS`](SiTePl/cmap.py) and helper [`SiTePl.cmap.print_all`](SiTePl/cmap.py)
- Other utilities: terminal graphing in [`SiTePl.graph`](SiTePl/graph.py)

Installation
- Copy the `SiTePl` package folder into your project or install it in your PYTHONPATH.
- Install requirements: `pip install -r SiTePl/requirements.txt`

Examples

1) Basic heatmap
```py
import numpy as np
import SiTePl as spl

# sample 2D data
x = np.linspace(0, 4 * np.pi, 40)
y = np.linspace(0, 4 * np.pi, 40)
X, Y = np.meshgrid(x, y)
data = (np.sin(X) + np.cos(Y))

# create and show heatmap
hm = spl.Heatmap(data,
                 cmap='test',        # choose a cmap name from spl.cmap.CMAPS
                 colorbar=True,
                 x_label=["A","B","C"],   # vertical labels on x axis
                 y_label=["top","mid","bot"], # labels on left
                 title="My heatmap",
                 scale=2,            # each cell = scale rows × (2*scale) cols
                 gap=4)              # gap between heatmap and colorbar
hm.show()
```

2) Register and use a custom colormap
```py
import SiTePl as spl

# define a simple 3-step colormap (ANSI truecolor escape sequences expected)
my_cmap = [
    "\033[38;2;0;0;255m",   # blue
    "\033[38;2;0;255;0m",   # green
    "\033[38;2;255;0;0m",   # red
]

# register it at runtime
spl.cmap.CMAPS["my_gradient"] = my_cmap

# use it
# hm = spl.Heatmap(data, cmap='my_gradient', ...)
```

3) Preview all available colormaps
```py
import SiTePl as spl

# prints all registered CMAPS horizontally with names on top
spl.cmap.print_all(length=40)
```

Notes and pointers
- Colormaps are stored in [`SiTePl/cmap.py`](SiTePl/cmap.py) as lists of ANSI color escape strings (key: name).
- You can add or replace entries in `CMAPS` at runtime (see example above).
- Heatmap rendering uses terminal block characters and ANSI escapes (modern terminals with truecolor support recommended).
- Title centering is computed relative to the heatmap block (left offset accounts for y-label width).
- For full implementation details inspect:
  - [`SiTePl/heatmap.py`](SiTePl/heatmap.py)
  - [`SiTePl/cmap.py`](SiTePl/cmap.py)
  - [`SiTePl/graph.py`](SiTePl/graph.py)

License / Disclaimer
- Small utility code for terminal display. No warranty. Use as needed.