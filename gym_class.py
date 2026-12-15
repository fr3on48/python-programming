class GymClass:
    """Represent a gym class , its trainer , schedule , and price"""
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

    def update_schedule(self, new_schedule):
        if new_schedule:
            self.schedule = new_schedule
            return True
        return False

    def update_price(self, new_price):
        if new_price >= 0:
            self.price = new_price
            return True
        return False        

