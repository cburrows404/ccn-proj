import threading 
import time
x = 0
def show1():
    global x

    while True:
        x = 1
        print(x)
        time.sleep(1)

def show2():
    global x
    while True:
        x = 2
        print(x)
        time.sleep(2)

x = threading.Thread(target=show1)
y = threading.Thread(target=show2)

x.start()
y.start()