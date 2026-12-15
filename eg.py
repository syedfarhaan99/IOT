print("Hello world")   
class employee:
    def __init__(self,name):
        self.name = name
    def show(self):
        print(f"The Name is {self.name}")

e = employee("Syed Farhaan Moazam")
print(e.name)
