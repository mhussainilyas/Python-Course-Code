# =============================
#   Method 01 ✔ (Recommended)
# =============================

import math

print(math.sqrt(225))
print(math.floor(math.pi))

# =============================
#   Method 02 ✔ (Recommended)
# =============================

import math as m

print(m.sqrt(225))
print(m.floor(m.pi))

# =============
#   Method 03
# =============

from math import sqrt, ceil

print(sqrt(100))
print(ceil(2.003))

# ============================================
#   Method 04 ❌ never use (Not Recommended)
# ============================================

from math import *

print(sqrt(81))
print(ceil(pi))
