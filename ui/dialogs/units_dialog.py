from tkinter import *
import tkinter.simpledialog as tkSimpleDialog


class UnitsDialog(tkSimpleDialog.Dialog):
    def body(self, master):
        self.resizable(0, 0)
        self.title('Units')
        self.iconname("Units")

        self.uom = StringVar()
        self.uom.set("Millimeters")

        Label(master, text="Select DXF Import Units:").grid(row=0)
        Radio_Units_IN = Radiobutton(master, text="Inches",      value="Inches")
        Radio_Units_MM = Radiobutton(master, text="Millimeters", value="Millimeters")
        Radio_Units_CM = Radiobutton(master, text="Centimeters", value="Centimeters")

        Radio_Units_IN.grid(row=1, sticky=W)
        Radio_Units_MM.grid(row=2, sticky=W)
        Radio_Units_CM.grid(row=3, sticky=W)

        Radio_Units_IN.configure(variable=self.uom)
        Radio_Units_MM.configure(variable=self.uom)
        Radio_Units_CM.configure(variable=self.uom)

    def apply(self):
        self.result = self.uom.get()
