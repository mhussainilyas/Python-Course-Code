import time
import threading

balance = 1000


# ==================
#   Race Condition
# ==================


# def withdraw(amount):
#     global balance
#     temp = balance
#     time.sleep(0.001)
#     balance = temp - amount


# ==================
#   Lock Threading
# ==================


lock = threading.Lock()


def withdraw(amount):
    global balance
    with lock:
        temp = balance
        time.sleep(0.001)
        balance = temp - amount


# ==================
#   Implementation
# ==================


t1 = threading.Thread(target=withdraw, args=(100,))
t2 = threading.Thread(target=withdraw, args=(100,))

t1.start()
t2.start()

t1.join()
t2.join()

print("program finished!")
print(f"current balance is = {balance}")
