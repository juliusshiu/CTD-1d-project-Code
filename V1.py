import streamlit as st
import functionsF as F
import user as Us

def logging():
    usernameAuth=""
    passwordAuth=""
    noError=False
    st.session_state['userObject'] = None



# initialize for login page
    if "loginPageState" not in st.session_state :
        st.session_state.loginPageState=0


    #LOGIN PAGE ------------------------------------------------------------------------------------------------------------------------------ LOGIN PAGE
    if st.session_state.loginPageState==0 :

        st.title("Login")

        usernameAuth=st.text_input("",placeholder="Username",label_visibility="hidden")
        loginUserData=F.UsernameChecker(usernameAuth)
        loginUserError=loginUserData[0]
        userdata=loginUserData[1]

        passwordAuth=st.text_input("",placeholder="Password",label_visibility="collapsed",type="password")
        loginPassError=F.PasswordChecker(loginUserError,userdata,passwordAuth)
        

    #Guest or Register------------------------------------------------------------------------------------------------------------------------------

        col1,col2,col3 = st.columns([0.5,1,1],vertical_alignment="center")
        with col1 : 
            st.write("No Account?")
        with col2 :
            if st.button("Register Here",width="stretch") :
                st.session_state.loginPageState=1
                st.session_state.show_login = 1
                st.session_state.trading = 0
                st.session_state.upload = 0
                st.session_state.buying = 0
                st.rerun()
        with col3 :
            if st.button("Continue as Guest",width="stretch") :
                st.session_state['userObject']=None
                # link to buying page*****************************************
                st.session_state.show_login = 0
                st.session_state.trading = 0
                st.session_state.upload = 0
                st.session_state.buying = 1
                st.rerun()

    #Error Checking
        if loginUserError==0 and loginPassError==0 :
            noError=True    


    #Login Button ------------------------------------------------------------------------------------------------------------------------------
        buttonClick=st.button("Login",width="stretch")
        if buttonClick and noError==True:
            name=userdata[2]
            credit=float(userdata[3])
            item=list(userdata[4])
            cart= list(userdata[5])
            member=bool(userdata[6])
            
            st.session_state['userObject']=Us.user(usernameAuth,passwordAuth,name,credit,item,cart,member)
            #pass on to store page with username object value***********************************************************************************
            st.session_state.show_login = 0
            st.session_state.buying = 1
            st.rerun()
        
            
        elif buttonClick and noError==False :
            if loginPassError==1 or loginUserError==1 :
                st.error("Incorrect UsernamDe or Password!")
            
            else :
                if loginPassError==3 :
                    st.error("Please enter your username!")
                if loginPassError==3 :
                    st.error("Please enter your password!")



    #REGISTRATION PAGE ------------------------------------------------------------------------------------------------------------------------------ REGISTRATION PAGE

    elif st.session_state.loginPageState==1:

        st.title("Register")

    #Enter Name
        col1,col2 = st.columns([1,1],vertical_alignment="center")
        with col1 : 
            fName=st.text_input("",placeholder="First Name",label_visibility="hidden")
            alphErrorA=F.NameReg(fName)

        with col2 :
            lName=st.text_input("",placeholder="Last Name",label_visibility="hidden")
            alphErrorB=F.NameReg(fName)

    #Check Name alphabet
        if alphErrorA==1 or alphErrorB==1 :
            st.error("Name must be all letters!")


    #Enter Username ------------------------------------------------------------------------------------------------------------------------------
        usernameCreate=st.text_input("",placeholder="Username",label_visibility="collapsed")
        userError=F.UsernameReg(usernameCreate)
        if userError!="pass" and userError!="empty" :
            st.error(userError)

    #Enter Password
        passwordCreate=st.text_input("",placeholder="Password",label_visibility="collapsed",type="password")
        pwError=F.PasswordReq(passwordCreate)
        if pwError!=0 and pwError!=3:
            st.error("Password must be at least 8 characters long and include at least 2 digits and 1 special character!")

    #Password Reconfirm
        passwordReconfirm=st.text_input("",placeholder="Reconfirm Password",label_visibility="collapsed",type="password")

        if passwordReconfirm!=passwordCreate and pwError==0:
            st.error("Password does not match!")

    #Check all errors
        if userError=="pass" and pwError==0 and alphErrorA==0 and alphErrorB==0 :
            noError=True

    #Register Button ------------------------------------------------------------------------------------------------------------------------------
        RegisterClick=st.button("Register",width="stretch")

        if RegisterClick and noError==True:
            newUser=Us.user(usernameCreate,passwordCreate,fName+" "+lName,0,0,0,True)
            F.Registration(newUser)
            st.session_state['userObject']=Us.user(usernameCreate,passwordCreate,fName+" "+lName,0,0,0,True)
            st.session_state.buying = 1
            st.session_state.show_login = 0
            st.session_state.trading = 0
            st.session_state.upload = 0
            st.rerun()

        elif RegisterClick and noError==False :
            if alphErrorA==3 or alphErrorB==3 :
                st.error("Please enter your name!")

            if userError=="empty" :
                st.error("Please enter a username!")

            if pwError==3 :
                st.error("Please enter a password!")
                
        if st.button("Back to Login page"):
            st.session_state.loginPageState=0
            st.rerun()

            
    else :
        st.title("Guest")