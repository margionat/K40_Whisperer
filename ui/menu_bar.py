from tkinter import *


def build(app, root, debug=False):
    """Create and attach the application menu bar to root."""
    menubar = Menu(root, relief="raised", bd=2)

    top_File = Menu(menubar, tearoff=0)
    top_File.add("command", label="Save Settings File",           command=app.menu_File_Save)
    top_File.add("command", label="Read Settings File",           command=app.menu_File_Open_Settings_File)
    top_File.add_separator()
    top_File.add("command", label="Open Design (SVG/DXF/G-Code)", command=app.menu_File_Open_Design)
    top_File.add("command", label="Reload Design",                command=app.menu_Reload_Design)

    recent_files_menu = Menu(top_File, tearoff=0)
    recent_files_menu.add_command(label="(No recent files)", state="disabled")
    top_File.add_cascade(label="Recent Files", menu=recent_files_menu)
    app._recent_files_menu = recent_files_menu

    top_File.add_separator()
    top_File.add("command", label="Send EGV File to Laser",       command=app.menu_File_Open_EGV)

    SaveEGVmenu = Menu(root, relief="raised", bd=2, tearoff=0)
    top_File.add_cascade(label="Save EGV File", menu=SaveEGVmenu)
    SaveEGVmenu.add("command", label="Raster Engrave",                        command=app.menu_File_Raster_Engrave)
    SaveEGVmenu.add("command", label="Vector Engrave",                        command=app.menu_File_Vector_Engrave)
    SaveEGVmenu.add("command", label="Vector Cut",                            command=app.menu_File_Vector_Cut)
    SaveEGVmenu.add("command", label="G-Code Operations",                     command=app.menu_File_G_Code)
    SaveEGVmenu.add_separator()
    SaveEGVmenu.add("command", label="Raster and Vector Engrave",             command=app.menu_File_Raster_Vector_Engrave)
    SaveEGVmenu.add("command", label="Vector Engrave and Cut",                command=app.menu_File_Vector_Engrave_Cut)
    SaveEGVmenu.add("command", label="Raster, Vector Engrave and Vector Cut", command=app.menu_File_Raster_Vector_Cut)

    top_File.add_separator()
    top_File.add("command", label="Exit", command=app.menu_File_Quit)
    menubar.add("cascade", label="File", menu=top_File)

    top_View = Menu(menubar, tearoff=0)
    top_View.add("command",      label="Refresh   <F5>",      command=app.menu_View_Refresh)
    top_View.add_separator()
    top_View.add_checkbutton(label="Show Raster Image",   variable=app.include_Reng, command=app.menu_View_Refresh)
    if debug:
        top_View.add_checkbutton(label="Show Raster Paths", variable=app.include_Rpth, command=app.menu_View_Refresh)
    top_View.add_checkbutton(label="Show Vector Engrave", variable=app.include_Veng, command=app.menu_View_Refresh)
    top_View.add_checkbutton(label="Show Vector Cut",     variable=app.include_Vcut, command=app.menu_View_Refresh)
    top_View.add_checkbutton(label="Show G-Code Paths",   variable=app.include_Gcde, command=app.menu_View_Refresh)
    top_View.add_separator()
    top_View.add_checkbutton(label="Show Time Estimates", variable=app.include_Time, command=app.menu_View_Refresh)
    top_View.add_checkbutton(label="Zoom to Design Size", variable=app.zoom2image,   command=app.menu_View_Refresh)
    top_View.add_separator()
    layers_menu = Menu(top_View, tearoff=0)
    layers_menu.add_command(label="(no DXF layers)", state="disabled")
    top_View.add_cascade(label="Layers", menu=layers_menu)
    app._layers_menu = layers_menu
    menubar.add("cascade", label="View", menu=top_View)

    top_Tools = Menu(menubar, tearoff=0)
    menubar.add("cascade", label="Tools", menu=top_Tools)
    USBmenu = Menu(root, relief="raised", bd=2, tearoff=0)
    top_Tools.add("command", label="Calculate Raster Time",              command=app.menu_Calc_Raster_Time)
    top_Tools.add("command", label="Trace Design Boundary <Ctrl-t>",    command=app.TRACE_Settings_Window)
    top_Tools.add_separator()
    top_Tools.add("command", label="Add Reference Point...",             command=app.menu_Tools_Add_Ref_Point)
    top_Tools.add_separator()
    top_Tools.add("command", label="Initialize Laser <Ctrl-i>",         command=app.Initialize_Laser)
    top_Tools.add("command", label="Unfreeze Laser <Ctrl-f>",           command=app.Unfreeze_Laser)
    top_Tools.add_cascade(label="USB", menu=USBmenu)
    USBmenu.add("command", label="Reset USB",   command=app.Reset)
    USBmenu.add("command", label="Release USB", command=app.Release_USB)

    top_Settings = Menu(menubar, tearoff=0)
    top_Settings.add("command",      label="General Settings <F2>",    command=app.GEN_Settings_Window)
    top_Settings.add("command",      label="Raster Settings <F3>",     command=app.RASTER_Settings_Window)
    top_Settings.add("command",      label="Rotary Settings <F4>",     command=app.ROTARY_Settings_Window)
    top_Settings.add_separator()
    top_Settings.add_checkbutton(label="Advanced Settings <F6>", variable=app.advanced, command=app.menu_View_Refresh)
    menubar.add("cascade", label="Settings", menu=top_Settings)

    top_Help = Menu(menubar, tearoff=0)
    top_Help.add("command", label="About (e-mail)",        command=app.menu_Help_About)
    top_Help.add("command", label="K40 Whisperer Web Page", command=app.menu_Help_Web)
    top_Help.add("command", label="K40 Whisperer MarNat GitHub", command=app.menu_Help_GitHub)
    top_Help.add("command", label="Manual (Web Page)",     command=app.menu_Help_Manual)
    menubar.add("cascade", label="Help", menu=top_Help)

    root.config(menu=menubar)
    return menubar
