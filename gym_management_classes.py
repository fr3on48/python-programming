class Member:

    def __init__(self, name , phone, age):
        self.name = name
        self.phone = phone
        self.age = age

    def display_member(self):
        print("Name:", self.name)
        print("Phone:", self.phone)
        print("Age:", self.age)    