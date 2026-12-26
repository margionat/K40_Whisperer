from tkinter import *
from ui.utils import trace_variable


def open(app):
    Wset = 425 + 280
    Hset = 330
    raster_settings = Toplevel(width=Wset, height=Hset)
    raster_settings.grab_set()
    raster_settings.focus_set()
    raster_settings.resizable(0, 0)
    raster_settings.title('Raster Settings')
    raster_settings.iconname("Raster Settings")

    D_Yloc     = 6
    D_dY       = 24
    xd_label_L = 12
    w_label    = 155
    w_entry    = 60
    w_units    = 35
    xd_entry_L = xd_label_L + w_label + 10
    xd_units_L = xd_entry_L + w_entry + 5

    D_Yloc = D_Yloc + D_dY
    app.Label_Rstep   = Label(raster_settings, text="Scanline Step", anchor=CENTER)
    app.Label_Rstep.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Label_Rstep_u = Label(raster_settings, text="in", anchor=W)
    app.Label_Rstep_u.place(x=xd_units_L, y=D_Yloc, width=w_units, height=21)
    app.Entry_Rstep   = Entry(raster_settings, width="15")
    app.Entry_Rstep.place(x=xd_entry_L, y=D_Yloc, width=w_entry, height=23)
    app.Entry_Rstep.configure(textvariable=app.rast_step)
    trace_variable(app.rast_step, app.Entry_Rstep_Callback)

    D_Yloc = D_Yloc + D_dY
    app.Label_EngraveUP = Label(raster_settings, text="Engrave Bottom Up")
    app.Checkbutton_EngraveUP = Checkbutton(raster_settings, text=" ", anchor=W)
    app.Checkbutton_EngraveUP.configure(variable=app.engraveUP)
    app.Label_EngraveUP.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Checkbutton_EngraveUP.place(x=w_label + 22, y=D_Yloc, width=75, height=23)

    D_Yloc = D_Yloc + D_dY
    app.Label_Halftone = Label(raster_settings, text="Halftone (Dither)")
    app.Label_Halftone.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Checkbutton_Halftone = Checkbutton(raster_settings, text=" ", anchor=W,
                                            command=app.Set_Input_States_RASTER)
    app.Checkbutton_Halftone.place(x=w_label + 22, y=D_Yloc, width=75, height=23)
    app.Checkbutton_Halftone.configure(variable=app.halftone)
    trace_variable(app.halftone, app.menu_View_Refresh_Callback)

    D_Yloc = D_Yloc + D_dY
    app.Label_Halftone_DPI = Label(raster_settings, text="Halftone Resolution", anchor=CENTER)

    if app.reduced_mem.get():
        if app.ht_size == "1000": app.ht_size = "500"
        if app.ht_size == "333":  app.ht_size = "500"
        if app.ht_size == "200":  app.ht_size = "250"
        if app.ht_size == "143":  app.ht_size = "167"
        app.Halftone_DPI_OptionMenu = OptionMenu(raster_settings, app.ht_size,
                                                 "500", "250", "167", "125")
    else:
        app.Halftone_DPI_OptionMenu = OptionMenu(raster_settings, app.ht_size,
                                                 "1000", "500", "333", "250",
                                                 "200", "167", "143", "125")

    app.Label_Halftone_DPI.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Halftone_DPI_OptionMenu.place(x=xd_entry_L, y=D_Yloc, width=w_entry + 30, height=23)
    app.Label_Halftone_u = Label(raster_settings, text="dpi", anchor=W)
    app.Label_Halftone_u.place(x=xd_units_L + 30, y=D_Yloc, width=w_units, height=21)

    D_Yloc = D_Yloc + D_dY + 5
    app.Label_bezier_M1 = Label(raster_settings,
                                text="Slope, Black (%.1f)" % (app.bezier_M1_default),
                                anchor=CENTER)
    app.bezier_M1_Slider = Scale(raster_settings, from_=1, to=50, resolution=0.1,
                                 orient=HORIZONTAL, variable=app.bezier_M1)
    app.bezier_M1_Slider.place(x=xd_entry_L, y=D_Yloc, width=(Wset - xd_entry_L - 25 - 280))
    D_Yloc = D_Yloc + 21
    app.Label_bezier_M1.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    trace_variable(app.bezier_M1, app.bezier_M1_Callback)

    D_Yloc = D_Yloc + D_dY - 8
    app.Label_bezier_M2 = Label(raster_settings,
                                text="Slope, White (%.2f)" % (app.bezier_M2_default),
                                anchor=CENTER)
    app.bezier_M2_Slider = Scale(raster_settings, from_=0.0, to=1,
                                 orient=HORIZONTAL, resolution=0.01, variable=app.bezier_M2)
    app.bezier_M2_Slider.place(x=xd_entry_L, y=D_Yloc, width=(Wset - xd_entry_L - 25 - 280))
    D_Yloc = D_Yloc + 21
    app.Label_bezier_M2.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    trace_variable(app.bezier_M2, app.bezier_M2_Callback)

    D_Yloc = D_Yloc + D_dY - 8
    app.Label_bezier_weight = Label(raster_settings,
                                    text="Transition (%.1f)" % (app.bezier_M1_default),
                                    anchor=CENTER)
    app.bezier_weight_Slider = Scale(raster_settings, from_=0, to=10, resolution=0.1,
                                     orient=HORIZONTAL, variable=app.bezier_weight)
    app.bezier_weight_Slider.place(x=xd_entry_L, y=D_Yloc, width=(Wset - xd_entry_L - 25 - 280))
    D_Yloc = D_Yloc + 21
    app.Label_bezier_weight.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    trace_variable(app.bezier_weight, app.bezier_weight_Callback)

    app.Bezier_frame = Frame(raster_settings, bd=1, relief=SUNKEN)
    app.Bezier_frame.place(x=Wset - 280, y=10, height=265, width=265)
    app.BezierCanvas = Canvas(app.Bezier_frame, background="white")
    app.BezierCanvas.pack(side=LEFT, fill=BOTH, expand=1)
    app.BezierCanvas.create_line(5, 260 - 0, 260, 260 - 255,
                                  fill="grey75", capstyle="round", width=2, tags='perm')

    M1  = app.bezier_M1_default
    M2  = app.bezier_M2_default
    w   = app.bezier_weight_default
    num = 10
    x, y = app.generate_bezier(M1, M2, w, n=num)
    for i in range(0, num):
        app.BezierCanvas.create_line(5 + x[i], 260 - y[i], 5 + x[i + 1], 260 - y[i + 1],
                                      fill="grey85", stipple='gray25',
                                      capstyle="round", width=2, tags='perm')

    raster_settings.update_idletasks()
    Ybut = int(raster_settings.winfo_height()) - 30
    Xbut = int(raster_settings.winfo_width() / 2)
    app.RASTER_Close = Button(raster_settings, text="Close")
    app.RASTER_Close.place(x=Xbut, y=Ybut, width=130, height=30, anchor="center")
    app.RASTER_Close.bind("<ButtonRelease-1>", app.Close_Current_Window_Click)

    app.bezier_M1_Callback()
    app.Set_Input_States_RASTER()
