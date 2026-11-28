# ==============
#   Example 01
# ==============


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # __str__ dunder method
    def __str__(self) -> str:
        return f"Point({self.x}, {self.y})"

    # __repr__ dunder method
    def __repr__(self) -> str:
        return f"Point(x={self.x}, y={self.y})"


p1 = Point(3, 4)
print(repr(p1))
print(p1)


# ==============
#   Example 02
# ==============


class Money:
    def __init__(self, amount):
        self.amount = amount

    # __eq__ dunder method
    def __eq__(self, other):
        return self.amount == other.amount

    # __lt__ dunder method
    def __lt__(self, other):
        return self.amount < other.amount

    # __le__ dunder method
    def __le__(self, other):
        return self.amount <= other.amount

    # __gt__ dunder method
    def __gt__(self, other):
        return self.amount > other.amount

    # __ge__ dunder method
    def __ge__(self, other):
        return self.amount >= other.amount


m1 = Money(1000)
m2 = Money(2000)
print(m1 == m2)
print(m1 <= m2)
print(m1 >= m2)
print(m1 < m2)
print(m1 > m2)


# ==============
#   Example 03
# ==============


class Distance:
    def __init__(self, km):
        self.km = km

    # __add__ dunder method
    def __add__(self, other):
        return Distance(self.km + other.km)

    # __sub__ dunder method
    def __sub__(self, other):
        return Distance(self.km - other.km)

    # __mul__ dunder method
    def __mul__(self, times):
        return Distance(self.km * times)

    def __str__(self) -> str:
        return f"{self.km} km"


d1 = Distance(10)
d2 = Distance(20)
print(d1 + d2)
print(d2 - d1)
print(d1 * 5)


# ==============
#   Example 04
# ==============


class Playlist:
    def __init__(self):
        self.songs = []

    def add(self, song):
        self.songs.append(song)

    # __len__ dunder method
    def __len__(self):
        return len(self.songs)


p = Playlist()
p.add("Song A")
p.add("Song B")
p.add("Song C")
print(len(p))
