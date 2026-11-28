class Member:

    def __init__(self,member_id, name, phone, age):
        self.member_id = member_id
        self.name = name
        self.phone = phone
        self.age = age

    def display_member(self):
        print("Member ID:", self.member_id)
        print("Name:", self.name)
        print("Phone:", self.phone)
        print("Age:", self.age)    

class Membership:
    def __init__(self, membership_id, member_id, plan_name, duration, price):
        self.membership_id = membership_id
        self.member_id = member_id
        self.plan_name = plan_name
        self.duration = duration
        self.price = price

    def display_membership(self):
        print("Membership ID:", self.membership_id)
        print("Member ID:", self.member_id)
        print("Plan Name:", self.plan_name)
        print("Duration:", self.duration)
        print("Price:", self.price)

class Trainer:
    def __init__(self, trainer_id, name, phone, specialization):
        self.trainer_id = trainer_id
        self.name = name
        self.phone = phone
        self.specialization = specialization

    def display_trainer(self):
        print("Trainer ID:", self.trainer_id)
        print("Name:", self.name)
        print("Phone:", self.phone)
        print("Specialization:", self.specialization)

class TrainingSession:
    def __init__(self, session_id, trainer_id, member_id, date, time):
        self.session_id = session_id
        self.trainer_id = trainer_id
        self.member_id = member_id
        self.session_date = session_date
        self.session_time = session_time
        self.end_time = end_time
        self.status = status

    def display_session(self):
        print("Session ID:", self.session_id)
        print("Trainer ID:", self.trainer_id)
        print("Member ID:", self.member_id)
        print("Session Date:", self.session_date)
        print("Session Time:", self.session_time)
        print("End Time:", self.end_time)
        print("Status:", self.status)

class Payment:
    def __init__(self, payment_id, membership_id, amount, payment_date, payment_method):
        self.payment_id = payment_id
        self.membership_id = membership_id
        self.amount = amount
        self.payment_date = payment_date
        self.payment_method = payment_method

    def display_payment(self):
        print("Payment ID:", self.payment_id)
        print("Membership ID:", self.membership_id)
        print("Amount:", self.amount)
        print("Payment Date:", self.payment_date)
        print("Payment Method:", self.payment_method)

class GymClass:
    def __init__(self, class_id, class_name, trainer_id, schedule, price):
        self.class_id = class_id
        self.class_name = class_name
        self.trainer_id = trainer_id
        self.schedule = schedule
        self.price = price

    def display_class(self):
        print("Class ID:", self.class_id)
        print("Class Name:", self.class_name)
        print("Trainer ID:", self.trainer_id)
        print("Schedule:", self.schedule)
        print("Price:", self.price)

class Attendance:
    def __init__(self, attendance_id, member_id, class_id, attendance_date, status):
        self.attendance_id = attendance_id
        self.member_id = member_id
        self.class_id = class_id
        self.attendance_date = attendance_date
        self.status = status

    def display_attendance(self):
        print("Attendance ID:", self.attendance_id)
        print("Member ID:", self.member_id)
        print("Class ID:", self.class_id)
        print("Attendance Date:", self.attendance_date)
        print("Status:", self.status)
        
    