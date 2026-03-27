class Humanity:
    def __init__(self, name, population):
        # Атрибути (характеристики)
        self.name = name
        self.population = population
        self.culture_level = 0

    # Метод (дія)
    def develop(self):
        self.culture_level += 1
        print(f"{self.name} розвивається! Рівень культури: {self.culture_level}")

    # Метод (дія)
    def show_info(self):
        print(f"Назва: {self.name}, Населення: {self.population} осіб")

# Створюємо об'єкт (екземпляр класу)
our_world = Humanity("Земляни", 8000000000)

# Викликаємо методи
our_world.show_info()
our_world.develop()
our_world.develop()