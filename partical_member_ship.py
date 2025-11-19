
#admins list 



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
    status=input("you are not admin ❌ ,do you want me to add you (yes or no) ? \n").strip().lower()
    if status == "yes" :
        admins.append(name)
        print("\n you have been added")
        print(f'\n -> {admins} \n')

    else :
        print("ok,you are not added")
