class cat:
    def __init__(self, name, age):
        self.name = name 
        self.age  = age
def info(self):
    print(f"i am a cat. my name is,{self.name},. i am ,{self.age} years old.")
    def make_sound(self):
        print("meow")
class dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
def info(self):
    print(f"i am a dog. my name is {self.name}. i am {self.age} years old.")
def make_sound(self):
    print("bark")
cat1 = cat("evil larry", 7)
dog1 = dog("tyson", 9)
for animal in (cat1, dog1):
    animal.make_sound()
    animal.info()
        
        