class Trainer:
    """Represent a gym trainer and manage their specialization."""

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

    def update_phone(self, new_phone):
        if new_phone:
            self.phone = new_phone
            return True
        return False

    def update_specialization(self, new_specialization):
        if new_specialization:
            self.specialization = new_specialization
            return True
        return False        
