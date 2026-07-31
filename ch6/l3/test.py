class Animal:
    def __init__(self, limbs: int, species: str, name: str) -> None:
        self.limbs = limbs
        self.__species = species
        self.__name = name

    def get_name(self):
        return self.__name

    def get_species(self):
        return self.__species

class Dog(Animal):
    def __init__(self, limbs: int, species: str, name: str, breed: str) -> None:
        super().__init__(limbs, species, name)
        self.__breed = breed

    def get_breed(self):
        return self.__breed

    def is_mans_best_friend(self):
        return True

class Cat(Animal):
    def __init__(self, limbs: int, species: str, name: str, num_lives_left: int) -> None:
        super().__init__(limbs, species, name)
        self.__num_lives_left = num_lives_left

    def get_num_lives_left(self) -> int:
        return self.__num_lives_left

    def has_nine_lives(self):
        if self.get_num_lives_left() == 9:
            return True
        return False

odie = Dog(4, "dog", "Odie", "Dalmation")
garfield = Cat(4, "cat", "Garfield", 9)
print(f"{odie.get_name()} is a {odie.get_breed()} {odie.get_species()}.")
print(garfield.get_name())
print(garfield.has_nine_lives())
print(odie.is_mans_best_friend())
print(garfield.__num_lives_left())