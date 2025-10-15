import pyautogui
import time
import subprocess
import pyperclip


subprocess.Popen('notepad.exe')
time.sleep(2)

pyautogui.write('Um texto qualquer so de exemplo ai daora gap', interval=0.1)

time.sleep(1)

pyautogui.hotkey('ctrl', 'shift', 's')

time.sleep(2)

pyperclip.copy('Minha_Nota')
pyautogui.hotkey('ctrl', 'v')

time.sleep(2)

pyautogui.press('enter')