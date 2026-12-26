from tkinter import *


class PreviewPanel:
    """Creates the preview canvas and its mouse bindings."""

    def __init__(self, app):
        self.app = app
        self._build()

    def _build(self):
        app    = self.app
        master = app.master

        lbframe = Frame(master)
        app.PreviewCanvas_frame = lbframe
        app.PreviewCanvas = Canvas(lbframe, width=app.w - (220 + 20), height=app.h - 200, background="grey75")
        app.PreviewCanvas.pack(side=LEFT, fill=BOTH, expand=1)
        app.PreviewCanvas_frame.place(x=230, y=10)

        app.PreviewCanvas.tag_bind('LaserTag', "<1>",               app.mousePanStart)
        app.PreviewCanvas.tag_bind('LaserTag', "<B1-Motion>",       app.mousePan)
        app.PreviewCanvas.tag_bind('LaserTag', "<ButtonRelease-1>", app.mousePanStop)

        app.PreviewCanvas.tag_bind('LaserDot', "<3>",               app.right_mousePanStart)
        app.PreviewCanvas.tag_bind('LaserDot', "<B3-Motion>",       app.right_mousePan)
        app.PreviewCanvas.tag_bind('LaserDot', "<ButtonRelease-3>", app.right_mousePanStop)

        app.PreviewCanvas.tag_bind('RefPoint', "<1>",               app.refpoint_left_click)
        app.PreviewCanvas.tag_bind('RefPoint', "<3>",               app.refpoint_right_click)

        app.PreviewCanvas.bind("<Button-1>", app.on_canvas_pick_point)
        app.PreviewCanvas.bind("<Button-3>", app.cancel_pick_point)
