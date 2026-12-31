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
        app.Reng_Button       = Button(master, text="Raster Engrave", command=app.Raster_Eng, bg='#aaaaaa')
        app.Reng_Button_Plus  = Button(master, text="+", command=app.Raster_Eng_Plus)
        app.Reng_Button_Minus = Button(master, text="-", command=app.Raster_Eng_Minus)
        app.Veng_Button       = Button(master, text="Vector Engrave", command=app.Vector_Eng, bg='#c2c8ff')
        app.Veng_Button_Plus  = Button(master, text="+", command=app.Vector_Eng_Plus)
        app.Veng_Button_Minus = Button(master, text="-", command=app.Vector_Eng_Minus)
        app.Vcut_Button       = Button(master, text="Vector Cut",     command=app.Vector_Cut, bg='#ffc6c2')
        app.Vcut_Button_Plus  = Button(master, text="+", command=app.Vector_Cut_Plus)
        app.Vcut_Button_Minus = Button(master, text="-", command=app.Vector_Cut_Minus)
        app.Grun_Button       = Button(master, text="Run G-Code",     command=app.Gcode_Cut)
        app.Frame_Button      = Button(master, text="Frame",          command=app.Move_Frame, bg='#fcba03')
        app.PickPoint_Button  = Button(master, text="Pick Point",     command=app.Toggle_Pick_Point, bg='#d4f0c0')

        app.Reng_Veng_Button      = Button(master, text="Raster and\nVector Engrave",       command=app.Raster_Vector_Eng)
        app.Veng_Vcut_Button      = Button(master, text="Vector Engrave\nand Cut",           command=app.Vector_Eng_Cut)
        app.Reng_Veng_Vcut_Button = Button(master, text="Raster Engrave\nVector Engrave\nand\nVector Cut", command=app.Raster_Vector_Cut)

        app.Label_Position_Control = Label(master, text="Position Controls:", anchor=W)

        app.Initialize_Button = Button(master, text="Initialize Laser Cutter", command=app.Initialize_Laser, bg='#ffffff')
        app.Open_Button       = Button(master, text="Open\nDesign File",        command=app.menu_File_Open_Design, bg='#bede95')
        app.Reload_Button     = Button(master, text="Reload\nDesign File",      command=app.menu_Reload_Design, bg='#dade95')
        app.Home_Button       = Button(master, text="Home",                     command=app.Home, bg='#a895de')
        app.UnLock_Button     = Button(master, text="Unlock Rail",              command=app.Unlock, bg='#de95a7')
        app.Stop_Button       = Button(master, text="Pause/Stop",               command=app.Stop)

        # Directional / corner / turbo toolbar buttons with images
        try:
            app.left_image  = PhotoImage(data=K40_Whisperer_Images.left_B64,  format='gif')
            app.right_image = PhotoImage(data=K40_Whisperer_Images.right_B64, format='gif')
            app.up_image    = PhotoImage(data=K40_Whisperer_Images.up_B64,    format='gif')
            app.down_image  = PhotoImage(data=K40_Whisperer_Images.down_B64,  format='gif')

            app.fastplot_on_image  = PhotoImage(data=K40_Whisperer_Images.fp_on_B64,    format='gif')
            app.fastplot_off_image = PhotoImage(data=K40_Whisperer_Images.fp_off_B64,   format='gif')
            app.cfg_load_image     = PhotoImage(data=K40_Whisperer_Images.cfg_load_B64, format='gif')
            app.cfg_save_image     = PhotoImage(data=K40_Whisperer_Images.cfg_save_B64, format='gif')
            app.fs_image           = PhotoImage(data=K40_Whisperer_Images.fs_B64,       format='gif')
            app.adv_image          = PhotoImage(data=K40_Whisperer_Images.adv_B64,      format='gif')
            app.xy_image           = PhotoImage(data=K40_Whisperer_Images.xy_B64,       format='gif')
            app.xyr_image          = PhotoImage(data=K40_Whisperer_Images.xyr_B64,      format='gif')
            app.check_on_image     = PhotoImage(data=K40_Whisperer_Images.check_on_B64, format='gif')
            app.check_off_image    = PhotoImage(data=K40_Whisperer_Images.check_off_B64,format='gif')

            app.Right_Button       = Button(master, image=app.right_image, command=app.Move_Right,     bg='#efffba')
            app.Right_Button_10    = Button(master, image=app.right_image, text="(x2)", compound=TOP,  command=app.Move_Right_10,  bg='#ffe9ba')
            app.Right_Button_100   = Button(master, image=app.right_image, text="(x5)", compound=TOP,  command=app.Move_Right_100, bg='#ffbaba')
            app.Right_Button_100_2 = Button(master, image=app.right_image, text="(x5)", compound=TOP,  command=app.Move_Right_100, bg='#ffbaba')
            app.Left_Button        = Button(master, image=app.left_image,  command=app.Move_Left,      bg='#efffba')
            app.Left_Button_10     = Button(master, image=app.left_image,  text="(x2)", compound=TOP,  command=app.Move_Left_10,   bg='#ffe9ba')
            app.Left_Button_100    = Button(master, image=app.left_image,  text="(x5)", compound=TOP,  command=app.Move_Left_100,  bg='#ffbaba')
            app.Left_Button_100_2  = Button(master, image=app.left_image,  text="(x5)", compound=TOP,  command=app.Move_Left_100,  bg='#ffbaba')
            app.Up_Button          = Button(master, image=app.up_image,    command=app.Move_Up,        bg='#efffba')
            app.Up_Button_10       = Button(master, image=app.up_image,    text=" (x2)", compound=LEFT, command=app.Move_Up_10,    bg='#ffe9ba')
            app.Up_Button_100      = Button(master, image=app.up_image,    text=" (x5)", compound=LEFT, command=app.Move_Up_100,   bg='#ffbaba')
            app.Up_Button_100_2    = Button(master, image=app.up_image,    text=" (x5)", compound=LEFT, command=app.Move_Up_100,   bg='#ffbaba')
            app.Down_Button        = Button(master, image=app.down_image,  command=app.Move_Down,      bg='#efffba')
            app.Down_Button_10     = Button(master, image=app.down_image,  text=" (x2)", compound=LEFT, command=app.Move_Down_10,  bg='#ffe9ba')
            app.Down_Button_100    = Button(master, image=app.down_image,  text=" (x5)", compound=LEFT, command=app.Move_Down_100, bg='#ffbaba')
            app.Down_Button_100_2  = Button(master, image=app.down_image,  text=" (x5)", compound=LEFT, command=app.Move_Down_100, bg='#ffbaba')

            app.UL_image = PhotoImage(data=K40_Whisperer_Images.UL_B64, format='gif')
            app.UR_image = PhotoImage(data=K40_Whisperer_Images.UR_B64, format='gif')
            app.LR_image = PhotoImage(data=K40_Whisperer_Images.LR_B64, format='gif')
            app.LL_image = PhotoImage(data=K40_Whisperer_Images.LL_B64, format='gif')
            app.CC_image = PhotoImage(data=K40_Whisperer_Images.CC_B64, format='gif')
            app.TC_image = PhotoImage(data=K40_Whisperer_Images.TC_B64, format='gif')
            app.BC_image = PhotoImage(data=K40_Whisperer_Images.BC_B64, format='gif')
            app.ML_image = PhotoImage(data=K40_Whisperer_Images.ML_B64, format='gif')
            app.MR_image = PhotoImage(data=K40_Whisperer_Images.MR_B64, format='gif')

            app.UL_Button = Button(master, image=app.UL_image, command=app.Move_UL, bg='#bad7ff')
            app.UR_Button = Button(master, image=app.UR_image, command=app.Move_UR, bg='#bad7ff')
            app.LR_Button = Button(master, image=app.LR_image, command=app.Move_LR, bg='#bad7ff')
            app.LL_Button = Button(master, image=app.LL_image, command=app.Move_LL, bg='#bad7ff')
            app.CC_Button = Button(master, image=app.CC_image, command=app.Move_CC, bg='#bad7ff')
            app.TC_Button = Button(master, image=app.TC_image, command=app.Move_TC, bg='#bad7ff')
            app.BC_Button = Button(master, image=app.BC_image, command=app.Move_BC, bg='#bad7ff')
            app.ML_Button = Button(master, image=app.ML_image, command=app.Move_ML, bg='#bad7ff')
            app.MR_Button = Button(master, image=app.MR_image, command=app.Move_MR, bg='#bad7ff')

            app.FastPlot_Button     = Button(master, image=app.fastplot_off_image, command=app.Toggle_FastPlot)
            app.AdvancedShow_Button = Button(master, image=app.adv_image,          command=app.Toggle_Advanced)
            app.Remember_Button     = Button(master, image=app.xy_image,           command=app.Remember_Position)
            app.Restore_Button      = Button(master, image=app.xyr_image,          command=app.Restore_head_position, state="disabled")
            app.Fullscreen_Button   = Button(master, image=app.fs_image,           command=app.Toggle_Fullscreen)
            app.SaveLoad_Button     = Button(master, image=app.cfg_load_image,     command=app.SaveLoad_Toggle)
        except:
            app.Right_Button       = Button(master, text=">",    command=app.Move_Right)
            app.Right_Button_10    = Button(master, text=">x2",  command=app.Move_Right_10)
            app.Right_Button_100   = Button(master, text=">x5",  command=app.Move_Right_100)
            app.Right_Button_100_2 = Button(master, text=">x5",  command=app.Move_Right_100)
            app.Left_Button        = Button(master, text="<",    command=app.Move_Left)
            app.Left_Button_10     = Button(master, text="<x2",  command=app.Move_Left_10)
            app.Left_Button_100    = Button(master, text="<x5",  command=app.Move_Left_100)
            app.Left_Button_100_2  = Button(master, text="<x5",  command=app.Move_Left_100)
            app.Up_Button          = Button(master, text="^",    command=app.Move_Up)
            app.Up_Button_10       = Button(master, text="^x2",  command=app.Move_Up_10)
            app.Up_Button_100      = Button(master, text="^x5",  command=app.Move_Up_100)
            app.Up_Button_100_2    = Button(master, text="^x5",  command=app.Move_Up_100)
            app.Down_Button        = Button(master, text="v",    command=app.Move_Down)
            app.Down_Button_10     = Button(master, text="vx2",  command=app.Move_Down_10)
            app.Down_Button_100    = Button(master, text="vx5",  command=app.Move_Down_100)
            app.Down_Button_100_2  = Button(master, text="vx5",  command=app.Move_Down_100)

            app.UL_Button = Button(master, text=" ",  command=app.Move_UL)
            app.UR_Button = Button(master, text=" ",  command=app.Move_UR)
            app.LR_Button = Button(master, text=" ",  command=app.Move_LR)
            app.LL_Button = Button(master, text=" ",  command=app.Move_LL)
            app.CC_Button = Button(master, text=" ",  command=app.Move_CC)
            app.TC_Button = Button(master, text="TC", command=app.Move_TC)
            app.BC_Button = Button(master, text="BC", command=app.Move_BC)
            app.ML_Button = Button(master, text="ML", command=app.Move_ML)
            app.MR_Button = Button(master, text="MR", command=app.Move_MR)

            app.FastPlot_Button     = Button(master, text="FP",  command=app.Toggle_FastPlot)
            app.AdvancedShow_Button = Button(master, text="ADV", command=app.Toggle_Advanced)
            app.Remember_Button     = Button(master, text="XY",  command=app.Remember_Position)
            app.Restore_Button      = Button(master, text="XYR", command=app.Restore_head_position, state="disabled")
            app.Fullscreen_Button   = Button(master, text="FS",  command=app.Toggle_Fullscreen)
            app.SaveLoad_Button     = Button(master, text="L/S", command=app.SaveLoad_Toggle)

        trace_variable(app.fastPlot, app.Update_FastPlot)

        app.SaveSlot_Button1 = Button(master, text="1", command=lambda: app.SaveLoad_Slot("1"))
        app.SaveSlot_Button2 = Button(master, text="2", command=lambda: app.SaveLoad_Slot("2"))
        app.SaveSlot_Button3 = Button(master, text="3", command=lambda: app.SaveLoad_Slot("3"))
        app.SaveSlot_Button4 = Button(master, text="4", command=lambda: app.SaveLoad_Slot("4"))
        app.SaveSlot_Button5 = Button(master, text="5", command=lambda: app.SaveLoad_Slot("5"))
        app.SaveSlot_ButtonD = Button(master, text="D", command=lambda: app.SaveLoad_Slot("D"))

        # Jog step
        app.Label_Step   = Label(master, text="Jog Step", anchor=CENTER)
        app.Label_Step_u = Label(master, textvariable=app.units, anchor=W)
        app.Entry_Step   = Entry(master, width="15")
        app.Entry_Step.configure(textvariable=app.jog_step, justify='center')
        trace_variable(app.jog_step, app.Entry_Step_Callback)
        app.Step_Button_Plus  = Button(master, text="+", command=app.Step_Plus)
        app.Step_Button_Minus = Button(master, text="-", command=app.Step_Minus)

        # GoTo controls
        app.GoTo_Button = Button(master, text="Move To", command=app.GoTo, bg='#87fff5')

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
