import math

import pyautogui
import time
import numpy
import cv2

pyautogui.PAUSE = 0
pyautogui.FAILSAFE = True

MOUSE_MOVEMENT_DELAY = 0.05
TOLERANCE = 17

# The ratio between the width and height of the top menu bar
# This is used for difficulty detection
EASY_RATIO = 7.5
MEDIUM_RATIO = 9.0
HARD_RATIO = 10.0

# The size of the grid for each difficulty
EASY_GRID = (10, 8)
MEDIUM_GRID = (18, 14)
HARD_GRID = (24, 20)

#TOP_MENU_COLOR = (86, 115, 55) # RGB
TOP_MENU_COLOR = (74, 117, 44) # RGB

TOP_MENU_COLOR = numpy.array(TOP_MENU_COLOR[::-1])   # BGR

lower = numpy.array([c - TOLERANCE for c in TOP_MENU_COLOR])
upper = numpy.array([c + TOLERANCE for c in TOP_MENU_COLOR])

game_area = ((0,0), (0,0))


#pyautogui.PAUSE = 2.5

def find_gamearea() -> tuple[tuple[int]]:
    """Returns a tuple with the coordinates of the game area."""
    image = pyautogui.screenshot()
    image = numpy.array(image)
    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
    mask = cv2.inRange(image, lower, upper)
    coordinates = numpy.column_stack(numpy.where(mask > 0))
    first = coordinates[0][::-1]
    last = [i + 1 for i in coordinates[-1][::-1]]
    length = last[0] - first[0]
    width = last[1] - first[1]
    ratio = length / width
    if ratio == EASY_RATIO:
            game_area = ((first[0], last[1]), (last[0], int(last[1] + length * 0.8)))
    elif ratio == MEDIUM_RATIO:
            game_area = ((first[0], last[1]), (last[0], int(math.ceil(last[1] + length * 0.777))))
    elif ratio == HARD_RATIO:
            game_area = ((first[0], last[1]), (last[0], int(math.ceil(last[1] + length * 0.833))))
    else:
            raise Exception("Something went wrong with the ratios")
    # I deadass have no idea why the coordinates here do not match those given in pyautogui
    #game_area = tuple((a * 2, b * 2) for a, b in game_area)
    return game_area

    # highlight = image.copy()
    # highlight[mask > 0] = (255, 255, 255)  # Highlight matched pixels blue
    # cv2.imshow("Matches", highlight)
    # cv2.waitKey(0)
    # cv2.destroyAllWindows()
    # for x, y in coordinates:
    #     print(x, y)


def create_gridcoordinates(game_area: tuple[tuple[int, int], tuple[int, int]], grid_size: tuple[int, int]) -> list[list[tuple[int, int]]]:
    """In order to play minesweeper, the program needs to be able
    to translate board coordinates into mouse coordinates, this function
    makes that translation tool. So the program can click a coordinate.
    """
    board_length = game_area[1][0] - game_area[0][0]
    box_width = board_length // grid_size[0]

    board_height = game_area[1][1] - game_area[0][1]
    box_height = board_height // grid_size[1]

    x_coordinates = tuple(game_area[0][0] + (box_width // 2) + box_width * i for i in range(grid_size[0]))
    y_coordinates = tuple(game_area[0][1] + (box_height // 2) + box_height * i for i in range(grid_size[1]))

    coordinate_map = [[(int(x), int(y)) for x in x_coordinates] for y in y_coordinates]
    return coordinate_map




game_area = find_gamearea()
a = create_gridcoordinates(game_area, EASY_GRID)
for row in a:
    for spot in row:
        print(f"Attempting to click mouse here: ({spot[0], spot[1]}")
        pyautogui.rightClick(spot)






