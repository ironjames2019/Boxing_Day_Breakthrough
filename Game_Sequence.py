import pygame
import sys
from Screen_Set_Up import Screen

### --- CONFIGURATION --- ###
pygame.init() # Initialize at the very start
WINDOW_WIDTH = 1550
WINDOW_HEIGHT = 800
SCREEN_DIMENSIONS = [WINDOW_WIDTH, WINDOW_HEIGHT]

# Font Config
FONT_STYLE = "playfair display"
FONT_SIZE = 50
FONT_BOLD = False

### --- NARRATIVE DATA --- ###
intro_message = [
    "Welcome, brave voyagers, to 'The Boxing Day Breakthrough'!",
    "",
    "You and your team are a highly trained historian spies.",
    "The government has contracted you to try and uncover The Magi Guild.",
    "",
    "The Magi Guild is a secret society that follows the example of the",
    "three wise men of old. They are constantly looking for answers to ancient",
    "prophecies. The Guild has started to get tired of waiting for prophecies",
    "to be fulfilled in thier own time and has started to try and make the",
    "events of the prophecies occur on their own timeline.",
    "",
    "The govenment is worried that they have become too much of a threat and",
    "need to be stopped."
]

mission_brief = [
    "While following the clues, The Magi Guild has captured you and locked you in",
    "their dungeon. Can you find all the clues that you need to unlock the door?",
    "",
    "",
    "To begin you adventure press the 'Space' bar"
]

escape_room_message = [
    "Around the room you will find clues to help you solve the code to unlock the door.",
    "",
    "",
    "Input: "
]

### --- Intro Screen --- ###
# Create Intro Screen
start_up_screen = Screen(
    backgrd_color="blue",
    screen_size=SCREEN_DIMENSIONS,
    text=intro_message,
    txt_color="white",
    music="song", # Placeholder
    txt_loc=[20, 20],
    font_style=FONT_STYLE,
    font_size=FONT_SIZE,
    font_bold=FONT_BOLD
)
# Display Intro Screen
intro_running = True
while intro_running:
    # 1. Handle Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        # Optional: Skip intro if space is pressed
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                intro_running = False

    # 2. Update Visuals
    start_up_screen.draw_background()
    start_up_screen.render_message()

    # Check if all lines and characters have been rendered
    if start_up_screen.line_index >= len(start_up_screen.message_list):
        pygame.time.delay(5000) # Give the players extra time to finish reading the message
        intro_running = False

### --- Mission Brief --- ###
# Create the Mission Brief Screen
mission_brief_screen = Screen(
    backgrd_color="blue",
    screen_size=SCREEN_DIMENSIONS,
    text=mission_brief,
    txt_color="white",
    music="song", # Placeholder
    txt_loc=[20, 20],
    font_style=FONT_STYLE,
    font_size=FONT_SIZE,
    font_bold=FONT_BOLD
)

mission_brief_running = True
while mission_brief_running:
    # 1. Handle Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        # Optional: Skip intro if space is pressed
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                mission_brief_running = False

    # 2. Update Visuals
    mission_brief_screen.draw_background()
    mission_brief_screen.render_message()

### --- Escape Room --- ###
# Create the escape room screen
escape_screen = Screen(
    backgrd_color="blue",
    screen_size=SCREEN_DIMENSIONS,
    text=escape_room_message,
    txt_color="white",
    music="song", # Placeholder
    txt_loc=[20, 20],
    font_style=FONT_STYLE,
    font_size=FONT_SIZE,
    font_bold=FONT_BOLD
)

CORRECT_CODE = "1234" #TODO: UPDATE TO CORRECT CODE
code_running = True

while code_running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            # Check if a number key was pressed
            if event.unicode.isdigit():
                escape_screen.user_input += event.unicode


            # Backspace to fix mistakes
            if event.key == pygame.K_BACKSPACE:
                escape_screen.user_input = escape_screen.user_input[:-1]


    # Draw logic
    escape_screen.draw_background()
    escape_screen.render_message()
    escape_room_message[3] = f"Input: {escape_screen.user_input}" # This replaces the Input line with what the player has inputed

    # Check if code is correct
    if escape_screen.user_input == CORRECT_CODE:
        escape_room_message[3] += "Lock 1 Unlocked"
        pygame.time.delay(5000)
        code_running = False

    pygame.display.flip()