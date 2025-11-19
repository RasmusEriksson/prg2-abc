import tkinter
from inventory import inventory, item, slot
main = tkinter.Tk()
main.geometry("500x400")

label = tkinter.Label(main, text="HAIIII")
label.pack()

inputbox = tkinter.Entry(main)
inputbox.pack(pady=50)

def log(event = None):
    textbox.insert(tkinter.END,inputbox.get() + "\n")


button = tkinter.Button(main, text="CLICK THIS FOR whatever",command=log)
button.pack(pady=15)

textbox = tkinter.Text(main, height=10, width=10)
textbox.pack()

main.mainloop()