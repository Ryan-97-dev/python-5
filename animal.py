class Snake:
    def move(self):
        print("Slithering...")

class Bird:
    def move(self):
        print("Flying...")

class Dog:
    def move(self):
        print("Running...")

# Create objects
snake = Snake()
bird = Bird()
dog = Dog()

# Polymorphism: same method, different behavior
for animal in (snake, bird, dog):
    animal.move()
