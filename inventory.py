import random
current_inventory = None



class item:
    def __init__(self, name: str, description: str, visual: str = "I", ):
        self.name = name
        self.description = description
        self.visual = visual
    def use(self):
        print(self.name,"has been used!")

class slot:
    def __init__(self,item = None):
        self.content = item

#returns a dictionary that an inventory class can read with the given x and y dimensions
def inv_dimensions(x,y) -> dict:
    return({"x" : x, "y" : y})

class inventory(item):
    def __init__(self, dimensions: dict, parent = None, spawn_loot: bool = False):
        self.visual = "B"
        self.name = "Bag"
        self.description = "This is an inventory you can access"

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

                if spawn_loot:
                    random_val = random.randint(1,max_val)
                    
                    
                    if random_val > 5:
                        max_val -= 1
                        rand_x = random.randint(2,4)
                        rand_Y = random.randint(2,4)
                        new_item = inventory(inv_dimensions(rand_x,rand_Y),self)

                        print("inventory made")
                    elif random_val > 20:
                        new_item = item("thingamabob", "this exists")

                        print("item_made")


                new_column[str(i_y)] = slot(new_item)
            self.contents[str(i_x)] = new_column

    def use(self):

        super().use()
        global current_inventory
        current_inventory = self
        print_inventory(self)


def print_inventory(inv):
    for i_y in range(1,inv.y + 1):

        row_clamp_visual: str = "0"
        row_middle: str = "|"

        for i_x in range(1,inv.x + 1):
            row_clamp_visual += "---0"
            slot_visual: str = " "

            slot_item = inv.contents[str(inv.x)][str(inv.y)].content
            if slot_item:
                slot_visual = slot_item.visual
            
            row_middle += " " + slot_visual + " |"
        
        if i_y == 1:
            print(row_clamp_visual)
        print(row_middle)
        print(row_clamp_visual)



    


current_inventory = inventory(inv_dimensions(6,4),None,True)

print_inventory(current_inventory)