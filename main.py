import random
class Human:
    def __init__(self, name="Human",job=None,home=None,car=None):
        self.name = name
        self.money = 100
        self.gladness = 50
        self.family = 50
        self.job = job
        self.home = home
        self.car = car
    def get_home(self):
        self.home = House()
    def get_car(self):
        self.car = Auto(brand_of_car)
    def get_job(self):
        if self.car.drive():
            pass
        else:
            self.to_repair()
            return
        self.job = Job(job_list)

    def eat(self):
        if self.home.food <=0:

    def eat(self):
        else:
        if self.family >= 100:
            self.family = 100
            return
        self.family += 5
        self.home.food -= 5


def work(self):
    if self.car.drive():
        pass
    else:
        if self.car.fuel < 20:
            self.shopping("fuel")
            return
    self.money += self.job.salary
    self.gladness += self.job.gladness_less
    self.family -= 4


def shopping(selfself, manage):
    if self.car.drive():
        pass
    else:
        if self.car.fuel < 20:
            manage = "fuel"
        else:
            self.to_repair()
            return
    if manage == "fuel":
        print("I bought fuel")
        self.money -= 100
        self.car.fuel += 100
    elif manage == "food":
        print("I bought food")
        self.money -= 50
        self.home.food += 50


def go_to_party(self):
    print("I went to a party!")
    self.gladness += 15
    self.money -= 7

def travel(self):
    if self.money > 150:
        print("I went traveling!")
        self.money = 15
        self.gladness += 30
    else:
        print("Not enough money for traveling!")