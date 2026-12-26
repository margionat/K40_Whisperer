from tkinter import *
from ui.utils import trace_variable


class AdvancedPanel:
    """Creates and owns all widgets for the Advanced Settings column."""

    def __init__(self, app):
        self.app = app
        self._build()

    def _make_checkbutton(self, master, variable):
        if hasattr(self.app, "check_off_image") and hasattr(self.app, "check_on_image"):
            cb = Checkbutton(
                master,
                text=" ",
                image=self.app.check_off_image,
                selectimage=self.app.check_on_image,
                indicatoron=False,
                anchor=CENTER,
            )
        else:
            cb = Checkbutton(master, text=" ", anchor=W)
        cb.configure(variable=variable)
        return cb

    def _build(self):
        app    = self.app
        master = app.master

        app.separator_vert        = Frame(master, height=2, bd=1, relief=SUNKEN)
        app.Label_Advanced_column = Label(master, text="Advanced Settings", anchor=CENTER)
        app.separator_adv         = Frame(master, height=2, bd=1, relief=SUNKEN)

        app.Label_Halftone_adv       = Label(master, text="Halftone (Dither)")
        app.Checkbutton_Halftone_adv = self._make_checkbutton(master, app.halftone)
        trace_variable(app.halftone, app.View_Refresh_and_Reset_RasterPath)

        app.Label_Negate_adv       = Label(master, text="Invert Raster Color")
        app.Checkbutton_Negate_adv = self._make_checkbutton(master, app.negate)
        trace_variable(app.negate, app.View_Refresh_and_Reset_RasterPath)

        app.separator_adv2 = Frame(master, height=2, bd=1, relief=SUNKEN)

        app.Label_Mirror_adv       = Label(master, text="Mirror Design")
        app.Checkbutton_Mirror_adv = self._make_checkbutton(master, app.mirror)
        trace_variable(app.mirror, app.View_Refresh_and_Reset_RasterPath)

        app.Label_Rotate_adv       = Label(master, text="Rotate Design")
        app.Checkbutton_Rotate_adv = self._make_checkbutton(master, app.rotate)
        trace_variable(app.rotate, app.View_Refresh_and_Reset_RasterPath)

        app.separator_adv3 = Frame(master, height=2, bd=1, relief=SUNKEN)

        app.Label_inputCSYS_adv       = Label(master, text="Use Input CSYS")
        app.Checkbutton_inputCSYS_adv = self._make_checkbutton(master, app.inputCSYS)
        trace_variable(app.inputCSYS, app.menu_View_inputCSYS_Refresh_Callback)

        app.Label_Inside_First_adv       = Label(master, text="Cut Inside First")
        app.Checkbutton_Inside_First_adv = self._make_checkbutton(master, app.inside_first)
        trace_variable(app.inside_first, app.menu_Inside_First_Callback)

        app.Label_Rotary_Enable_adv       = Label(master, text="Use Rotary Settings")
        app.Checkbutton_Rotary_Enable_adv = self._make_checkbutton(master, app.rotary)
        trace_variable(app.rotary, app.Reset_RasterPath_and_Update_Time)

        app.separator_comb = Frame(master, height=2, bd=1, relief=SUNKEN)

        app.Label_Comb_Engrave_adv       = Label(master, text="Group Engrave Tasks")
        app.Checkbutton_Comb_Engrave_adv = self._make_checkbutton(master, app.comb_engrave)
        trace_variable(app.comb_engrave, app.menu_View_Refresh_Callback)

        app.Label_Comb_Vector_adv       = Label(master, text="Group Vector Tasks")
        app.Checkbutton_Comb_Vector_adv = self._make_checkbutton(master, app.comb_vector)
        trace_variable(app.comb_vector, app.menu_View_Refresh_Callback)

        app.separator_segment = Frame(master, height=2, bd=1, relief=SUNKEN)

        app.Label_Segment_Raster_adv       = Label(master, text="Segment Raster Regions")
        app.Checkbutton_Segment_Raster_adv = self._make_checkbutton(master, app.segment_raster)
        trace_variable(app.segment_raster, app.View_Refresh_and_Reset_RasterPath)

        app.Label_Reng_passes  = Label(master, text="Passes")
        app.Entry_Reng_passes  = Entry(master, width="15")
        app.Entry_Reng_passes.configure(textvariable=app.Reng_passes, justify='center', fg="black")
        trace_variable(app.Reng_passes, app.Entry_Reng_passes_Callback)
        app.Reng_Passes_Button_Plus  = Button(master, text="+", command=app.Reng_Passes_Plus)
        app.Reng_Passes_Button_Minus = Button(master, text="-", command=app.Reng_Passes_Minus)
        app.NormalColor = app.Entry_Reng_passes.cget('bg')

        app.Label_Veng_passes  = Label(master, text="Passes")
        app.Entry_Veng_passes  = Entry(master, width="15")
        app.Entry_Veng_passes.configure(textvariable=app.Veng_passes, justify='center', fg="blue")
        trace_variable(app.Veng_passes, app.Entry_Veng_passes_Callback)
        app.Veng_Passes_Button_Plus  = Button(master, text="+", command=app.Veng_Passes_Plus)
        app.Veng_Passes_Button_Minus = Button(master, text="-", command=app.Veng_Passes_Minus)
        app.NormalColor = app.Entry_Veng_passes.cget('bg')

        app.Label_Vcut_passes  = Label(master, text="Passes")
        app.Entry_Vcut_passes  = Entry(master, width="15")
        app.Entry_Vcut_passes.configure(textvariable=app.Vcut_passes, justify='center', fg="red")
        trace_variable(app.Vcut_passes, app.Entry_Vcut_passes_Callback)
        app.Vcut_Passes_Button_Plus  = Button(master, text="+", command=app.Vcut_Passes_Plus)
        app.Vcut_Passes_Button_Minus = Button(master, text="-", command=app.Vcut_Passes_Minus)
        app.NormalColor = app.Entry_Vcut_passes.cget('bg')

        app.Label_Gcde_passes  = Label(master, text="G-Code Passes")
        app.Entry_Gcde_passes  = Entry(master, width="15")
        app.Entry_Gcde_passes.configure(textvariable=app.Gcde_passes, justify='center', fg="black")
        trace_variable(app.Gcde_passes, app.Entry_Gcde_passes_Callback)
        app.NormalColor = app.Entry_Gcde_passes.cget('bg')

        app.Hide_Adv_Button = Button(master, text="Hide Advanced", command=app.Hide_Advanced, bg='#cccccc')
