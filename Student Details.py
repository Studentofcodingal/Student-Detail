class CSSStudent:
    stream = 'csc'
    def __init__(self, roll):
        self.roll = roll

    def setAddress(self, address):
        self.address = address

    def getAddress(self):
        return self.address

add = CSSStudent(110)
add.setAddress("R 14/D, Bangladesh")
print(add.getAddress())

a = CSSStudent(110)
b = CSSStudent(101)

print(a.stream)
print(b.stream)
print(a.roll)

print(CSSStudent.stream)