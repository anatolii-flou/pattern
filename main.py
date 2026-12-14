import copy
from abc import ABC, abstractmethod

# 1. Фабричний метод
class Transport(ABC):
    @abstractmethod
    def deliver(self): pass

class Truck(Transport):
    def deliver(self): return "Доставка вантажівкою"

class Logistics(ABC):
    @abstractmethod
    def create_transport(self) -> Transport: pass

class RoadLogistics(Logistics):
    def create_transport(self) -> Transport: return Truck()


# 2. Абстрактна фабрика
class Button(ABC):
    @abstractmethod
    def paint(self): pass

class WinButton(Button):
    def paint(self): return "Кнопка Windows"

class GUIFactory(ABC):
    @abstractmethod
    def create_button(self) -> Button: pass

class WinFactory(GUIFactory):
    def create_button(self) -> Button: return WinButton()


# 3. Будівельник
class House:
    def __init__(self): self.parts = []

class HouseBuilder:
    def __init__(self): self.house = House()
    def add_walls(self): self.house.parts.append("Стіни"); return self
    def add_roof(self): self.house.parts.append("Дах"); return self
    def build(self): return self.house


# 4. Прототип
class Sheep:
    def __init__(self, name): self.name = name
    def clone(self): return copy.deepcopy(self)


# 5. Одинак
class Database:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance


# 6. Адаптер
class EuropeanSocket:
    def voltage(self): return 220

class USASocketAdapter:
    def __init__(self, socket: EuropeanSocket): self.socket = socket
    def voltage(self): return self.socket.voltage() // 2


# 7. Міст
class Color(ABC):
    @abstractmethod
    def fill(self): pass

class Red(Color):
    def fill(self): return "Червоний"

class Shape:
    def __init__(self, color: Color): self.color = color


# 8. Компонувальник
class Component(ABC):
    @abstractmethod
    def operation(self): pass

class Leaf(Component):
    def operation(self): return "Лист"

class Composite(Component):
    def __init__(self): self.children = []
    def add(self, c: Component): self.children.append(c)
    def operation(self): return [c.operation() for c in self.children]


# 9. Декоратор
class Notifier:
    def send(self, msg): return f"Email: {msg}"

class SMSDecorator:
    def __init__(self, notifier: Notifier): self.notifier = notifier
    def send(self, msg): return f"{self.notifier.send(msg)} + SMS: {msg}"


# 10. Фасад
class CPU:
    def freeze(self): pass
class Memory:
    def load(self): pass

class ComputerFacade:
    def __init__(self):
        self.cpu = CPU()
        self.memory = Memory()
    def start(self):
        self.cpu.freeze()
        self.memory.load()


# 11. Легковаговик
class TreeType:
    def __init__(self, name): self.name = name

class TreeFactory:
    _types = {}
    @classmethod
    def get_tree_type(cls, name):
        if name not in cls._types:
            cls._types[name] = TreeType(name)
        return cls._types[name]


# 12. Замісник
class RealImage:
    def display(self): return "Показ фото"

class ProxyImage:
    def __init__(self): self.real = None
    def display(self):
        if not self.real:
            self.real = RealImage()
        return self.real.display()


# 13. Ланцюжок обов'язків
class Handler:
    def __init__(self, next_h=None): self.next_h = next_h
    def handle(self, req):
        if self.next_h: return self.next_h.handle(req)
        return None


# 14. Команда
class Command(ABC):
    @abstractmethod
    def execute(self): pass

class LightOnCommand(Command):
    def execute(self): return "Світло увімкнено"


# 15. Ітератор
class NumberIterator:
    def __init__(self, data):
        self.data = data
        self.index = 0
    def __iter__(self): return self
    def __next__(self):
        if self.index >= len(self.data): raise StopIteration
        val = self.data[self.index]
        self.index += 1
        return val


# 16. Посередник
class ChatRoom:
    def show_message(self, user, msg): return f"[{user}]: {msg}"


# 17. Знімок
class Memento:
    def __init__(self, state): self.state = state

class Editor:
    def __init__(self): self.text = ""
    def save(self): return Memento(self.text)
    def restore(self, m: Memento): self.text = m.state


# 18. Спостерігач
class Subject:
    def __init__(self): self.observers = []
    def attach(self, obs): self.observers.append(obs)
    def notify(self, msg): [obs.update(msg) for obs in self.observers]


# 19. Стан
class State(ABC):
    @abstractmethod
    def handle(self): pass

class DraftState(State):
    def handle(self): return "Чернетка"

class PublishedState(State):
    def handle(self): return "Опубліковано"


# 20. Стратегія
class Strategy(ABC):
    @abstractmethod
    def execute(self, a, b): pass

class AddStrategy(Strategy):
    def execute(self, a, b): return a + b


# 21. Шаблонний метод
class DataMiner(ABC):
    def mine(self):
        self.open_file()
        self.extract_data()
    @abstractmethod
    def open_file(self): pass
    @abstractmethod
    def extract_data(self): pass


# 22. Відвідувач
class Visitor(ABC):
    @abstractmethod
    def visit_dot(self, dot): pass

class Dot:
    def accept(self, v: Visitor): return v.visit_dot(self)
