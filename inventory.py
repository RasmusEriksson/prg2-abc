import random
import math
current_inventory = None


#class for a basic item which inventory inherits from, allows all items to be used.
class item:
    def __init__(self, name: str, description: str, visual: str = "Item", ):
        self.name = name
        self.description = description
        self.visual = visual

#class for each slot, makes the contents more easily accessible
class slot:
    def __init__(self,item = None):
        self.content = item

#returns a dictionary that an inventory class can read with the given x and y dimensions
def inv_dimensions(x,y) -> dict:
    return({"x" : x, "y" : y})
def inventory_choose(inv):
    #Allows you to use a slot via given input

    slot_choice = input("What slot do you wanna affect? format (xy), X = exit:  ")

    if slot_choice.isdigit():
        slot_choice = int(slot_choice)
        if slot_choice > 10 and slot_choice < 100:

            #converts a 2 decimal whole number into x and y values where the first decimal is x and second one is y
            x = math.floor(slot_choice / 10)
            y = slot_choice - (x*10)

            #Goes through inventory content structure and checks if given xy coordinate exists, and if it does checks if there's an item that can be used.
            #if there is, item is used.
            #print_inventory is called again to loop this function and be able to continue to interract.
            if str(x) in inv.contents:
                if str(y) in inv.contents[str(x)]:
                    item_slot = inv.contents[str(x)][str(y)].content
                    if item_slot:
                        item_slot.use()
        else:
            print("Invalid range for X and Y! (example: 23 = x:2,y:3) x < 10, y < 10")
    elif slot_choice.lower() == "x":
        if inv.parent:
            global current_inventory
            current_inventory = inv.parent
        else:
            print("inventory isn't inside of another one!!!")
    else:
        print("INVALID COMMAND")
    print_inventory(current_inventory)
    

class inventory(item):
    def __init__(self, dimensions: dict, parent = None, spawn_loot: bool = False):
        self.visual = "Bag"
        self.name = "Bag"
        self.description = "This is an inventory you can access"
        self.nested_level = 1

        self.parent = parent

        #Allows inventories and bags to check how many ancestors they have
        if self.parent:
            self.nested_level += parent.nested_level
        
        self.contents = {}

        #establishes dimensions in two variables so that both width and height are easy to access.

        self.x = dimensions["x"]
        self.y = dimensions["y"]

        #makes a 2d dictionary based on given dimensions and fills all spaces with a slot class
        #dimensions are structured as: ({"x":int,"y":int})

        for i_x in range(1,self.x + 1) :
            new_column = {}
            max_val = 6
            for i_y in range(1,self.y + 1):
                new_item = None

                #spawns in loot randomly, makes sure that loot won't spawn if nested deeper than 3 levels to avoid infinite recursion
                if spawn_loot and self.nested_level < 4:
                    random_val = random.randint(1,max_val)
                    
                    
                    if random_val > 5:
                        max_val -= 1
                        rand_x = random.randint(1,5)
                        rand_Y = random.randint(1,5)
                        new_item = inventory(inv_dimensions(rand_x,rand_Y),self,True)

                    elif random_val > 3:
                        new_item = item("thingamabob", "this exists")



                new_column[str(i_y)] = slot(new_item)
            #Adds the created column to given x position to the contents matrix
            self.contents[str(i_x)] = new_column


def print_inventory(inv):
    #prints out inventory row by row using a consistent amount of characters per inventory square.
    #also includes print for the numbers outside of the inventory that show which position each gridspace has
    top_row = "   "
    for i_x in range(1,inv.x + 1):
        top_row += " " + str(i_x) + "  "

    print(top_row)
    for i_y in range(1,inv.y + 1):

        row_clamp_visual: str = "  0"
        row_middle: str = str(i_y) +" |"

        for i_x in range(1,inv.x + 1):
            row_clamp_visual += "---0"
            slot_visual: str = " "

            slot_item = inv.contents[str(i_x)][str(i_y)].content
            if slot_item:
                slot_visual = slot_item.visual
            
            row_middle += " " + slot_visual + " |"
        
        if i_y == 1:
            print(row_clamp_visual)
        print(row_middle)
        print(row_clamp_visual)
    print("\n")
    #inventory_choose(inv)



