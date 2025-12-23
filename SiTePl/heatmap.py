import numpy as np
from .tools import get_terminal_size
from .Color import Color
from .cmap import CMAPS


class Heatmap:
    def __init__(self, data: np.ndarray, cmap: str = "test", colorbar: bool = False,
                 x_label: list = None, y_label: list = None, title: str = "",
                 scale: int = 1, gap: int = 2):
        if not isinstance(data, np.ndarray) or data.ndim != 2:
            raise ValueError("Heatmap expects a 2D numpy.ndarray")
        if not isinstance(scale, int) or scale < 1:
            raise ValueError("scale must be an integer >= 1")
        self.data = data
        self.cmap_name = cmap
        self.cmap = CMAPS.get(cmap, CMAPS["test"])
        self.colorbar = colorbar
        self.x_label = x_label or []
        self.y_label = y_label or []
        self.title = title
        self.scale = int(scale)
        self.gap = int(gap)

    def show(self):
        # disable terminal-size checks: compute layout from data, labels and scale only
        x_label_height = max((len(s) for s in self.x_label), default=0)
        y_label_width = max((len(s) for s in self.y_label), default=0)

        cb_bar_w = 3 if self.colorbar else 0
        cb_tick_w = 8 if self.colorbar else 0
        cb_total_w = cb_bar_w + cb_tick_w

        # cell size: height = scale rows, width = 2*scale columns (2:1 ratio preserved)
        cell_h = self.scale
        cell_w = 2 * self.scale

        nrows, ncols = self.data.shape
        required_rows = nrows * cell_h
        required_cols = ncols * cell_w

        # total output height/width computed purely from content (no terminal queries/checks)
        total_height = required_rows + x_label_height
        # columns must accommodate y labels, heatmap, gap, colorbar and some tick padding
        columns = y_label_width + required_cols + self.gap + cb_total_w + 10
        # continue with existing drawing logic...

        dmin = float(np.nanmin(self.data))
        dmax = float(np.nanmax(self.data))
        if dmax == dmin:
            dmax = dmin + 1.0

        cmap_list = self.cmap
        cmap_len = len(cmap_list)

        def map_color(v):
            t = (v - dmin) / (dmax - dmin)
            i = int(round(t * (cmap_len - 1)))
            i = max(0, min(cmap_len - 1, i))
            return cmap_list[i]

        # prepare screen buffer with exact needed height
        screen = [[" " for _ in range(columns)] for _ in range(total_height)]
        offset_x = y_label_width
        offset_y = 0

        # draw heatmap: each data cell expands over cell_h x cell_w terminal cells
        for rdata in range(nrows):
            for cdata in range(ncols):
                color = map_color(float(self.data[rdata, cdata]))
                for dr in range(cell_h):
                    tr = offset_y + rdata * cell_h + dr
                    if not (0 <= tr < total_height):
                        continue
                    for dc in range(cell_w):
                        tc = offset_x + cdata * cell_w + dc
                        if 0 <= tc < columns:
                            screen[tr][tc] = color + "█" + Color.RESET

        # draw y labels (evenly spaced over data rows) aligned to their row start
        if self.y_label:
            L = len(self.y_label)
            ticks = np.linspace(0, nrows - 1, L).astype(int)
            for i, lbl in enumerate(self.y_label):
                row_idx = ticks[i]
                rr = offset_y + row_idx * cell_h
                start_col = max(0, y_label_width - len(lbl))
                for j, ch in enumerate(lbl):
                    col = start_col + j
                    if 0 <= rr < total_height and 0 <= col < columns:
                        screen[rr][col] = ch

        # draw x labels vertically under heatmap (one label per data column tick)
        if self.x_label:
            L = len(self.x_label)
            ticks = np.linspace(0, ncols - 1, L).astype(int)
            for i, lbl in enumerate(self.x_label):
                col_idx = ticks[i]
                # center label column within the cell
                cc = offset_x + col_idx * cell_w + (cell_w // 2)
                for k, ch in enumerate(lbl):
                    rr = offset_y + required_rows + k
                    if 0 <= rr < total_height and 0 <= cc < columns:
                        screen[rr][cc] = ch

        # draw colorbar if requested (right side, after used heatmap columns + gap)
        if self.colorbar:
            cb_x = offset_x + required_cols + self.gap
            for r in range(required_rows):
                tr = offset_y + r
                norm = 1.0 - (r / max(1, required_rows - 1))
                idx = int(round(norm * (cmap_len - 1)))
                color = cmap_list[idx]
                for b in range(cb_bar_w):
                    col = cb_x + b
                    if 0 <= tr < total_height and 0 <= col < columns:
                        screen[tr][col] = color + "█" + Color.RESET
            # ticks values (5 ticks)
            ticks_pos = np.linspace(0, required_rows - 1, 5).astype(int)
            for j, tr_rel in enumerate(ticks_pos):
                tr = offset_y + tr_rel
                norm = 1.0 - (tr_rel / max(1, required_rows - 1))
                val = dmin + norm * (dmax - dmin)
                s = f"{val:.3g}"
                col_start = cb_x + cb_bar_w + 1
                for k, ch in enumerate(s):
                    col = col_start + k
                    if 0 <= tr < total_height and 0 <= col < columns:
                        screen[tr][col] = ch

        # compose and print (no extra bottom padding)
        lines = [''.join(row) for row in screen]

        # center title relative to heatmap area (offset_x .. offset_x+required_cols)
        if self.title:
            title_len = len(self.title)
            heatmap_left = offset_x
            heatmap_width = required_cols
            if title_len >= heatmap_width:
                left_pad = heatmap_left
            else:
                left_pad = heatmap_left + (heatmap_width - title_len) // 2
            header = Color.RED + (" " * max(0, left_pad)) + self.title + Color.RESET + "\n"
        else:
            header = ""

        print(header + "\n".join(lines))