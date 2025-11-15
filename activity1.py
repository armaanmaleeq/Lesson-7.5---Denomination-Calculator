from tkinter import *

root = Tk()
root.geometry("400x300")
root.title("Main")

def topwin():
    top = Toplevel()
    top.geometry("200x100")
    top.title("Toplevel")
    l2 = Label(top, text="This is toplevel window")
    l2.pack()
    
    top.mainloop()

l = Label(root, text="This is root window")
btn = Button(root, text="Click to open new window", command=topwin)

l.pack()
btn.pack()

root.mainloop()