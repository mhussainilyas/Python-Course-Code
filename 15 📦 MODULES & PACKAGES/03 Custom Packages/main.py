# ==============
#   1st method
# ==============

from shapes import circle

print(circle.area(10))
print(circle.perimeter(10))

# ==============
#   2nd method
# ==============

from shapes.circle import area

print(area(10))

# ==============
#   3rd method
# ==============

import shapes.rectangle

print(shapes.rectangle.perimeter(10, 20))
