import streamlit as st
import buying_page as bp
from item import item, retrieve_item_list, save_to_file

#try to read items from file, if file not found, create empty dict
itemsList = retrieve_item_list()

#posst to upload item to items file
def upload(itemDict={}, item=item):
    itemDict[item.name] = item
    save_to_file(itemDict)

def upload_page():
    if st.session_state['userObject'] is None:
        bp.welcome()
        st.error("Pls log in to use the Upload function!!!!")
    
    elif st.session_state['userObject'].username=="Admin":

        bp.welcome()
        st.title("Upload Item Page/apply discount")
        st.text_input("Enter the name", key="itemName")
        st.number_input("Enter the discount %", min_value=0, max_value=100, step=1, key="itemDiscount")
        if st.button("Apply discount"):
            if st.session_state.itemName != "" and st.session_state.itemDiscount > 0:
                itemHolder = itemsList.get(st.session_state.itemName, None)
                if itemHolder is None:
                    st.write("Item not found")
                else:
                    discounted_price = itemHolder.apply_discount(st.session_state.itemDiscount)
                    itemsList[st.session_state.itemName] = itemHolder
                    save_to_file(itemsList)
                    st.write(f"New price after {st.session_state.itemDiscount}% discount: ${discounted_price:.2f}")
                    st.write(f"Discounted price: ${discounted_price:.2f}")
            else:
                st.write('Please fill in the details')
        st.number_input("Enter the price", min_value=0, max_value=1000, step=1, key="itemPrice")
        st.slider("How many of it do yoou want to sell?", min_value=0, max_value=30, step=1, key="itemQuantity")
        newItem = item(st.session_state.itemName, st.session_state.itemPrice, st.session_state.itemQuantity)
        st.write("Your items are worth cost $" + str(newItem.total_price(st.session_state.itemQuantity)))
        if st.button('Submit'):
            #check if all fields are filled
            if st.session_state.itemName != "" and st.session_state.itemPrice > 0 and st.session_state.itemQuantity > 0:
                #check if item already exists and if the quantity or price is different
                if newItem.name in [itemsList[item].name for item in itemsList] and (newItem.quantity != itemsList[newItem.name].quantity or newItem.price != itemsList[newItem.name].price):
                    upload(itemsList, newItem)
                    st.write("Item updated!")
                elif newItem.name in [itemsList[item].name for item in itemsList]:
                    st.write("Item already exists")
                else:
                    upload(itemsList, newItem)
                    st.write('Item added!')
        else:
            st.write('Please fill in the details')

    else :
        bp.welcome()
        st.error("You don't have access")
