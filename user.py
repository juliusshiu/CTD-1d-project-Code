from item import retrieve_item_list, save_to_file
class user():
    # Constructor for user class, with default credit of 0, empty items and cart, and non-member status
    def __init__(self,username, password, name, credit=0, items={}, cart=[], member=False):
        self.username = username
        self.password = password
        self.name = name
        self.credit = credit
        self.items = items
        self.cart = cart
        self.member = member
    #` Method to add credit to user account`
    def add_credit(self, amount):
        self.credit += amount
        fileList = []
        lines = []
        with open("data.txt", "r") as file:
            lines = file.readlines()
            for i in range(len(lines)):
                fileList = lines[i].strip().split(',')
                if fileList[0] == self.username:
                    fileList[3] = str(self.credit)
                    lines[i] = ','.join(fileList) + '\n'
                    break
        with open("data.txt", "w") as file:
            file.writelines(lines)
        return self.credit
    # Method to cart
    def add_to_cart(self, item):
        self.cart.append(item)
        return self.cart    
    # Method to remove item from cart
    def remove_from_cart(self, item):
        self.cart.remove(item)
        return self.cart
    # Method to checkout
    def checkout(self):
        total = sum(item['price']*item['quantity'] for item in self.cart)
        # Check if user has enough credit
        if total > self.credit:
            return "Insufficient credit"
        else:
            itemList = retrieve_item_list()
            for cart_item in self.cart:
                if cart_item['name'] in itemList:
                    itemList[cart_item['name']].update_quantity(-cart_item['quantity'])  
            save_to_file(itemList)
            self.credit -= total
            self.cart = []
            return f"Checkout successful! Remaining credit: ${self.credit:.2f}"
        
    def view_cart(self):
        return self.cart
    
    def view_items(self):
        return self.items
    
    def upgrade_to_member(self):
        self.member = True
        return self.member