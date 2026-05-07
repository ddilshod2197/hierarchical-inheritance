class Animal:
    def __init__(self, name):
        self.name = name

    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        return "Woof!"

class Cat(Animal):
    def sound(self):
        return "Meow!"

class DogOwner(Animal):
    def __init__(self, name, dog_name):
        super().__init__(name)
        self.dog_name = dog_name

    def sound(self):
        return f"{super().sound()} {self.dog_name} says Woof!"

class CatOwner(Animal):
    def __init__(self, name, cat_name):
        super().__init__(name)
        self.cat_name = cat_name

    def sound(self):
        return f"{super().sound()} {self.cat_name} says Meow!"

class Grandfather(Animal):
    def __init__(self, name):
        super().__init__(name)

    def sound(self):
        return f"{super().sound()} {self.name} says I'm a grandfather!"

class GrandfatherOfDogOwner(Grandfather, DogOwner):
    def __init__(self, name, dog_name):
        Grandfather.__init__(self, name)
        DogOwner.__init__(self, name, dog_name)

    def sound(self):
        return f"{super().sound()} {self.dog_name} says Woof!"

class GrandfatherOfCatOwner(Grandfather, CatOwner):
    def __init__(self, name, cat_name):
        Grandfather.__init__(self, name)
        CatOwner.__init__(self, name, cat_name)

    def sound(self):
        return f"{super().sound()} {self.cat_name} says Meow!"

# Hierarchical inheritance misolida quyidagilar mavjud:
# - Animal (bosh klass)
# - Dog va Cat (Animal kabi klasslar)
# - DogOwner va CatOwner (Dog va Cat klasslaridan meros qabul qiladi)
# - Grandfather (Animal kabi klass)
# - GrandfatherOfDogOwner va GrandfatherOfCatOwner (Grandfather va DogOwner/CatOwner klasslaridan meros qabul qiladi)
```

Kodda quyidagilar mavjud:
- `Animal` klassi bosh klassdir.
- `Dog` va `Cat` klasslari `Animal` klassidan meros qabul qiladi.
- `DogOwner` va `CatOwner` klasslari `Dog` va `Cat` klasslaridan meros qabul qiladi.
- `Grandfather` klassi `Animal` klassidan meros qabul qiladi.
- `GrandfatherOfDogOwner` va `GrandfatherOfCatOwner` klasslari `Grandfather` va `DogOwner`/`CatOwner` klasslaridan meros qabul qiladi.
