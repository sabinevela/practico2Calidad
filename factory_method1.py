class Dog:
    def speak(self):
        return "Woof!"


class Cat:
    def speak(self):
        return "Meow!"


class AnimalFactory:
    def create_animal(self, animal_type):
        if animal_type == "Dog":
            return Dog()
        elif animal_type == "Cat":
            return Cat()
        else:
            raise ValueError("Tipo de animal desconocido")


factory = AnimalFactory()
dog = factory.create_animal("Dog")
cat = factory.create_animal("Cat")

print(dog.speak())  # Output: Woof!
print(cat.speak())  # Output: Meow!