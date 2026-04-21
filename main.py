# Made by Deishino, if you find an issue with the script, have any questions and so on, feel free to reach out.

import keyboard
import pydirectinput
import time
import sys

automation_enabled = False

keybind_for_toggle = "`"

def press_spacebar():
    if not automation_enabled:
        return
    pydirectinput.press("space")


def automation_loop():
    while True:
        if automation_enabled:
            press_spacebar()
            time.sleep(0.001)
        else:
            time.sleep(0.1)


def toggle_automation():
    global automation_enabled
    automation_enabled = not automation_enabled
    state = "enabled" if automation_enabled else "disabled"
    print(f"Automation {state}.")


if __name__ == "__main__":
    try:
        print("Hello!")
        print("This script is to emulate continous spacebar keyboard hits in order to emulate \nrepeated jumping in games or skipping cutscenes in games.")
        print(f"Press '{keybind_for_toggle}' to toggle automation on/off.")
        
        keyboard.add_hotkey(keybind_for_toggle, toggle_automation)

        automation_loop()
    
    except KeyboardInterrupt:
        print("Program exiting due to CTRL+C being pressed.")
        sys.exit(1)