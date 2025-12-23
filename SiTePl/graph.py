import numpy as np
from .tools import get_terminal_size, reduce_equidistant_2d
from .Color import Color
from .Dataset import Dataset


class Graph:
    def __init__(self, title=""):
        self.title = title

        self.datasets = []

        # Constructor

    def title(self, title):
        self.title = title
    

    def plot(self, x, y, marker="+", up_marker="|",color=Color.RESET, label="", type="curve"):
        self.datasets.append(Dataset(x, y, marker, up_marker, color, label, type))


    def show(self):
        """
        first 3 columns for numbers
        first rows for title
        last line for numbers        
        """
        # might support multiple lines one day, though it shouldn't be too hard
        rows, columns = get_terminal_size()
        # print(rows, columns)
        # graph_window = (rows-2-1, columns-3)
        graph_window = (rows-3, columns)
        # ^takes one line for the title, one is input, take another line for the numbers

        plot_screen = [[" " for i in range(graph_window[1])] for _ in range(graph_window[0])]


        # dynamic max/min size to respect scale inside graph
        # compute global min/max from dataset heights (y for curves, x for histograms)
        graph_min = None
        graph_max = None
        for dataset in self.datasets:
            if dataset.type == "curve":
                vals = dataset.y
            elif dataset.type == "histogram":
                vals = dataset.x
            else:
                continue
            if graph_min is None:
                graph_min = min(vals)
                graph_max = max(vals)
            else:
                graph_min = min(graph_min, min(vals))
                graph_max = max(graph_max, max(vals))

        if graph_min is None or graph_max is None:
            print("No datasets to plot")
            return

        value_range = graph_max - graph_min
        if value_range == 0:
            value_range = 1.0  # avoid division by zero; flat line will be centered at 0

        for dataset in self.datasets:
            # dataset = self.datasets[0]



            if dataset.type == "curve":
                # reduce curve, be careful of aliasing
                rx, ry = reduce_equidistant_2d(dataset.x, dataset.y, graph_window[1])



            elif dataset.type == "histogram":
                # y are bin edges. Not idiomatic ik
                # x_step = (dataset.y[-1]-dataset.y[0])/graph_window[0]
                rx = np.linspace(dataset.y[0], dataset.y[-1], graph_window[1])

                ry = []
                edge_index = 1
                for x in rx:
                    if edge_index < len(dataset.y) and x>dataset.y[edge_index]:
                        edge_index += 1

                    ry.append(dataset.x[edge_index-1])

                
            else:
                print(f'Invalid type, expected curve or histogram, got {dataset.type}')
                continue



            # in rx we have the step taken, average the thing and put | somewhere idk
            # the xlist used is a bunch of integers of the length of the window
            disp_x = [i for i in range(len(rx))]

            # need to scale ry to get the pixel on which to plot it
            # normalize into [0, graph_window[0]-1]
            foo = [ (v - graph_min) / value_range * (graph_window[0]-1) for v in ry ]
            disp_y = [ int(np.round(i)) for i in foo ]
            # clamp to valid pixel rows (0 .. graph_window[0]-1)
            disp_y = [ max(0, min(graph_window[0]-1, yv)) for yv in disp_y ]



            for i in range(len(rx)):
                row = graph_window[0]-1 - disp_y[i]  # flip vertically
                if 0 <= row < graph_window[0] and 0 <= disp_x[i] < graph_window[1]:
                    plot_screen[row][disp_x[i]] = dataset.color + dataset.marker + dataset.color

                # draw vertical connector between adjacent points (clamped)
                try:
                    a = disp_y[i]
                    b = disp_y[i+1]
                    start = min(a, b)
                    end = max(a, b)
                    for j in range(start+1, end):
                        rowj = graph_window[0]-1 - j
                        if 0 <= rowj < graph_window[0] and 0 <= disp_x[i] < graph_window[1]:
                            plot_screen[rowj][disp_x[i]] = dataset.color + dataset.up_marker + dataset.color
                except IndexError:
                    pass


        # combines the screen
        lines = [''.join(row) for row in plot_screen]
        result = '\n'.join(lines)

        # adds the title
        padding = int(np.floor((columns - len(self.title)) /2)) * " "
        result = Color.RED + padding + self.title + padding + Color.RESET + "\n"+ result

        # adds start and end x values
        s_string = str(rx[0])
        e_string = str(rx[-1])
        padding = " " * (columns-(len(s_string) + len(e_string)))
        result = result + "\n" + s_string + padding + e_string


        print(result)