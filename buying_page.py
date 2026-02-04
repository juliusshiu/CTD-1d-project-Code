import streamlit as st
from item import item as itemClass, retrieve_item_list, save_to_file

def welcome():
    if st.session_state['userObject'] is not None and st.session_state['userObject'].member == True:  
        st.title("Hello {}.Welcome to YNJ pokemon shop".format(st.session_state['userObject'].name))  #show welcome text
    else:
        st.title("Welcome to YNJ pokemon shop")
        st.write("You had not log in yet, you are a guess.")
    #show credit balence
    if st.session_state['userObject'] is not None:
        st.write(f"Your remaining credit: ${st.session_state['userObject'].credit:.2f}")
    else:
        pass

def show_available():
    items = retrieve_item_list()
    st.header("Available Items")
    for item in items:
        st.write(f"{items[item].name} - Price: ${items[item].price:.2f} - In stock: {items[item].quantity}")


st.session_state['userObject'] = st.session_state.get("st.session_state['userObject']", None)

def buying():
    welcome() # show welcome title
    items = retrieve_item_list()
    
    #available item
    show_available()

    # Litem selection
    if len(items) == 0:
        st.error("No items available for purchase at the moment.")
    else:
        item_names = [items[item].name for item in items]
        selected_name = st.selectbox("Choose an item to buy", item_names)

        selected_item = next(items[item] for item in items if items[item].name == selected_name)
        if selected_item.quantity!=0:
            quantity_to_buy = st.number_input("Quantity", min_value=1, max_value=selected_item.quantity, value=1)
        else:
            st.error(f"{selected_item.name} are currently not available, it will be restock shortly!")

        if st.button("Buy"):
            selected_item.quantity -= quantity_to_buy
            save_to_file(items)
            total_cost = selected_item.total_price(quantity_to_buy)
            st.success(f"You bought {quantity_to_buy} {selected_item.name}(s) for ${total_cost:.2f}")
    


def trading_in():
    welcome()
    if st.session_state['userObject'] is not None:
        items = retrieve_item_list()
        show_available()
        item_name = st.text_input("Item Name")
        item_price = float(st.number_input("Item Price", min_value=0.0, step=0.01))
        item_quantity = st.number_input("Quantity to Sell", min_value=1, step=1)
        if st.button("Sell Item"):
            found=False
            for item in items:
                if item.lower() == item_name.lower() and items[item].price==item_price:
                    items[item].quantity += item_quantity
                    found = True
                    break
                elif item.lower() == item_name.lower():
                    found = True
                    items[item+str(item_price)] = itemClass(item_name+" "+str(int(item_price)), item_price, item_quantity)
                    break
            if found == False:
                items[item_name] = itemClass(item_name, item_price, item_quantity)    
            save_to_file(items)

            st.session_state['userObject'].add_credit(item_price*item_quantity)
            st.success(f"Thank you for selling {item_quantity} {item_name}(s)!")
    else:
       
        st.error("Pls log in to use the trade function!!!!")


