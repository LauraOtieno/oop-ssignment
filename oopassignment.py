# Smartphone base class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.__storage = storage  # encapsulated (private)

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... 📞")

    def get_storage(self):
        return self.__storage

    def add_storage(self, amount):
        self.__storage += amount
        print(f"Storage upgraded! Total storage: {self.__storage}GB")


# Inheritance Example
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)
        self.gpu = gpu

    def play_game(self, game):
        print(f"{self.brand} {self.model} with {self.gpu} is playing {game} 🎮")


# Usage
phone1 = Smartphone("Samsung", "S24", 128)
phone1.call("+123456789")
print("Storage:", phone1.get_storage())
phone1.add_storage(64)

gaming_phone = GamingPhone("Asus", "ROG 7", 256, "Adreno 740")
gaming_phone.play_game("Call of Duty")
