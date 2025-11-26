import tkinter
import inventory as inv
from inventory import inventory, item, slot
main = tkinter.Tk()
main.geometry("650x400")

main.columnconfigure(0,weight=6)
main.columnconfigure(1,weight=1)
main.rowconfigure(0,weight=1)
main.rowconfigure(1,weight=6)
main.rowconfigure(2,weight=2)

current_inventory = inventory(inv.inv_dimensions(6,4),None,True)
current_slots = []

inventory_level = tkinter.Label(main,text="1")
inventory_level.grid(column=0,row=0)

def exit_inventory():
    global current_inventory
    if current_inventory.parent:
        current_inventory = current_inventory.parent
        make_new_inventory(current_inventory)


container = tkinter.Frame(main)
exit_button = tkinter.Button(main,text="exit inventory",command=exit_inventory)

container.grid(column=0,row=1)
exit_button.grid(column=1,row=1)



#goes through given x,y value and checks for each step if the values exist
#if it does, do the relevant function
def check_slot(x,y):
    global current_inventory
    if str(x) in current_inventory.contents:
        if str(y) in current_inventory.contents[str(x)]:
            item_slot = current_inventory.contents[str(x)][str(y)].content
            if isinstance(item_slot,inventory):
                current_inventory = item_slot
                make_new_inventory(current_inventory)
            elif isinstance(item_slot,item):
                print("item_has been used!")
                

def make_new_inventory(inv):
    x = inv.x
    y = inv.y

    inventory_level.config(text=str(inv.nested_level))

    for local_slot in current_slots:
        local_slot.destroy()

    #goes through the ranges x and y and configures spaces of weight 1x1 for each gridslot in the inventory.

    for i_x in range(0,x):
        container.columnconfigure(i_x,weight=1)
        for i_y in range(0,y):
            slot_item = inv.contents[str(i_x +1)][str(i_y + 1)].content
            if not slot_item:
                slot_item = ""
            else:
                slot_item = slot_item.visual

            container.rowconfigure(i_y,weight=1)
            #Makes a newslot into a button and parents it to the container and puts it in the given gridslot i_x:i_y
            #Also adds a command to the button which runs the function "check_slot()" with the local values of i_x and i_y
            new_slot = tkinter.Button(container,text=slot_item,width=5,height=5,command=lambda i_x=i_x, i_y=i_y: check_slot(i_x + 1,i_y + 1))
            new_slot.grid(column=i_x, row=i_y)
            current_slots.append(new_slot)


make_new_inventory(current_inventory)



main.mainloop()