
import pyautogui
import time


# координаты точки детекта
X = 940
Y = 504


def cactus_here():
    r, g, b = pyautogui.pixel(X, Y)
    return r < 100 and g < 100 and b < 100


print("Готовимся")
time.sleep(3)
print("Старт!")
pyautogui.press("space")  # прыжок

# пригибаемся
pyautogui.keyDown("down")

while True:
    if cactus_here():
        print("Cactus!")
        pyautogui.keyUp("down")   # встаём
        pyautogui.press("space")  # прыжок
        time.sleep(0.1)
        pyautogui.keyDown("down") # снова пригибаемся
