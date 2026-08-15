class Avenger:

    def __init__(self, name, age, gender, super_power, weapon):
        self.name = name
        self.age = age
        self.gender = gender
        self.super_power = super_power
        self.weapon = weapon

    def display_info(self):
        print("=" * 40)
        print("Name        :", self.name)
        print("Age         :", self.age)
        print("Gender      :", self.gender)
        print("Super Power :", self.super_power)
        print("Weapon      :", self.weapon)
        self.is_leader()
        print()

    def is_leader(self):
        if self.name == "Captain America":
            print("Leader      : Yes")
        else:
            print("Leader      : No")


super_heroes = [
    "Captain America",
    "Iron Man",
    "Black Widow",
    "Hulk",
    "Thor",
    "Hawkeye"
]


captain = Avenger(
    "Captain America",
    105,
    "Male",
    "Super Strength",
    "Shield"
)

ironman = Avenger(
    "Iron Man",
    48,
    "Male",
    "Technology",
    "Armor"
)

blackwidow = Avenger(
    "Black Widow",
    35,
    "Female",
    "Superhuman",
    "Batons"
)

hulk = Avenger(
    "Hulk",
    49,
    "Male",
    "Unlimited Strength",
    "No Weapon"
)

thor = Avenger(
    "Thor",
    1500,
    "Male",
    "Super Energy",
    "Mjolnir"
)

hawkeye = Avenger(
    "Hawkeye",
    40,
    "Male",
    "Fighting Skills",
    "Bow and Arrows"
)


avengers = [
    captain,
    ironman,
    blackwidow,
    hulk,
    thor,
    hawkeye
]

print("Avengers Team\n")

for hero in avengers:
    hero.display_info()