from tkinter import *
import tkinter.messagebox
import tkinter.simpledialog as tkSimpleDialog

def trace_variable(variable, callback):
    return variable.trace_add("write", callback)

def trace_delete(variable, callback):
    return variable.trace_remove("write", callback)
