class Member:
     """Represent a gym member and manage their personal information."""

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

     def update_phone(self, new_phone):
            if new_phone:
                self.phone = new_phone
                return True
            return False

     def update_age(self, new_age):
            if new_age > 0:
                self.age = new_age
                return True
            return False    