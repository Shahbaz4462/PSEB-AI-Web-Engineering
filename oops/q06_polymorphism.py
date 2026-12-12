# PSEB AI Web Engineering - OOP
# Q6: Polymorphism (method overriding)
# Muhammad Shahbaz - IUB (SE 4M)
#
# Polymorphism means "many forms". The same method name speak()
# behaves differently for Dog and Cat objects.

class Animal:
    def speak(self):
        print("Animal makes a sound")


class Dog(Animal):
    def speak(self):
        print("Dog says: Woof Woof")


class Cat(Animal):
    def speak(self):
        print("Cat says: Meow Meow")


if __name__ == "__main__":
    animals = [Animal(), Dog(), Cat()]

    # same method call, different output for each object
    for animal in animals:
        animal.speak()
