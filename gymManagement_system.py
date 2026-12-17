from member import Member
from membership import Membership
from trainer import Trainer
from payment import Payment
from gym_class import GymClass

#welcomeing the customer
class invalid_option(Exception):
    pass
gym_name = "Powerzone Gym"

welcome = f"Welcome to {gym_name}!\nWe are happy to see you."
print(welcome)

#members
members = []   
memberships = []
trainers = []
payments = []
gym_classes = []

def save_members():
    """Save all registered members to the members.txt file"""
    try:
        with open("members.txt", "w") as file:
            for member in members:
                file.write(
                    f"{member.member_id},{member.name},{member.phone},{member.age}\n"
                )
        print("Members saved successfully ")

    except IOError:
        print("Error occurred while saving members to file.")    



def load_members():
    """Load previously saved members from the members.txt file """
    try:
        with open("members.txt", "r") as file:
            for line in file:
                data = line.strip().split(",")

                member = Member(
                    data[0],
                    data[1],
                    data[2],
                    int(data[3])
                )

                members.append(member)

        print("Members loaded from members.txt")

    except FileNotFoundError:
        print("No existing members file found.")
load_members()

#main menu : handles user choices and gym management operations
while True:
    
    print("\n=====Powerzone Menu=====")
    print("1. Register New Member ")
    print("2. View Members ")
    print("3. Search Member")
    print("4. Manage Memberships")
    print("5. Manage Trainers")
    print("6. Manage Payments")
    print("7. Manage Gym Classes")
    print("8. View Dashboard")
    print("9. View Reports")
    print("10. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        member_id = input("enter member ID : ")

        member_found = False

        for member in members:
            if member.member_id == member_id:
                member_found = True
                break

        if member_found:
            print("Member ID already exists. Please use a different ID.")
        else:
            name = input("enter member name : ")
            phone = input("enter phone number : ")       
            try:
                age = int(input("enter member age : "))

                if age <= 0:
                    print("Age must be a positive integer.")
                else:
                    member = Member(member_id, name, phone, age)
                    members.append(member)

                    print("Member registered successfully!")
            except ValueError:
                print("Invalid age input. Please enter a valid integer for age.")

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
        print("\nMembership Management:")
        print("1. Register New Membership")
        print("2. View Memberships")
        print("3. Search Membership")
        print("4. Back to Main Menu")

        membership_choice = input("Enter your choice: ").strip()

        if membership_choice == "1":
            member_id = input("Enter member ID: ")

            member_found = False

            for member in members:
                if member.member_id == member_id:
                    member_found = True
                    break 
            if not member_found:
                print("Member ID not found. Please register the member first.")
            else:
                membership_id = input("Enter membership ID: ")

                membership_exists = False

                for membership in memberships:
                    if membership.membership_id == membership_id:
                        membership_exists = True
                        break

                if membership_exists:
                    print("Membership ID already exists. Please use a different ID.")
                else:
                    plan_name = input("Enter plan name: ")
                    duration = input("Enter duration (in months): ")
                    try:
                        price = float(input("Enter price: "))

                        membership = Membership(membership_id, member_id, plan_name, duration, price)
                        memberships.append(membership)
                        print("Membership registered successfully!")
                    except ValueError:
                        print("Invalid price input. Please enter a valid number for price.")

        elif membership_choice == "2":
            print("\nAll Memberships:")

            for membership in memberships:
                membership.display_membership()

            print("Total memberships:", len(memberships))

        elif membership_choice == "3":
            search_member_id = input("Enter member ID to search for memberships: ")

            found = False

            for membership in memberships:
                if membership.member_id == search_member_id:
                    print("Membership found!")
                    membership.display_membership()
                    found = True

            if not found:
                print("No memberships found for the given member ID.")

        elif membership_choice == "4":
            break

        else:
            print("Invalid option! Please try again.")    

    elif choice == "5":
        print("\nTrainer Management:")
        print("1. Register New Trainer")
        print("2. View Trainers")
        print("3. Search Trainer")
        print("4. Back to Main Menu")

        trainer_choice = input("Enter your choice: ").strip()

        if trainer_choice == "1":
            trainer_id = input("Enter trainer ID: ")

            trainer_found = False

            for trainer in trainers:
                if trainer.trainer_id == trainer_id:
                    trainer_found = True
                    break

            if trainer_found:
                print("Trainer ID already exists. Please use a different ID.")
            else:
                name = input("Enter trainer name: ")
                phone = input("Enter phone number: ")
                specialization = input("Enter specialization: ")

                trainer = Trainer(trainer_id, name, phone, specialization)
                trainers.append(trainer)

                print("Trainer registered successfully!")

        elif trainer_choice == "2":
            print("\nAll Trainers:")

            for trainer in trainers:
                trainer.display_trainer()

            print("Total trainers:", len(trainers))

        elif trainer_choice == "3":
            search_trainer_id = input("Enter trainer ID to search: ")

            found = False

            for trainer in trainers:
                if trainer.trainer_id == search_trainer_id:
                    print("Trainer found!")
                    trainer.display_trainer()
                    found = True

            if not found:
                print("Trainer not found!")

        elif trainer_choice == "4":
            break

        else:
            print("Invalid option! Please try again.")         
    
    elif choice == "6":

        while True:
            print("\nPayment Management:")
            print("1. Register New Payment")
            print("2. View Payments")
            print("3. Search Payment")
            print("4. Back to Main Menu")

            payment_choice = input("Enter your choice: ").strip()

            if payment_choice == "1":
                membership_id = input("Enter membership ID for the payment: ")

                membership_found = False

                for membership in memberships:
                    if membership.membership_id == membership_id:
                        membership_found = True
                        break

                if not membership_found:
                    print("Membership ID not found. Please register the member first.")
                else:
                    payment_id = input("Enter payment ID: ")

                    payment_exists = False

                    for payment in payments:
                        if payment.payment_id == payment_id:
                            payment_exists = True
                            break

                    if payment_exists:
                        print("Payment ID already exists. Please use a different ID.")
                    else:
                        try:
                            amount = float(input("Enter payment amount: "))
                            date = input("Enter payment date (YYYY-MM-DD): ")
                            payment_method = input("Enter payment method (cash, card, online): ")

                            payment = Payment(payment_id, membership_id, amount, date, payment_method)
                            payments.append(payment)

                            print("Payment registered successfully!")
                        except ValueError:
                            print("Invalid amount input. Please enter a valid number for amount.")

            elif payment_choice == "2":
                print("\nAll Payments:")

                for payment in payments:
                    payment.display_payment()

                print("Total payments:", len(payments))

            elif payment_choice == "3":
                membership_id = input("Enter membership ID to search: ")

                found = False

                for payment in payments:
                    if payment.membership_id == membership_id:
                        print("Payment found!")
                        payment.display_payment()
                        found = True

                if not found:
                    print("Payment not found!")

            elif payment_choice == "4":
                break

            else:
                print("Invalid option! Please try again.")
    
    elif choice == "7":

        while True:
            print("\nGym Class Management:")
            print("1. Register New Gym Class")
            print("2. View Gym Classes")
            print("3. Search Gym Class")
            print("4. Back to Main Menu")

            class_choice = input("Enter your choice: ").strip()

            if class_choice == "1":
                trainer_id = input("Enter trainer ID: ")

                trainer_found = False

                for trainer in trainers:
                    if trainer.trainer_id == trainer_id:
                        trainer_found = True
                        break

                if not trainer_found:
                    print("trainer not found. register the trainer first")
                else:
                    class_id = input("Enter class ID")

                    class_found = False

                    for gym_class in gym_classes:
                        if gym_class.class_id == class_id:
                            class_found = True
                            break

                    if class_found:
                        print("class already exists , please choose a different ID.")
                    else:
                        class_name = input("Enter class name")
                        schedule = input("enter schedule")

                        try:
                            price = float(input("enter class price:"))

                            if price < 0:
                                print("price cannot be negative")

                            elif not class_name or not schedule:
                                print("all ffields are required")      
                            else:
                                gym_class = GymClass(class_id, class_name , trainer_id , schedule , price)
                                gym_classes.append(gym_class)
                                print("Gym class registered successfully")

                        except ValueError:
                            print("invalid price, enter a number please")       
            elif class_choice == "2":
                print("\nAll Gym Classes:")

                for gym_class in gym_classes:
                    gym_class.display_class()

                print("Total gym classes:", len(gym_classes))

            elif class_choice == "3":
                search_class_name = input("Enter class name: ")

                found = False

                for gym_class in gym_classes:
                    if gym_class.class_name.lower() == search_class_name.lower():
                        gym_class.display_class()
                        found = True

                if not found:
                    print("Gym class not found!")

            elif class_choice == "4":
                break

            else:
                print("Invalid choice. Please try again.")


    elif choice == "8":
        print("\n=====Dashboard=====")
        print("Total Members:", len(members))
        print("Total Memberships:", len(memberships))
        print("Total Trainers:", len(trainers))
        print("Total Payments:", len(payments))
        print("Total Gym Classes:", len(gym_classes))

    elif choice == "9":
        print("\n Powerzone Gym Report")

        print("Members Report:")
        for member in members:
            print(member.member_id, "-", member.name)

        print("Total Members:", len(members))

        print("\nMemberships Report:")
        for membership in memberships:
            print("Membership ID:", membership.membership_id)
            print("Member ID:", membership.member_id)
            print("Plan Name:", membership.plan_name)
            print("Price:", membership.price)

        print("Total Memberships:", len(memberships))

        print("\nTrainers Report:")
        for trainer in trainers:
            print("Trainer ID:", trainer.trainer_id)

        print("Total Trainers:", len(trainers))

        print("\nPayment Report:")
        for payment in payments:
            payment.display_payment()

        print("\nGYM Classes Report:")

        for gym_class in gym_classes:
            gym_class.display_class()

        print("Total Gym Classes:", len(gym_classes))        

    elif choice == "10":
        save_members()
        print("Thank you for using PowerZone Gym!")
        break

    else:
        print("Invalid option! Please try again.")