class Membership:
    """Represent a gym membership and manage its details."""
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

    def update_plan(self, new_plan_name):
        if new_plan_name:
            self.plan_name = new_plan_name
            return True
        return False

    def update_duration(self, new_duration):
        if new_duration > 0:
            self.duration = new_duration
            return True
        return False        
