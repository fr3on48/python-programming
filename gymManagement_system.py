#welcomeing the customer
gym_name = "Powerzone Gym"

welcome = f"Welcome to {gym_name}!\nWe are happy to see you."
print(welcome)

#members
members = []   

while true:
    
    print("\n=====Powerzone Menu=====")
    print("1. Register New Member ")
    print("2. View Members ")
    print("3. search Member")
    print("3. Exit")

    choice = input("Choose an option:")

    if choice == "1":
        name = input("enter member name : ")
        phone = input("enter phone number : ")
        age = input("enter member age: ")

        members.append({
            "name": name,
            "phone" : phone,
            "age" : age
        })
        print("member registered successfully")  

    elif choice == "2":
        print("\nGym members:") 

        for member in members:
            print("Name:",member["name"])
            print("phone", member["phone"])
            print("age", member["age"])

        print("Total members:", len(members))   


    elif choice == "3":
        search_name = input("enter member name to search: ")

        found = False

        for member in members:
            if member["name"].lower() == search_name.lower():
                print("Member found!")
                print("name:" , member["name"])
                print("phone:", member["phone"])
                print("Age :",member["age"])
                found = True

        if found == False:
            print("Member not found!")
        

    else:
        print("Invalid option")           
