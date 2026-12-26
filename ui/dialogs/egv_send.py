import os
from tkinter import *
from ui.utils import trace_variable


def open(app, EGV_filename):
    egv_send = Toplevel(width=400, height=180)
    egv_send.grab_set()
    egv_send.resizable(0, 0)
    egv_send.title('EGV Send')
    egv_send.iconname("EGV Send")

    D_Yloc     = 0
    D_dY       = 28
    xd_label_L = 12
    w_label    = 150
    w_entry    = 40
    w_units    = 35
    xd_entry_L = xd_label_L + w_label + 10
    xd_units_L = xd_entry_L + w_entry + 5

    D_Yloc = D_Yloc + D_dY
    app.Label_Preprocess_CRC = Label(egv_send, text="Preprocess CRC Data")
    app.Label_Preprocess_CRC.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Checkbutton_Preprocess_CRC = Checkbutton(egv_send, text="", anchor=W)
    app.Checkbutton_Preprocess_CRC.place(x=xd_entry_L, y=D_Yloc, width=75, height=23)
    app.Checkbutton_Preprocess_CRC.configure(variable=app.pre_pr_crc)

    D_Yloc = D_Yloc + D_dY
    app.Label_N_EGV_Passes = Label(egv_send, text="Number of EGV Passes")
    app.Label_N_EGV_Passes.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    app.Entry_N_EGV_Passes = Entry(egv_send, width="15")
    app.Entry_N_EGV_Passes.place(x=xd_entry_L, y=D_Yloc, width=w_entry, height=23)
    app.Entry_N_EGV_Passes.configure(textvariable=app.n_egv_passes)
    trace_variable(app.n_egv_passes, app.Entry_N_EGV_Passes_Callback)
    app.entry_set(app.Entry_N_EGV_Passes, app.Entry_N_EGV_Passes_Check(), 2)

    D_Yloc = D_Yloc + D_dY
    font_entry_width = 215
    app.Label_Inkscape_Path = Label(egv_send, text="EGV File:")
    app.Label_Inkscape_Path.place(x=xd_label_L, y=D_Yloc, width=w_label, height=21)
    EGV_Name = os.path.basename(EGV_filename)
    app.Label_Inkscape_Path = Label(egv_send, text=EGV_Name, anchor="w")
    app.Label_Inkscape_Path.place(x=xd_entry_L, y=D_Yloc, width=200, height=21, anchor="nw")

    egv_send.update_idletasks()
    Ybut = int(egv_send.winfo_height()) - 30
    Xbut = int(egv_send.winfo_width() / 2)

    app.EGV_Close = Button(egv_send, text="Cancel")
    app.EGV_Close.place(x=Xbut, y=Ybut, width=130, height=30, anchor="e")
    app.EGV_Close.bind("<ButtonRelease-1>", app.Close_Current_Window_Click)

    def Close_and_Send_Click():
        win_id = app.grab_current()
        win_id.destroy()
        app.Open_EGV(EGV_filename, n_passes=int(float(app.n_egv_passes.get())))

    app.EGV_Send = Button(egv_send, text="Send EGV Data", command=Close_and_Send_Click)
    app.EGV_Send.place(x=Xbut, y=Ybut, width=130, height=30, anchor="w")
