class Vehicle:
    def _init_(self, brand, model):
        self.brand = brand
        self.model = model

    def get_info(self):
        return f"{self.brand} {self.model}"

    def start_engine(self):
        return "Engine starting..."


class Car(Vehicle):
    def _init_(self, brand, model, doors):
        super()._init_(brand, model)
        self.doors = doors

    def start_engine(self):
        return f"Car engine starting with a gentle hum... {self.brand} {self.model} with {self.doors} doors"


class Bike(Vehicle):
    def _init_(self, brand, model, type):
        super()._init_(brand, model)
        self.type = type

    def start_engine(self):
        return f"Bike engine roaring to life! {self.brand} {self.model} ({self.type})"

print("=== Question 1: Vehicle Class Hierarchy ===")
car = Car("Toyota", "Camry", 4)
bike = Bike("Harley-Davidson", "Sportster", "Cruiser")

print(car.start_engine())
print(bike.start_engine())
print()

import math


class Shape:
    def calculate_area(self):
        pass

class Circle(Shape):
    def _init_(self, radius):
        self.radius = radius
    def calculate_area(self):
        return math.pi * self.radius ** 2


class Rectangle(Shape):
    def _init_(self, width, height):
        self.width = width
        self.height = height
    def calculate_area(self):
        return self.width * self.height

class Triangle(Shape):
    def _init_(self, base, height):
        self.base = base
        self.height = height

    def calculate_area(self):
        return 0.5 * self.base * self.height


def total_area(shapes):
    return sum(shape.calculate_area() for shape in shapes)
print("=== Question 2: Polymorphic Area Calculation ===")
shapes = [
    Circle(5),
    Rectangle(4, 6),
    Triangle(3, 8),
    Circle(2)
]

for i, shape in enumerate(shapes, 1):
    print(f"Shape {i} area: {shape.calculate_area():.2f}")

print(f"Total area of all shapes: {total_area(shapes):.2f}")
print()


class Shape:
    def _init_(self, name):
        self.name = name
        print(f"Shape '{self.name}' initialized")

    def calculate_area(self):
        return 0


class Rectangle(Shape):
    def _init_(self, name, width, height):
        super()._init_(name)
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height



print("=== Question 3: Using super() Function ===")
rect = Rectangle("MyRectangle", 5, 10)
print(f"Area of {rect.name}: {rect.calculate_area()}")
print()
class Dog:
    def make_sound(self):
        return "Woof! Woof!"

class Cat:
    def make_sound(self):
        return "Meow! Meow!"

def process_sound(sound_object):
    print(f"Processing sound: {sound_object.make_sound()}")
print("=== Question 4: Duck Typing Demonstration ===")
dog = Dog()
cat = Cat()

process_sound(dog)
process_sound(cat)
print()

from abc import ABC,


class FileHandler(ABC):
    def read(self):
        pass
    def write(self, data):
        pass
class TextFileHandler(FileHandler):
    def _init_(self, filename):
        self.filename = filename
    def read(self):
        return f"Reading text from {self.filename}"
    def write(self, data):
        return f"Writing text '{data}' to {self.filename}"


class BinaryFileHandler(FileHandler):
    def _init_(self, filename):
        self.filename = filename
    def read(self):
        return f"Reading binary data from {self.filename}"
    def write(self, data):
        return f"Writing binary data to {self.filename}"

print("=== Question 5: Abstract Base Class Example ===")
text_handler = TextFileHandler("document.txt")
binary_handler = BinaryFileHandler("image.png")

print(text_handler.read())
print(text_handler.write("Hello World"))
print(binary_handler.read())
print(binary_handler.write(b"binary_data"))

