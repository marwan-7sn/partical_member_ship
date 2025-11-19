
#admins list 

from os import remove


admins=["marwan","mohamed","soha","haroon","⭐ asya"]


#login 

name = input("please enter your name ? \n").lower()

# if name in admin 


if name in admins :
    print (f"hello {name} welcome back \n")
    
    option= input ("delete or rename ").strip().lower()
    # option choice
    
    if option == "rename" :
        newname=input("enter your new name ? \n").strip()
        admins[admins.index(name)]=newname
        print(f"\n -> {option} ")
        print(f"-> {admins} \n")


    # elife choice 
    
    
    elif option == "delete" :
        admins.remove(name)

        print(f"\n name deleted")

        print(f"\n {admins} \n")
     
    
    #wrong option
    
    
    
    else :
        print(" -> wrong option")

else :
    print("you are not admin ❌")