from tkinter import *
from ui.utils import trace_variable
from embedded_images import K40_Whisperer_Images


class LeftPanel:
    """Creates and owns all widgets for the Left (controls) column."""

    def __init__(self, app):
        self.app = app
        self._build()

    def _build(self):
        app    = self.app
        master = app.master

        app.separator1 = Frame(master, height=2, bd=1, relief=SUNKEN)
        app.separator2 = Frame(master, height=2, bd=1, relief=SUNKEN)
        app.separator3 = Frame(master, height=2, bd=1, relief=SUNKEN)
        app.separator4 = Frame(master, height=2, bd=1, relief=SUNKEN)

        # Speed entries
        app.Label_Reng_feed_u = Label(master, textvariable=app.funits, anchor=W)
        app.Entry_Reng_feed   = Entry(master, width="15")
        app.Entry_Reng_feed.configure(textvariable=app.Reng_feed, justify='center', fg="black")
        trace_variable(app.Reng_feed, app.Entry_Reng_feed_Callback)
        app.NormalColor = app.Entry_Reng_feed.cget('bg')

        app.Label_Veng_feed_u = Label(master, textvariable=app.funits, anchor=W)
        app.Entry_Veng_feed   = Entry(master, width="15")
        app.Entry_Veng_feed.configure(textvariable=app.Veng_feed, justify='center', fg="blue")
        trace_variable(app.Veng_feed, app.Entry_Veng_feed_Callback)
        app.NormalColor = app.Entry_Veng_feed.cget('bg')

        app.Label_Vcut_feed_u = Label(master, textvariable=app.funits, anchor=W)
        app.Entry_Vcut_feed   = Entry(master, width="15")
        app.Entry_Vcut_feed.configure(textvariable=app.Vcut_feed, justify='center', fg="red")
        trace_variable(app.Vcut_feed, app.Entry_Vcut_feed_Callback)
        app.NormalColor = app.Entry_Vcut_feed.cget('bg')

        # Power header labels
        app.Label_feed_u   = Label(master, textvariable=app.funits_label, anchor=CENTER)
        app.Label_power_u  = Label(text="Power\nFraction", anchor=CENTER)
        app.Label_time_u   = Label(text="Time\nmSec", anchor=CENTER)
        app.Label_power2_u = Label(text="Power\nFraction", anchor=CENTER)

        # Power entries
        app.Entry_Reng_power = Entry(master, width="15")
        app.Entry_Reng_power.configure(textvariable=app.Reng_power, justify='center', fg="black")
        trace_variable(app.Reng_power, app.Entry_Reng_power_Callback)
        app.NormalColor = app.Entry_Reng_power.cget('bg')

        app.Entry_Veng_power = Entry(master, width="15")
        app.Entry_Veng_power.configure(textvariable=app.Veng_power, justify='center', fg="blue")
        trace_variable(app.Veng_power, app.Entry_Veng_power_Callback)
        app.NormalColor = app.Entry_Veng_power.cget('bg')

        app.Entry_Vcut_power = Entry(master, width="15")
        app.Entry_Vcut_power.configure(textvariable=app.Vcut_power, justify='center', fg="red")
        trace_variable(app.Vcut_power, app.Entry_Vcut_power_Callback)
        app.NormalColor = app.Entry_Vcut_power.cget('bg')

        app.Entry_Gcode_power = Entry(master, width="15")
        app.Entry_Gcode_power.configure(textvariable=app.Gcode_power, justify='center', fg="red")
        trace_variable(app.Gcode_power, app.Entry_Gcode_power_Callback)
        app.NormalColor = app.Entry_Gcode_power.cget('bg')

        # Test Fire
        app.Test_Button       = Button(master, text="Test Fire Laser", command=app.Test_Fire)
        app.Label_Test_time_u = Label(master, text="ms", anchor=W)
        app.Entry_Test_time   = Entry(master, width="15")
        app.Entry_Test_time.configure(textvariable=app.test_time, justify='center', fg="black")
        trace_variable(app.test_time, app.Entry_Test_time_Callback)
        app.NormalColor = app.Entry_Test_time.cget('bg')

        app.Entry_Test_power   = Entry(master, width="15")
        app.Label_Test_power_u = Label(master, text="%", anchor=W)
        app.Entry_Test_power.configure(textvariable=app.test_power, justify='center', fg="black")
        trace_variable(app.test_power, app.Entry_Test_power_Callback)
        app.NormalColor = app.Entry_Test_power.cget('bg')

        # Operation buttons
        app.Reng_Button = Button(master, text="Raster Engrave", command=app.Raster_Eng)
        app.Veng_Button = Button(master, text="Vector Engrave", command=app.Vector_Eng)
        app.Vcut_Button = Button(master, text="Vector Cut",     command=app.Vector_Cut)
        app.Grun_Button = Button(master, text="Run G-Code",     command=app.Gcode_Cut)

        app.Reng_Veng_Button      = Button(master, text="Raster and\nVector Engrave",       command=app.Raster_Vector_Eng)
        app.Veng_Vcut_Button      = Button(master, text="Vector Engrave\nand Cut",           command=app.Vector_Eng_Cut)
        app.Reng_Veng_Vcut_Button = Button(master, text="Raster Engrave\nVector Engrave\nand\nVector Cut", command=app.Raster_Vector_Cut)

        app.Label_Position_Control = Label(master, text="Position Controls:", anchor=W)

        app.Initialize_Button = Button(master, text="Initialize Laser Cutter", command=app.Initialize_Laser)
        app.Open_Button       = Button(master, text="Open\nDesign File",        command=app.menu_File_Open_Design)
        app.Reload_Button     = Button(master, text="Reload\nDesign File",      command=app.menu_Reload_Design)
        app.Home_Button       = Button(master, text="Home",                     command=app.Home)
        app.UnLock_Button     = Button(master, text="Unlock Rail",              command=app.Unlock)
        app.Stop_Button       = Button(master, text="Pause/Stop",               command=app.Stop)

        # Directional / corner buttons with images
        try:
            app.left_image  = PhotoImage(data=K40_Whisperer_Images.left_B64,  format='gif')
            app.right_image = PhotoImage(data=K40_Whisperer_Images.right_B64, format='gif')
            app.up_image    = PhotoImage(data=K40_Whisperer_Images.up_B64,    format='gif')
            app.down_image  = PhotoImage(data=K40_Whisperer_Images.down_B64,  format='gif')

            app.Right_Button = Button(master, image=app.right_image, command=app.Move_Right)
            app.Left_Button  = Button(master, image=app.left_image,  command=app.Move_Left)
            app.Up_Button    = Button(master, image=app.up_image,    command=app.Move_Up)
            app.Down_Button  = Button(master, image=app.down_image,  command=app.Move_Down)

            app.UL_image = PhotoImage(data=K40_Whisperer_Images.UL_B64, format='gif')
            app.UR_image = PhotoImage(data=K40_Whisperer_Images.UR_B64, format='gif')
            app.LR_image = PhotoImage(data=K40_Whisperer_Images.LR_B64, format='gif')
            app.LL_image = PhotoImage(data=K40_Whisperer_Images.LL_B64, format='gif')
            app.CC_image = PhotoImage(data=K40_Whisperer_Images.CC_B64, format='gif')

            app.UL_Button = Button(master, image=app.UL_image, command=app.Move_UL)
            app.UR_Button = Button(master, image=app.UR_image, command=app.Move_UR)
            app.LR_Button = Button(master, image=app.LR_image, command=app.Move_LR)
            app.LL_Button = Button(master, image=app.LL_image, command=app.Move_LL)
            app.CC_Button = Button(master, image=app.CC_image, command=app.Move_CC)
        except:
            app.Right_Button = Button(master, text=">", command=app.Move_Right)
            app.Left_Button  = Button(master, text="<", command=app.Move_Left)
            app.Up_Button    = Button(master, text="^", command=app.Move_Up)
            app.Down_Button  = Button(master, text="v", command=app.Move_Down)

            app.UL_Button = Button(master, text=" ", command=app.Move_UL)
            app.UR_Button = Button(master, text=" ", command=app.Move_UR)
            app.LR_Button = Button(master, text=" ", command=app.Move_LR)
            app.LL_Button = Button(master, text=" ", command=app.Move_LL)
            app.CC_Button = Button(master, text=" ", command=app.Move_CC)

        # Jog step
        app.Label_Step   = Label(master, text="Jog Step", anchor=CENTER)
        app.Label_Step_u = Label(master, textvariable=app.units, anchor=W)
        app.Entry_Step   = Entry(master, width="15")
        app.Entry_Step.configure(textvariable=app.jog_step, justify='center')
        trace_variable(app.jog_step, app.Entry_Step_Callback)

        # GoTo controls
        app.GoTo_Button = Button(master, text="Move To", command=app.GoTo)

        app.Entry_GoToX = Entry(master, width="15", justify='center')
        app.Entry_GoToX.configure(textvariable=app.gotoX)
        trace_variable(app.gotoX, app.Entry_GoToX_Callback)

        app.Entry_GoToY = Entry(master, width="15", justify='center')
        app.Entry_GoToY.configure(textvariable=app.gotoY)
        trace_variable(app.gotoY, app.Entry_GoToY_Callback)

        app.Label_GoToX = Label(master, text="X", anchor=CENTER)
        app.Label_GoToY = Label(master, text="Y", anchor=CENTER)

        # DXF layer visibility panel (populated dynamically by _rebuild_layers_panel)
        app.layers_panel_frame = LabelFrame(master, text="Layers", relief=GROOVE, bd=1)

        # Simulation controls
        app.Simulate_Button = Button(master, text="Simulate", command=app.Simulate_Engrave)
        app.Sim_Speed_Scale = Scale(master, from_=10, to=5000, orient=HORIZONTAL,
                                    resolution=10, showvalue=False)
        app.Sim_Speed_Scale.set(500)
