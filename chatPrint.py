import time
import keyboard
import pyperclip


activation_key = 'z'
chat_key = 0x29 # code for "`"
delay = 0.02


f = open("input.txt")
num_lines = sum(1 for _ in open('input.txt'))


print(f"Navigate to your game and press {activation_key}... ")
keyboard.wait(activation_key)


for i in range(num_lines):

    keyboard.send(chat_key)

    time.sleep(delay)

    str = f.readline()
    pyperclip.copy(str)

    keyboard.press('ctrl')

    time.sleep(delay)
    
    keyboard.press('v')
    
    time.sleep(delay)
    
    keyboard.release('v')
    
    time.sleep(delay)

    keyboard.release('ctrl')

    time.sleep(delay)

    keyboard.send('enter')

    time.sleep(delay)


f.close()
