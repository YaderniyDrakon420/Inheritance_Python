#Створіть базовий клас «Домашня тварина» та похідні класи «Пес», «Кіт», «Папуга»,
# «Хом'як». За допомогою конструктора встановіть ім'я кожної тварини та її характеристики.
# Реалізуйте для кожного із класів наступні методи:
# Sound — видає звук тварини (пишемо текстом в консоль);
# Show — відображає ім'я тварини;
# Type — відображає підвид тварини.
class Pet:
    _name:str
    _pet_type:str

    def __init__(self, name, pet_type):
        self._name = name
        self._pet_type = pet_type

class Dog(Pet):
    def __init__(self, name,pet_type):
        super().__init__(name,pet_type)

    def sound(self):
        print(f'Тварина {self._name} лає')

    def show(self):
        print(self._name)

    def type(self):
        print(self._pet_type)

class Cat(Pet):
    def __init__(self, name, pet_type):
        super().__init__(name, pet_type)

    def sound(self):
        print(f'Тварина {self._name} нявкає')

    def show(self):
        print(self._name)

    def type(self):
        print(self._pet_type)

class Parrot(Pet):
    def __init__(self, name, pet_type):
        super().__init__(name, pet_type)

    def sound(self):
        print(f'Тварина {self._name} говорить')

    def show(self):
        print(self._name)

    def type(self):
        print(self._pet_type)

class Hamster(Pet):
    def __init__(self, name, pet_type):
        super().__init__(name, pet_type)

    def sound(self):
        print(f'Тварина {self._name} пищить')

    def show(self):
        print(self._name)

    def type(self):
        print(self._pet_type)

dog = Dog("Бобік", "Вівчарка")
cat = Cat("Мурчик", "Сіамський")
parrot = Parrot("Кеша", "Хвилястий")
hamster = Hamster("Пуфік", "Сирійський")

dog.sound()
dog.show()
dog.type()
cat.sound()
cat.show()
cat.type()
parrot.sound()
parrot.show()
parrot.type()
hamster.sound()
hamster.show()
hamster.type()

#Створіть базовий клас Employer (службовець) з функцією Print().
# Функція має виводити інформацію про службовця. Для базового класу це може бути
# рядок із написом «This is Employer class».
# Створіть від нього три похідні класи: President, Manager, Worker. Перевизначте функцію Print()
# для виведення інформації, що відповідає кожному типу службовця.
class Employer:
    _name:str
    _age:int

    def __init__(self, name, age):
        self._name = name
        self._age = age

    def print(self):
        print('This is Employer class')

    def __str__(self):
        return f'Мене звуть {self._name}'

    def __int__(self):
        return self._age

class President(Employer):
    def print(self):
        print('This is President class')

class Manager(Employer):
    def print(self):
        print('This is Manager class')

class Worker(Employer):
    def print(self):
        print('This is Worker class')

employer = Employer("Іван", 40)
president = President("Петро", 55)
manager = Manager("Олег", 35)
worker = Worker("Андрій", 28)

employer.print()
president.print()
manager.print()
worker.print()
print(employer)
print(president)
print(manager)
print(worker)
print(int(employer))
print(int(president))
print(int(manager))
print(int(worker))