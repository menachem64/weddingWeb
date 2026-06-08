'''
Author: Mendy sodakevitz
Course: Tzur
Date: 08/06/2026
'''


import pyautogui

def draw_square_on_Painter(distance: int) -> None:
    '''
    Get distance
    Draws a square with mouse through pyautogui
    On painter by distance
    '''

    screenWidth, screenHeight = pyautogui.size()

    # Choosing the color red
    red_color_loction = {"x":screenWidth/3, "y":screenHeight/8}
    pyautogui.moveTo(red_color_loction["x"], red_color_loction["y"])
    pyautogui.click()

    middle_screen = {"x":screenWidth/2, "y":screenHeight/2}
    pyautogui.moveTo(middle_screen["x"], middle_screen["y"])

    #draw square
    pyautogui.drag(distance, 0, duration=0.5)
    distance -= 5
    pyautogui.drag(0, distance, duration=0.5)
    pyautogui.drag(-distance, 0, duration=0.5)
    distance -= 5
    pyautogui.drag(0, -distance, duration=0.5)
    pyautogui.drag(distance, 0, duration=0.5)


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    distance = 200
    draw_square_on_Painter(distance)

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
