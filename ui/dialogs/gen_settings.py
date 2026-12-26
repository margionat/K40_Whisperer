from tkinter import *
from ui.utils import trace_variable


def open(app):
    gen_width = 560
    gen_settings = Toplevel(width=gen_width, height=700)
    gen_settings.grab_set()
    gen_settings.focus_set()
    gen_settings.resizable(0, 0)
    gen_settings.title('General Settings')
    gen_settings.iconname("General Settings")

    D_Yloc     = 6
    D_dY       = 26
    xd_label_L = 12
    w_label    = 150
    w_entry    = 40
    w_units    = 45
    xd_entry_L = xd_label_L + w_label + 10
    xd_units_L = xd_entry_L + w_entry + 5

    D_Yloc = D_Yloc + D_dY
    app.Label_Units = Label(gen_settings, text="Units")
    app.Label_Units.place(x=xd_label_L, y=D_Yloc, width=113, height=21)
    app.Radio_Units_IN = Radiobutton(gen_settings, text="inch", value="in",
                                     width="100", anchor=W)
    app.Radio_Units_IN.place(x=w_label + 22, y=D_Yloc, width=75, height=23)
    app.Radio_Units_IN.configure(variable=app.units, command=app.Entry_units_var_Callback)
    app.Radio_Units_MM = Radiobutton(gen_settings, text="mm", value="mm",
                                     width="100", anchor=W)
    app.Radio_Units_MM.place(x=w_label + 110, y=D_Yloc, width=75, height=23)
    app.Radio_Units_MM.configure(variable=app.units, command=app.Entry_units_var_Callback)

    D_Yloc = D_Yloc + D_dY
    app.Label_init_home = Label(gen_settings, text="Home Upon Initialize")
    app.Label_init_home.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Checkbutton_init_home = Checkbutton(gen_settings, text="", anchor=W)
    app.Checkbutton_init_home.place(x=xd_entry_L, y=D_Yloc, width=75, height=23)
    app.Checkbutton_init_home.configure(variable=app.init_home)

    D_Yloc = D_Yloc + D_dY
    app.Label_post_home = Label(gen_settings, text="After Job Finishes:")
    app.Label_post_home.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)

    Xoption_width = 120
    Xoption_col1  = xd_entry_L
    Xoption_col2  = xd_entry_L + Xoption_width
    Xoption_col3  = xd_entry_L + Xoption_width * 2

    app.Checkbutton_post_home = Checkbutton(gen_settings, text="Unlock Rail", anchor=W)
    app.Checkbutton_post_home.place(x=Xoption_col1, y=D_Yloc, width=Xoption_width, height=23)
    app.Checkbutton_post_home.configure(variable=app.post_home)

    app.Checkbutton_post_beep = Checkbutton(gen_settings, text="Beep", anchor=W)
    app.Checkbutton_post_beep.place(x=Xoption_col2, y=D_Yloc, width=Xoption_width, height=23)
    app.Checkbutton_post_beep.configure(variable=app.post_beep)

    D_Yloc = D_Yloc + D_dY
    app.Checkbutton_post_disp = Checkbutton(gen_settings, text="Popup Report", anchor=W)
    app.Checkbutton_post_disp.place(x=Xoption_col1, y=D_Yloc, width=Xoption_width, height=23)
    app.Checkbutton_post_disp.configure(variable=app.post_disp)

    app.Checkbutton_post_exec = Checkbutton(gen_settings, text="Run Batch File:", anchor=W,
                                            command=app.Set_Input_States_BATCH)
    app.Checkbutton_post_exec.place(x=Xoption_col2, y=D_Yloc, width=Xoption_width, height=23)
    app.Checkbutton_post_exec.configure(variable=app.post_exec)

    app.Entry_Batch_Path = Entry(gen_settings)
    app.Entry_Batch_Path.place(x=Xoption_col3, y=D_Yloc, width=Xoption_width, height=23)
    app.Entry_Batch_Path.configure(textvariable=app.batch_path)

    D_Yloc = D_Yloc + D_dY
    app.Label_Preprocess_CRC = Label(gen_settings, text="Preprocess CRC Data")
    app.Label_Preprocess_CRC.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Checkbutton_Preprocess_CRC = Checkbutton(gen_settings, text="", anchor=W)
    app.Checkbutton_Preprocess_CRC.place(x=xd_entry_L, y=D_Yloc, width=75, height=23)
    app.Checkbutton_Preprocess_CRC.configure(variable=app.pre_pr_crc)

    D_Yloc = D_Yloc + D_dY
    app.Label_Reduce_Memory = Label(gen_settings, text="Reduce Memory Use")
    app.Label_Reduce_Memory.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Checkbutton_Reduce_Memory = Checkbutton(gen_settings,
                                                text="(needed for large designs or low memory computers)",
                                                anchor=W)
    app.Checkbutton_Reduce_Memory.place(x=xd_entry_L, y=D_Yloc, width=350, height=23)
    app.Checkbutton_Reduce_Memory.configure(variable=app.reduced_mem)
    trace_variable(app.reduced_mem, app.Reduced_Memory_Callback)

    D_Yloc = D_Yloc + D_dY
    app.Label_Wait = Label(gen_settings, text="Wait for Laser to Finish")
    app.Label_Wait.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Checkbutton_Wait = Checkbutton(gen_settings,
                                       text="(after all data has been sent over USB)", anchor=W)
    app.Checkbutton_Wait.place(x=xd_entry_L, y=D_Yloc, width=350, height=23)
    app.Checkbutton_Wait.configure(variable=app.wait)

    D_Yloc = D_Yloc + D_dY * 1.25
    app.gen_separator1 = Frame(gen_settings, height=2, bd=1, relief=SUNKEN)
    app.gen_separator1.place(x=xd_label_L, y=D_Yloc, width=gen_width - 40, height=2)

    D_Yloc = D_Yloc + D_dY * .25
    app.Label_Inkscape_title = Label(gen_settings, text="Inkscape Options")
    app.Label_Inkscape_title.place(x=xd_label_L, y=D_Yloc, width=gen_width - 40, height=21)

    D_Yloc = D_Yloc + D_dY
    font_entry_width = 215
    app.Label_Inkscape_Path = Label(gen_settings, text="Inkscape Executable")
    app.Label_Inkscape_Path.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Entry_Inkscape_Path = Entry(gen_settings, width="15")
    app.Entry_Inkscape_Path.place(x=xd_entry_L, y=D_Yloc, width=font_entry_width, height=23)
    app.Entry_Inkscape_Path.configure(textvariable=app.inkscape_path)
    app.Entry_Inkscape_Path.bind('<FocusIn>', app.Inkscape_Path_Message)
    app.Inkscape_Path = Button(gen_settings, text="Find Inkscape")
    app.Inkscape_Path.place(x=xd_entry_L + font_entry_width + 10, y=D_Yloc, width=110, height=23)
    app.Inkscape_Path.bind("<ButtonRelease-1>", app.Inkscape_Path_Click)

    D_Yloc = D_Yloc + D_dY
    app.Label_Ink_Timeout = Label(gen_settings, text="Inkscape Timeout")
    app.Label_Ink_Timeout.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Label_Ink_Timeout_u = Label(gen_settings, text="minutes", anchor=W)
    app.Label_Ink_Timeout_u.place(x=xd_units_L, y=D_Yloc, width=w_units * 2, height=21)
    app.Entry_Ink_Timeout = Entry(gen_settings, width="15")
    app.Entry_Ink_Timeout.place(x=xd_entry_L, y=D_Yloc, width=w_entry, height=23)
    app.Entry_Ink_Timeout.configure(textvariable=app.ink_timeout)
    trace_variable(app.ink_timeout, app.Entry_Ink_Timeout_Callback)
    app.entry_set(app.Entry_Ink_Timeout, app.Entry_Ink_Timeout_Check(), 2)

    D_Yloc = D_Yloc + D_dY * 1.25
    app.gen_separator2 = Frame(gen_settings, height=2, bd=1, relief=SUNKEN)
    app.gen_separator2.place(x=xd_label_L, y=D_Yloc, width=gen_width - 40, height=2)

    D_Yloc = D_Yloc + D_dY * .25
    app.Label_Inkscape_title2 = Label(gen_settings, text="Laser-M3 Options")
    app.Label_Inkscape_title2.place(x=xd_label_L, y=D_Yloc, width=gen_width - 40, height=21)

    D_Yloc = D_Yloc + D_dY
    app.Labelshow_power = Label(gen_settings, text="Show Power Settings")
    app.Labelshow_power.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Checkbuttonshow_power = Checkbutton(gen_settings, text="", anchor=W)
    app.Checkbuttonshow_power.place(x=xd_entry_L, y=D_Yloc, width=75, height=23)
    app.Checkbuttonshow_power.configure(variable=app.show_power)
    trace_variable(app.show_power, app.menu_View_Refresh_Callback)

    D_Yloc = D_Yloc + D_dY
    app.Labelshow_test = Label(gen_settings, text="Show Test Fire Button")
    app.Labelshow_test.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Checkbuttonshow_test = Checkbutton(gen_settings, text="", anchor=W)
    app.Checkbuttonshow_test.place(x=xd_entry_L, y=D_Yloc, width=75, height=23)
    app.Checkbuttonshow_test.configure(variable=app.show_test)
    trace_variable(app.show_test, app.menu_View_Refresh_Callback)

    D_Yloc = D_Yloc + D_dY
    app.Label_Max_Power = Label(gen_settings, text="Maximum Power Setting")
    app.Label_Max_Power.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Label_Max_Power_u = Label(gen_settings,
                                  text="%   (Setting this too high may damage laser tube)", anchor=W)
    app.Label_Max_Power_u.place(x=xd_units_L, y=D_Yloc, width=325, height=21)
    app.Entry_Max_Power = Entry(gen_settings, width="15")
    app.Entry_Max_Power.place(x=xd_entry_L, y=D_Yloc, width=w_entry, height=23)
    app.Entry_Max_Power.configure(textvariable=app.max_power, justify='center')
    trace_variable(app.max_power, app.Entry_Max_Power_Callback)
    app.entry_set(app.Entry_Max_Power, app.Entry_Max_Power_Check(), 2)

    def update_gen_settings(input1=None, input2=None, input3=None):
        app.menu_View_Refresh_Callback()
        if app.board_name.get() == "LASER-M3":
            app.Labelshow_power.configure(state="normal")
            app.Checkbuttonshow_power.configure(state="normal")
            app.Labelshow_test.configure(state="normal")
            app.Checkbuttonshow_test.configure(state="normal")
            app.Label_Max_Power.configure(state="normal")
            app.Label_Max_Power_u.configure(state="normal")
            app.Entry_Max_Power.configure(state="normal")
        else:
            app.Labelshow_power.configure(state="disabled")
            app.Checkbuttonshow_power.configure(state="disabled")
            app.Labelshow_test.configure(state="disabled")
            app.Checkbuttonshow_test.configure(state="disabled")
            app.Label_Max_Power.configure(state="disabled")
            app.Label_Max_Power_u.configure(state="disabled")
            app.Entry_Max_Power.configure(state="disabled")

    update_gen_settings()

    D_Yloc = D_Yloc + D_dY * 1.25
    app.gen_separator3 = Frame(gen_settings, height=2, bd=1, relief=SUNKEN)
    app.gen_separator3.place(x=xd_label_L, y=D_Yloc, width=gen_width - 40, height=2)

    D_Yloc = D_Yloc + D_dY * .5
    app.Label_no_com = Label(gen_settings, text="Home in Upper Right")
    app.Label_no_com.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Checkbutton_no_com = Checkbutton(gen_settings, text="", anchor=W)
    app.Checkbutton_no_com.place(x=xd_entry_L, y=D_Yloc, width=75, height=23)
    app.Checkbutton_no_com.configure(variable=app.HomeUR)
    trace_variable(app.HomeUR, app.menu_View_Refresh_Callback)

    D_Yloc = D_Yloc + D_dY
    app.Label_Board_Name = Label(gen_settings, text="Board Name", anchor=CENTER)
    app.Board_Name_OptionMenu = OptionMenu(gen_settings, app.board_name,
                                           "LASER-M3", "LASER-M2", "LASER-M1", "LASER-M",
                                           "LASER-B2", "LASER-B1", "LASER-B", "LASER-A")
    trace_variable(app.board_name, update_gen_settings)
    app.Label_Board_Name.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Board_Name_OptionMenu.place(x=xd_entry_L, y=D_Yloc, width=w_entry * 3, height=23)

    D_Yloc = D_Yloc + D_dY
    app.Label_Laser_Area_Width = Label(gen_settings, text="Laser Area Width")
    app.Label_Laser_Area_Width.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Label_Laser_Area_Width_u = Label(gen_settings, textvariable=app.units, anchor=W)
    app.Label_Laser_Area_Width_u.place(x=xd_units_L, y=D_Yloc, width=w_units, height=21)
    app.Entry_Laser_Area_Width = Entry(gen_settings, width="15")
    app.Entry_Laser_Area_Width.place(x=xd_entry_L, y=D_Yloc, width=w_entry, height=23)
    app.Entry_Laser_Area_Width.configure(textvariable=app.LaserXsize)
    trace_variable(app.LaserXsize, app.Entry_Laser_Area_Width_Callback)
    app.entry_set(app.Entry_Laser_Area_Width, app.Entry_Laser_Area_Width_Check(), 2)

    D_Yloc = D_Yloc + D_dY
    app.Label_Laser_Area_Height = Label(gen_settings, text="Laser Area Height")
    app.Label_Laser_Area_Height.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Label_Laser_Area_Height_u = Label(gen_settings, textvariable=app.units, anchor=W)
    app.Label_Laser_Area_Height_u.place(x=xd_units_L, y=D_Yloc, width=w_units, height=21)
    app.Entry_Laser_Area_Height = Entry(gen_settings, width="15")
    app.Entry_Laser_Area_Height.place(x=xd_entry_L, y=D_Yloc, width=w_entry, height=23)
    app.Entry_Laser_Area_Height.configure(textvariable=app.LaserYsize)
    trace_variable(app.LaserYsize, app.Entry_Laser_Area_Height_Callback)
    app.entry_set(app.Entry_Laser_Area_Height, app.Entry_Laser_Area_Height_Check(), 2)

    D_Yloc = D_Yloc + D_dY
    app.Label_Laser_X_Scale = Label(gen_settings, text="X Scale Factor")
    app.Label_Laser_X_Scale.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Entry_Laser_X_Scale = Entry(gen_settings, width="15")
    app.Entry_Laser_X_Scale.place(x=xd_entry_L, y=D_Yloc, width=w_entry, height=23)
    app.Entry_Laser_X_Scale.configure(textvariable=app.LaserXscale)
    trace_variable(app.LaserXscale, app.Entry_Laser_X_Scale_Callback)
    app.entry_set(app.Entry_Laser_X_Scale, app.Entry_Laser_X_Scale_Check(), 2)

    D_Yloc = D_Yloc + D_dY
    app.Label_Laser_Y_Scale = Label(gen_settings, text="Y Scale Factor")
    app.Label_Laser_Y_Scale.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Entry_Laser_Y_Scale = Entry(gen_settings, width="15")
    app.Entry_Laser_Y_Scale.place(x=xd_entry_L, y=D_Yloc, width=w_entry, height=23)
    app.Entry_Laser_Y_Scale.configure(textvariable=app.LaserYscale)
    trace_variable(app.LaserYscale, app.Entry_Laser_Y_Scale_Callback)
    app.entry_set(app.Entry_Laser_Y_Scale, app.Entry_Laser_Y_Scale_Check(), 2)

    D_Yloc = D_Yloc + D_dY + 10
    app.Label_SaveConfig = Label(gen_settings, text="Configuration File")
    app.Label_SaveConfig.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.GEN_SaveConfig = Button(gen_settings, text="Save")
    app.GEN_SaveConfig.place(x=xd_entry_L, y=D_Yloc, width=w_entry, height=21, anchor="nw")
    app.GEN_SaveConfig.bind("<ButtonRelease-1>", app.Write_Config_File)

    gen_settings.update_idletasks()
    Ybut = int(gen_settings.winfo_height()) - 30
    Xbut = int(gen_settings.winfo_width() / 2)
    app.GEN_Close = Button(gen_settings, text="Close")
    app.GEN_Close.place(x=Xbut, y=Ybut, width=130, height=30, anchor="center")
    app.GEN_Close.bind("<ButtonRelease-1>", app.Close_Current_Window_Click)

    app.Set_Input_States_BATCH()
