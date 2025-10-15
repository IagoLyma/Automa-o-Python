import pyautogui
import time
import pyperclip

pyautogui.hotkey("win", "d")
time.sleep(1)

time.sleep(2)

pyautogui.hotkey('ctrl', 'shift', 'n')

time.sleep(1)

pyautogui.write('Pasta')
pyautogui.press('enter')

time.sleep(1)

pyautogui.press('enter')

time.sleep(2)

pyautogui.hotkey('shift', 'f10')

time.sleep(2)

for _ in range(15):
    pyautogui.press('down')

time.sleep(1)

pyautogui.press('right')

time.sleep(1)

for _ in range(13):
    pyautogui.press('down')

pyautogui.press('enter')
pyperclip.copy('Arquivo')
time.sleep(1)
pyautogui.hotkey('ctrl','v')
pyautogui.press('enter')
pyautogui.press('enter')

time.sleep(1)

pyautogui.write('Acabei', interval=0.1)

time.sleep(1)

pyautogui.hotkey('ctrl', 's')
pyautogui.hotkey('alt', 'f4')

time.sleep(1)

pyautogui.hotkey('alt', 'f4')
