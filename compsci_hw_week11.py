class Human:
    def __init__(self, age: int, height: float, first_name: str, last_name: str):
        self._age = age
        self._first_name = first_name
        self._last_name = last_name
        self._height = height

    def get_name(self):
        return f"{self._first_name} {self._last_name}"

    def get_height(self):
        return self._height

    def get_age(self):
        return self._age

a = Human(24, 174, "Annie", "Areyouokay")
b = Human(16, 150, "Burp", "Loudly")
c = Human(40, 287, "Corn", "Cob")
d = Human(19, 170, "Diggory", "Cedric")
e = Human(56, 20, "Extremely", "Short")
f = Human(40, 150, "Felix", "Ashbee")
g = Human(89, 167, "George", "Cooper")
h = Human(80, 180, "Homo", "Sapiens")
i = Human(65, 134, "Im", "Tiredofmakingnewnames")
j = Human(32, 120, "Jeremy", "Jeremiah")

humans = [a, b, c, d, e, f, g, h, i, j]

with open("Database.txt", "a") as file:
    for human in humans:
        line = f"{human.get_age()}, {human.get_height()}, {human.get_name()}\n"
        file.write(line)

def load_database(filename="Database.txt"):
    with open(filename, "r") as file:
        for line in file:
            variables = line.strip().split(", ")
            database.append((int(variables[0]), float(variables[1]), variables[2]))

    return database

def sort_database():
    for i in range(len(database)):
        minimum = i
        for j in range(i + 1, len(database)):
            if database[j] < database[minimum]:
                minimum = j
            temp = database[i]
            database[i] = database[minimum]
            database[minimum] = temp

    return database

def search_database(target):
    pass

database = []

print(load_database())
print(sort_database())
