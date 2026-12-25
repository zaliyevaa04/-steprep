import random


class Cat:
    def __init__(self, name):
        self.name = name
        self.gladness = 50  # Уровень счастья
        self.satiety = 50  # Уровень сытости
        self.energy = 50  # Уровень энергии
        self.alive = True  # Статус жизни

    def to_eat(self):
        print("Время покушать 🐟")
        self.satiety += 20
        self.gladness += 5
        self.energy += 5

    def to_sleep(self):
        print("Время поспать 💤")
        self.energy += 25
        self.satiety -= 10
        self.gladness += 5

    def to_play(self):
        print("Время поиграть с клубком 🧶")
        self.gladness += 20
        self.energy -= 15
        self.satiety -= 15

    def is_alive(self):
        if self.satiety <= 0:
            print(f"{self.name} очень проголодался и ушёл искать еду...")
            self.alive = False
        elif self.gladness <= 0:
            print(f"У {self.name} депрессия...")
            self.alive = False
        elif self.energy <= 0:
            print(f"{self.name} полностью выбился из сил...")
            self.alive = False

    def end_of_day(self):
        print(f"Счастье = {self.gladness}")
        print(f"Сытость = {self.satiety}")
        print(f"Энергия = {self.energy}")

    def live(self, day):
        day_info = f"День {day} из жизни котика по имени {self.name}"
        print(f"{day_info:=^50}")

        live_cube = random.randint(1, 3)
        if live_cube == 1:
            self.to_eat()
        elif live_cube == 2:
            self.to_sleep()
        elif live_cube == 3:
            self.to_play()

        self.end_of_day()
        self.is_alive()


# Запуск симуляции на 365 дней
barsik = Cat(name="Барсик")
for day in range(1, 366):
    if not barsik.alive:
        break
    barsik.live(day)
