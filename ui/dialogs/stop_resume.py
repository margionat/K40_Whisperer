from tkinter import *
import tkinter.simpledialog as tkSimpleDialog


class Stop_ResumeDialog(tkSimpleDialog.Dialog):
    def __init__(self, parent, title):
        self.answer = False
        tkSimpleDialog.Dialog.__init__(self, parent, title)

    def body(self, frame):
        line1 = "\nSending data to the laser from K40 Whisperer is currently Paused."
        line2 = "Press \"Resume Job\" to resume the laser job currently in progress."
        line3 = "Press \"Terminate Job\" to abort any jobs currently running..\n"
        self.my_line1_label = Label(frame, width=60, text=line1)
        self.my_line1_label.pack()
        self.my_line2_label = Label(frame, width=60, text=line2)
        self.my_line2_label.pack()
        self.my_line3_label = Label(frame, width=60, text=line3)
        self.my_line3_label.pack()
        return frame

    def continue_pressed(self):
        self.answer = False
        self.destroy()

    def cancel_pressed(self):
        self.answer = True
        self.destroy()

    def buttonbox(self):
        self.ok_button = Button(self, text='Resume Job', width=15, command=self.continue_pressed)
        self.ok_button.configure(bg='light green')
        self.ok_button.pack(side="left")
        self.cancel_button = Button(self, text='Terminate Job', width=15, command=self.cancel_pressed)
        self.cancel_button.configure(bg='light coral')
        self.cancel_button.pack(side="right")
        self.bind("<Return>", lambda event: self.continue_pressed())
        self.bind("<Escape>", lambda event: self.cancel_pressed())
