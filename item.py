# Method to retrieve item list from file
def retrieve_item_list():
    try:
        file_object = open('items.txt', 'r')
        fileList = file_object.readlines()
        itemsList = {}
        for i in range(len(fileList)):
            fileList[i] = fileList[i].split(',')
            itemsList[fileList[i][0]] = item(str(fileList[i][0]), float(fileList[i][1]), int(fileList[i][2]))
        return itemsList
    except FileNotFoundError:
        itemsList = {}
        return itemsList
    
# Method to save item dictionary to file
def save_to_file(itemDict={}):
    open("items.txt", "w").close()
    with open("items.txt", "w") as file:
        for item in itemDict.values():
            file.write(f"{item.name},{item.price},{item.quantity}\n")

class item():
    # Constructor, with default quantity of 1
    def __init__(self, name, price, quantity=1):
        self.name = name
        self.price = price
        self.quantity = quantity
    # Method to update quantity
    def update_quantity(self, amount):
        self.quantity += amount
        return self.quantity
    # Method to calculate total price
    def total_price(self, quantity):
        return self.price * quantity
    # Method to apply discount
    def apply_discount(self, percent):
        self.price *= (1 - percent / 100)
        return self.price
    # Method to check if item is in stock
    def is_in_stock(self):
        return self.quantity > 0
