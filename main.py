from pyscript import display, document 


"""class Car:
    def __init__(self, brand, color, model, type):
        self.brand = brand
        self.color = color
        self.model = model
        self.type = type

    def honk(self):
     display('Beep' * 3, target='output5')


car1 = Car('Mitsubishi', 'blue', 'lancer', 'sedan')  # Mergal
car1.honk()
car2 = Car('Tesla', 'pink', 'model y', 'EV')

display(f'Mergal\'s car is a {car1.brand}. The color is {car1.color}', target='output5')
display(f'Macabago\'s car is a {car2.brand}. The color is {car2.color}', target='output5')


class Lexus(Car):
    pass


car1 = Lexus('Lexus', 'gray', 'LM', 'Van')
car1.honk()

display(f'Law\'s car is a {car1.brand}. The color is {car1.color}', target='output5')"""


class Dog:
    def __init__(self, name, age, color, breed):
        self.name = name
        self.age = age
        self.color = color
        self.breed = breed

    def bark(self):
        display('Arf'*3, target='output5')


dog1 = Dog('Luna', 1, 'black', 'German Shepherd')
dog2 = Dog('Ollie', 5, 'white', 'Maltese Shih Tsu')
dog3 = Dog('Yulo', 3, 'brown', 'Golden Retriever')


def dogs(e):

    class Dog3(Dog):
        pass

    name = document.getElementById('name').value
    age = document.getElementById('age').value
    color = document.getElementById('color').value
    breed = document.getElementById('breed').value

    dog3 = Dog3(name, age, color, breed)

    display(f'{name} is a {age} year old dog. It is {color} and a {breed}.', target='output5')