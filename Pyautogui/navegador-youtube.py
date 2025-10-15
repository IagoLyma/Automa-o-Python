import pyautogui
import time
import pyperclip

pyautogui.hotkey('win', 'r')

pyautogui.write('chrome')
pyautogui.press('enter')

time.sleep(2)

pyperclip.copy('https://www.youtube.com/')
pyautogui.hotkey('ctrl', 'v')
pyautogui.press('enter')

time.sleep(5)

pyautogui.click(740, 150)

pyperclip.copy('Senac')
pyautogui.hotkey('ctrl', 'v')
pyautogui.press('enter')