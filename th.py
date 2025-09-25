class Cssstudent:
    stream = 'cse'

    def __init__(self, roll):
        self.roll = roll
        self.address = None

    def set_address(self, address):
        self.address = address

    def get_address(self):
        return self.address

add = Cssstudent(101)
add.set_address("kathmandu")
print("Address:", add.get_address())

a = Cssstudent(101)
b = Cssstudent(102)

print("a.stream:", a.stream)
print("b.stream:", b.stream)
print("a.roll:", a.roll)

print(Cssstudent.stream)

