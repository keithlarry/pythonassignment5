class Superhero:
    def __init__(self, name, alias, powers, power_level, origin):
        self.name = name
        self.alias = alias
        self.powers = powers  
        self.power_level = power_level
        self.origin = origin

    def introduce(self):
        print(f"I am {self.alias}, also known as {self.name} from {self.origin}.")
        print(f"My power level is {self.power_level}.")

    def use_power(self):
        print(f"{self.alias} uses their powers:")
        for power in self.powers:
            print(f" - {power}")

class NinjaHero(Superhero):
    def __init__(self, name, alias, powers, power_level, origin, ninja_rank):
        super().__init__(name, alias, powers, power_level, origin)
        self.ninja_rank = ninja_rank

    def use_power(self):
        print(f"{self.alias}, the {self.ninja_rank}, activates their jutsu techniques!")
        for power in self.powers:
            print(f" >> {power} unleashed!")

naruto = NinjaHero(
    name="Naruto",
    alias="Uzumaki",
    powers=["Rasengan", "Shadow Clone Jutsu", "Sage Mode"],
    power_level="S Class",
    origin="Konoha Village",
    ninja_rank="Hokage"
)

naruto.introduce()
naruto.use_power()
