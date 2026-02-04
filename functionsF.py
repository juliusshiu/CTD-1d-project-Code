
datafile='Data.txt'
import user

#Existing User ------------------------------------------------------------------------------------------------------------------------------
def UsernameChecker(usinput) :
    #if blank
    if usinput=="" :
        errorCode=3 
        userdata=[]
    
    #if have input
    else :
        with open(datafile) as d : 
            for dataline in d :
                userdata=dataline.split(",")
                if usinput==userdata[0] :
                    errorCode=0 #if username matches return error code 0
                    break
                
                errorCode=1 #no username then error code will be set to 1
                userdata=[]

        d.close()
    return errorCode,userdata


def PasswordChecker(userError,userdata,pwinput) :
    #if username no error
    if userError==0 :
        #if blank
        if pwinput=="" :
            errorCode=3

        #if have input
        else :
            if pwinput==userdata[1]:
                errorCode=0 #if password matches return error code 0   
            else :
                errorCode=1
    else :
        errorCode=1

    return errorCode

#New User ------------------------------------------------------------------------------------------------------------------------------

def NameReg(nameInput) :
    if nameInput.isalpha() :
        errorCode=0
    elif nameInput=="" :
        errorCode=3
    else :
        errorCode=1 #name not alphabet all

    return errorCode

def PasswordReq(pwinput) :
    digitCounter=0

    if pwinput=="" :
        errorCode=3

    elif len(pwinput)<8 or pwinput.isalnum():
        errorCode=1

    else :
        for item in pwinput :
            if item.isnumeric() :
                digitCounter+=1
        
        if digitCounter<2 :
            errorCode=2
            
        else :
            errorCode=0

    
    return errorCode

def UsernameReg(usinput) :
    
    if usinput=="" :
        errorCode="empty"

    elif usinput.isalnum()==False:
        errorCode="Username must not contain special characters!"

    else :
        with open(datafile) as d : 
            for dataline in d :
                userdata=dataline.split(",")
                if usinput==userdata[0] :
                    errorCode="Username is taken!"
                    break
                else :
                    errorCode="pass"
        d.close()        
    return errorCode


def Registration(datainput) :
    newUser=','.join((str(atribute) for atribute in datainput.__dict__.values()))+"\n"

    with open(datafile,"a") as d :
        d.write(newUser)
    
    d.close