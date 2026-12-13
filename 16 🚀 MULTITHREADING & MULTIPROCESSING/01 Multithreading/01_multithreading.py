import time
import threading


def task(name):
    print(f"{name} task is running...")
    time.sleep(2)
    print(f"{name} task finished!")


# =====================
#   without threading
# =====================

print("Main Program START")

task("cooking")
task("baking")

print("Main Program END")

# ==================
#   with threading
# ==================

print("Main Program START")

t1 = threading.Thread(target=task, args=("cooking",))
t2 = threading.Thread(target=task, args=("baking",))

t1.start()
t2.start()

t1.join()
t2.join()

print("Main Program END")
