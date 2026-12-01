class Member:
    def __init__(self, name, mtype, fee):
        self.name = name
        self.mtype = mtype
        self.fee = fee

    def display_details(self):
        print("Member Name:", self.name)
        print("Membership Type:", self.mtype)
        print("Annual Fee:", self.fee)
        print("------------------------")


class Gym:
    def __init__(self):
        self.members = []

    def add_member(self, member):
        self.members.append(member)
        print("Member added successfully!")

    def display_all_members(self):
        if len(self.members) == 0:
            print("No members registered.")
        else:
            print("\n--- Registered Gym Members ---")
            for member in self.members:
                member.display_details()


# Main program
gym = Gym()

n = int(input("Enter number of members: "))

for i in range(n):
    print("\nEnter details of member", i + 1)

    name = input("Enter member name: ")

    mtype = input(
        "Enter membership type (Gold/Silver/Bronze): "
    ).capitalize()

    fee = float(input("Enter annual fee: "))

    member = Member(name, mtype, fee)
    gym.add_member(member)

gym.display_all_members()
