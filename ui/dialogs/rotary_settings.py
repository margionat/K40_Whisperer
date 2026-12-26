from tkinter import *
from ui.utils import trace_variable


def open(app):
    rotary_settings = Toplevel(width=350, height=175)
    rotary_settings.grab_set()
    rotary_settings.focus_set()
    rotary_settings.resizable(0, 0)
    rotary_settings.title('Rotary Settings')
    rotary_settings.iconname("Rotary Settings")

    D_Yloc     = 6
    D_dY       = 30
    xd_label_L = 12
    w_label    = 180
    w_entry    = 40
    w_units    = 45
    xd_entry_L = xd_label_L + w_label + 10
    xd_units_L = xd_entry_L + w_entry + 5

    D_Yloc = D_Yloc + D_dY - 15
    app.Label_Rotary_Enable = Label(rotary_settings, text="Use Rotary Settings")
    app.Label_Rotary_Enable.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Checkbutton_Rotary_Enable = Checkbutton(rotary_settings, text="", anchor=W,
                                                command=app.Set_Input_States_Rotary)
    app.Checkbutton_Rotary_Enable.place(x=xd_entry_L, y=D_Yloc, width=75, height=23)
    app.Checkbutton_Rotary_Enable.configure(variable=app.rotary)

    D_Yloc = D_Yloc + D_dY
    app.Label_Laser_R_Scale = Label(rotary_settings, text="Rotary Scale Factor (Y axis)")
    app.Label_Laser_R_Scale.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Entry_Laser_R_Scale = Entry(rotary_settings, width="15")
    app.Entry_Laser_R_Scale.place(x=xd_entry_L, y=D_Yloc, width=w_entry, height=23)
    app.Entry_Laser_R_Scale.configure(textvariable=app.LaserRscale)
    trace_variable(app.LaserRscale, app.Entry_Laser_R_Scale_Callback)
    app.entry_set(app.Entry_Laser_R_Scale, app.Entry_Laser_R_Scale_Check(), 2)

    D_Yloc = D_Yloc + D_dY
    app.Label_Laser_Rapid_Feed = Label(rotary_settings, text="Rapid Speed (default=0)")
    app.Label_Laser_Rapid_Feed.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Label_Laser_Rapid_Feed_u = Label(rotary_settings, textvariable=app.funits, anchor=W)
    app.Label_Laser_Rapid_Feed_u.place(x=xd_units_L, y=D_Yloc, width=w_units, height=21)
    app.Entry_Laser_Rapid_Feed = Entry(rotary_settings, width="15")
    app.Entry_Laser_Rapid_Feed.place(x=xd_entry_L, y=D_Yloc, width=w_entry, height=23)
    app.Entry_Laser_Rapid_Feed.configure(textvariable=app.rapid_feed)
    trace_variable(app.rapid_feed, app.Entry_Laser_Rapid_Feed_Callback)
    app.entry_set(app.Entry_Laser_Rapid_Feed, app.Entry_Laser_Rapid_Feed_Check(), 2)

    rotary_settings.update_idletasks()
    Ybut = int(rotary_settings.winfo_height()) - 30
    Xbut = int(rotary_settings.winfo_width() / 2)
    app.GEN_Close = Button(rotary_settings, text="Close")
    app.GEN_Close.place(x=Xbut, y=Ybut, width=130, height=30, anchor="center")
    app.GEN_Close.bind("<ButtonRelease-1>", app.Close_Current_Window_Click)

    app.Set_Input_States_Rotary()
