from tkinter import *
from ui.utils import trace_variable

try:
    import pyclipper
    PYCLIPPER = True
except ImportError:
    PYCLIPPER = False


def open(app, dummy=None):
    if app.GUI_Disabled:
        return
    trace_window = Toplevel(width=350, height=210)
    app.trace_window = trace_window
    trace_window.grab_set()
    trace_window.resizable(0, 0)
    trace_window.title('Trace Boundary')
    trace_window.iconname("Trace Boundary")

    def Close_Click():
        win_id = app.grab_current()
        app.PreviewCanvas.delete('trace')
        win_id.destroy()

    def Close_and_Send_Click():
        win_id = app.grab_current()
        app.PreviewCanvas.delete('trace')
        win_id.destroy()
        app.Trace_Eng()

    app.Label_Trace_Power   = Label(trace_window, text="Laser Power Level During Trace")
    app.Entry_Trace_Power   = Entry(trace_window, width="15")
    app.Label_Trace_Power_u = Label(trace_window, text="(0-10.0)", anchor=W)

    def Set_Input_States_Trace():
        if app.trace_w_laser.get():
            app.Label_Trace_Power.configure(state="normal")
            app.Entry_Trace_Power.configure(state="normal")
            app.Label_Trace_Power_u.configure(state="normal")
        else:
            app.Label_Trace_Power.configure(state="disabled")
            app.Entry_Trace_Power.configure(state="disabled")
            app.Label_Trace_Power_u.configure(state="disabled")

    D_Yloc     = 0
    D_dY       = 28
    xd_label_L = 12
    w_label    = 225
    w_entry    = 40
    w_units    = 50
    xd_entry_L = xd_label_L + w_label + 10
    xd_units_L = xd_entry_L + w_entry + 5

    D_Yloc = D_Yloc + D_dY
    app.Label_Trace_Gap = Label(trace_window, text="Gap Between Design and Trace")
    app.Label_Trace_Gap.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Entry_Trace_Gap = Entry(trace_window, width="15")
    app.Entry_Trace_Gap.place(x=xd_entry_L, y=D_Yloc, width=w_entry, height=23)
    app.Label_Trace_Gap_u = Label(trace_window, textvariable=app.units, anchor=W)
    app.Label_Trace_Gap_u.place(x=xd_units_L, y=D_Yloc, width=w_units, height=21)
    app.Entry_Trace_Gap.configure(textvariable=app.trace_gap, justify='center')
    trace_variable(app.trace_gap, app.Entry_Trace_Gap_Callback)
    app.entry_set(app.Entry_Trace_Gap, app.Entry_Trace_Gap_Check(), 2)
    if not PYCLIPPER:
        app.Label_Trace_Gap.configure(state="disabled")
        app.Label_Trace_Gap_u.configure(state="disabled")
        app.Entry_Trace_Gap.configure(state="disabled")

    D_Yloc = D_Yloc + D_dY
    app.Label_Laser_Trace = Label(trace_window, text="Laser 'On' During Trace")
    app.Label_Laser_Trace.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Checkbutton_Laser_Trace = Checkbutton(trace_window, text="", anchor=W,
                                               command=Set_Input_States_Trace)
    app.Checkbutton_Laser_Trace.place(x=xd_entry_L, y=D_Yloc, width=75, height=23)
    app.Checkbutton_Laser_Trace.configure(variable=app.trace_w_laser)
    Set_Input_States_Trace()

    green = "#%02x%02x%02x" % (0, 200, 0)
    if app.display_power:
        D_Yloc = D_Yloc + D_dY
        app.Label_Trace_Power.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
        app.Entry_Trace_Power.place(x=xd_entry_L, y=D_Yloc, width=w_entry, height=23)
        app.Label_Trace_Power_u.place(x=xd_units_L, y=D_Yloc, width=w_units, height=21)
        app.Entry_Trace_Power.configure(textvariable=app.Trace_power, justify='center', fg=green)
        trace_variable(app.Trace_power, app.Entry_Trace_Power_Callback)
        app.entry_set(app.Entry_Trace_Power, app.Entry_Trace_Power_Check(), 2)
        if not app.trace_w_laser.get():
            app.Label_Trace_Power.configure(state="disabled")
            app.Label_Trace_Power_u.configure(state="disabled")
            app.Entry_Trace_Power.configure(state="disabled")

    D_Yloc = D_Yloc + D_dY
    app.Trace_Button = Button(trace_window, text="Trace Boundary With Laser Head",
                               command=Close_and_Send_Click)
    app.Trace_Button.place(x=xd_label_L, y=D_Yloc, width=w_label, height=23)

    app.Entry_Trace_Speed = Entry(trace_window, width="15")
    app.Entry_Trace_Speed.place(x=xd_entry_L, y=D_Yloc, width=w_entry, height=23)
    green = "#%02x%02x%02x" % (0, 200, 0)
    app.Entry_Trace_Speed.configure(textvariable=app.trace_speed, justify='center', fg=green)
    trace_variable(app.trace_speed, app.Entry_Trace_Speed_Callback)
    app.entry_set(app.Entry_Trace_Speed, app.Entry_Trace_Speed_Check(), 2)
    app.Label_Trace_Speed_u = Label(trace_window, textvariable=app.funits, anchor=W)
    app.Label_Trace_Speed_u.place(x=xd_units_L, y=D_Yloc, width=w_units, height=21)

    trace_window.update_idletasks()
    Ybut = int(trace_window.winfo_height()) - 30
    Xbut = int(trace_window.winfo_width() / 2)
    app.Trace_Close = Button(trace_window, text="Cancel", command=Close_Click)
    app.Trace_Close.place(x=Xbut, y=Ybut, width=130, height=30, anchor="center")
