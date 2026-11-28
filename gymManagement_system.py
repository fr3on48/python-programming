from gym_management_classes import Member,Membership,Trainer, TrainingSession, Payment,GymClass,Attendance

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
training_sessions = []
payments = []
gym_classes = []
attendances_records = []    
while True:
    
    print("\n=====Powerzone Menu=====")
    print("1. Register New Member ")
    print("2. View Members ")
    print("3. Search Member")
    print("4. Register New Membership")
    print("5. VIEW all Memberships")
    print("6. Search Membership by member ID")
    print("7. Register New Trainer")
    print("8. View Trainers")
    print("9. Search Trainer")
    print("10. Register New Training Session")
    print("11. View Training Sessions")
    print("12. Search Training Session")
    print("13. Register New Payment")
    print("14. View All Payments")
    print("15. Search Payment by Membership ID")
    print("16. Register New Gym Class")
    print("17. View All Gym Classes")
    print("18. Search Gym Class")
    print("19. Register Attendance")
    print("20. View Attendance Records")
    print("21. Search Attendance by Member ID")
    print("22. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        member_id = input("enter member ID : ")
        name = input("enter member name : ")
        phone = input("enter phone number : ")
        age = input("enter member age: ")

        member = Member(member_id, name, phone, age)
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
        member_id = input("Enter member ID for the membership: ")

        membership_found = False

        for member in members:
            if member.member_id == member_id:
                membership_found = True
                
        if membership_found == True:
        membership_id = input("Enter membership ID: ")
        member_id = input("Enter member ID: ")
        plan_name = input("Enter plan name: ")
        duration = input("Enter duration in months: ")
        price = input("Enter price: ")

        membership = Membership(membership_id, member_id, plan_name, duration, price)
        memberships.append(membership)

        print("Membership added successfully!")

        else:
            print("Member ID not found. Please register the member first.")

    elif choice == "5":
        print("\nAll Memberships:")

        for membership in memberships:
            membership.display_membership()
        
        print("Total memberships:", len(memberships))

    elif choice == "6":
        search_member_id = input("Enter member ID to search for membership: ")

        found = False

        for membership in memberships:
            if membership.member_id == search_member_id:
                print("Membership found!")
                membership.display_membership()
                found = True

        if not found:
            print("Membership not found for the given member ID.")

    elif choice == "7":
        trainer_id = input("Enter trainer ID: ")
        name = input("Enter trainer name: ")
        phone = input("Enter trainer phone: ")
        specialization = input("Enter trainer specialization: ")

        trainer = Trainer(trainer_id, name, phone, specialization)
        trainers.append(trainer)

        print("Trainer registered successfully!")

    elif choice == "8":
        print("\nTrainers:")

        for trainer in trainers:
            trainer.display_trainer()

        print("Total trainers:", len(trainers))

    elif choice == "9":
        search_name = input("Enter trainer name to search: ")

        found = False

        for trainer in trainers:
            if trainer.name.lower() == search_name.lower():
                print("Trainer found!")
                trainer.display_trainer()
                found = True

        if not found:
            print("Trainer not found!")
    elidf choice == "10":
         member_id = input("Enter member ID:")

         member_found = False

        for member in members:
            if member.member_id == member_id:
                member_found = True

        trainer_id = input("Enter trainer ID:")

        trainer_found = False

        for trainer in trainers:
            if trainer.trainer_id == trainer_id:
                trainer_found = True

        if member_found == True and trainer_found == True:  
            
            session_id = input("Enter session ID: ")
            session_date = input("Enter session date (YYYY-MM-DD): ")
            session_time = input("Enter session time (HH:MM): ")
            end_time = input("Enter end time (HH:MM): ")
            status = input("Enter session status (Scheduled/Completed/Cancelled): ")

            session = TrainingSession(session_id, trainer_id, member_id, session_date, session_time, end_time, status)    

            training_sessions.append(session)

            print("Training session registered successfully!")
        else:
            print("Member ID or Trainer ID not found. Please register them first.")       

    elif choice == "11":
        print("\nTraining Sessions:")

        for session in training_sessions:
            session.display_session()

        print("Total training sessions:", len(training_sessions))
   

    elif choice == "12":
        search_member_id = input("Enter member ID to search for training sessions: ")

        found = False

        for session in training_sessions:
            if session.member_id == search_member_id:
                print("Training session found!")
                session.display_session()
                found = True

        if not found:
            print("No training sessions found for the given member ID.")             
    
    elif choice == "13":
        membership_id = input("Enter membership ID for the payment: ")

        membership_found = False

        for membership in memberships:
            if membership.membership_id == membership_id:
                membership_found = True
                break

        if membership_found:
            payment_id = input("Enter payment ID: ")
            amount = input("Enter payment amount: ")
            payment_date = input("Enter payment date (YYYY-MM-DD): ")

            payment = Payment(payment_id, membership_id, amount, payment_date)
            payments.append(payment)

            print("Payment registered successfully!")
        else:
            print("Membership ID not found. Please register the membership first.")
        
    elif choice == "14":
        print("\nAll Payments:")

        for payment in payments:
            payment.display_payment()

        print("Total payments:", len(payments))

    elif choice == "15":
        membership_id = input("Enter membership ID to search for payments: ")

        found = False

        for payment in payments:
            if payment.membership_id == membership_id:
                print("Payment found!")
                payment.display_payment()
                found = True

        if not found:
            print("No payments found for the given membership ID.")
    
    elif choice == "16":
        trainer_id = input("Enter trainer ID for the gym class: ")

        trainer_found = False

        for trainer in trainers:
            if trainer.trainer_id == trainer_id:
                trainer_found = True
        if trainer_found == True:
            class_id = input("Enter class ID: ")
            class_name = input("Enter class name: ")
            schedule = input("Enter class schedule: ")
            price = input("Enter class price: ")

            gym_class = GymClass(class_id, class_name, trainer_id, schedule, price)
            gym_classes.append(gym_class)

            print("Gym class registered successfully!")
        else:
            print("Trainer ID not found. Please register the trainer first.")

    elif choice == "17":
        print("\nAll Gym Classes:")

        for gym_class in gym_classes:
            gym_class.display_class()

        print("Total gym classes:", len(gym_classes))

    elif choice == "18":
        search_class_name = input("Enter class name:")

        found = False

        for gym_class in gym_classes:
            if gym_class.class_name.lower() == search_class_name.lower():
                print("Gym class found!")
                gym_class.display_class()
                found = True

        if not found:
            print("Gym class not found!")

    elif choice == "19":
        member_id = input("Enter member ID: ")

        member_found = False
        for member in members:
            if member.member_id == member_id:
                member_found = True
    
        class_id = input("Enter class ID: ")

        class_found = False
        for gym_class in gym_classes:
            if gym_class.class_id == class_id:
                class_found = True

        if member_found == True and class_found == True:
            attendance_id = input("Enter attendance ID: ")
            attendance_date = input("Enter attendance date (YYYY-MM-DD): ")
            status = input("Enter attendance status (Present/Absent): ")

            attendance = Attendance(attendance_id, member_id, class_id, attendance_date, status)
            attendances_records.append(attendance)

            print("Attendance registered successfully!")
        else:
            print("Member ID or Class ID not found. Please register them first.")

        elif choice == "20":
            print("\nAttendance Records:")

            for attendance in attendances_records:
                attendance.display_attendance()
            print("Total attendance records:", len(attendances_records))

        elif choice == "21":    
        search_member_id = input("Enter member ID : ")

            found = False

            for attendance in attendances_records:
                if attendance.member_id == search_member_id:
                    print("Attendance record found!")
                    attendance.display_attendance()
                    found = True

            if not found:
                print("No attendance records found for the given member ID.")
        elif choice == "22":
            
            print("Thank you for using powerzone gym!")
            break

        else:

            raise invalid_option(" invalid option ! ")   

