import streamlit as st
import V1
import buying_page
import user as Us
from upload import upload_page


# initialze useObject
if 'userObject' not in st.session_state:
    st.session_state['userObject'] = None

# initialize login page
if "show_login" not in st.session_state:
    st.session_state.show_login = 0   #default not login page

if "buying" not in st.session_state:
    st.session_state.buying = 1   #default with buying page

if "trading" not in st.session_state:
    st.session_state.trading = 0   #default not trading page

if "upload" not in st.session_state:
    st.session_state.upload = 0   #default not upload page


if st.session_state.show_login == 1:
    st.session_state.trading = 0
    st.session_state.buying = 0
    st.session_state.upload = 0
    V1.logging()  # call the login page function
    
else: 
    st.session_state.show_login = 0
    if st.button("Login"):
        st.session_state.show_login = 1
        st.session_state.buying = 0
        st.session_state.trading = 0
        st.session_state.upload = 0
        st.rerun()
    
    if st.button("Buying Page"):
        st.session_state.buying = 1
        st.session_state.show_login = 0
        st.session_state.trading = 0
        st.session_state.upload = 0
        st.rerun()

    if st.button("Trade Page"):
        st.session_state.trading = 1
        st.session_state.show_login = 0
        st.session_state.buying = 0
        st.session_state.upload = 0
        st.rerun()

    if st.button("Upload Page"):
        st.session_state.upload = 1
        st.session_state.show_login = 0
        st.session_state.buying = 0
        st.session_state.trading = 0
        st.rerun()

# if buying is 1 show buying page
if st.session_state.buying == 1:
    buying_page.buying()

# if trading is 1 show trading page
if st.session_state.trading == 1: 
    buying_page.trading_in()

# upload page
if st.session_state.upload == 1: 
    upload_page()