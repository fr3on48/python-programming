from gym_management_classes import Member

#welcomeing the customer
class invalid_option(Exception):
    pass
gym_name = "Powerzone Gym"

welcome = f"Welcome to {gym_name}!\nWe are happy to see you."
print(welcome)

#members
members = []   

while True:
    
    print("\n=====Powerzone Menu=====")
    print("1. Register New Member ")
    print("2. View Members ")
    print("3. search Member")
    print("4. Exit")

    choice = input("Choose an option:")

    if choice == "1":
        name = input("enter member name : ")
        phone = input("enter phone number : ")
        age = input("enter member age: ")

        member = Member(name, phone, age)
        members.append(member)
        print("member registered successfully")  

    elif choice == "2":
        print("\nGym members:") 

        for member in members:
            member.display_member()

        print("Total members:", len(members))   


    elif choice == "3":
        search_name = input("enter member name to search: ")

        found = False

        for member in members:
            if member.name.lower() == search_name.lower():
                print("Member found!")
                member.display_member()
                found = True

        if found == False:
            print("Member not found!")
        
    elif choice == "4":

        print("Thank you for using powerzone gym!")
        break

    else:

        raise invalid_option(" invalid option ! ")         
