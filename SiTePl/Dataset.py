class Dataset:
    def __init__(self, x, y, marker, up_marker, color, label, type="curve", params={}):
        """
        if curve type, x,y coordinates.

        if histogram type, x=bins, y=bin edges
        
        
        """
        self.x = x
        self.y = y
        self.marker = marker
        self.up_marker = up_marker
        self.color = color
        self.label = label
        self.type = type
        self.params = params