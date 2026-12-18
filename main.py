class GreatGrandparent:
    hair = "Black"
    age = 90
    eyes = "Blue"


class Grandparent(GreatGrandparent):
    height = 180
    age = 70
    nose = "Big"


class Father(Grandparent):
    hair = "Brown"
    age = 50
    character = "Calm"


class Mother:
    height = 165
    eyes = "Green"
    hair = "Blond"
    character = "Kind"


class Parent(Father, Mother):
    age = 35
    height = 175
    nose = "Small"


class Child(Parent):
    height = 50
    hair = "Red"
