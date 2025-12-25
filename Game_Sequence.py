import pygame
import sys
from Screen_Set_Up import Screen

# --- CONFIGURATION ---
pygame.init() # Initialize at the very start
WINDOW_WIDTH = 1550
WINDOW_HEIGHT = 800
SCREEN_DIMENSIONS = [WINDOW_WIDTH, WINDOW_HEIGHT]

# Font Config
FONT_STYLE = "playfair display"
FONT_SIZE = 50
FONT_BOLD = False

# --- NARRATIVE DATA ---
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
    "their dungeon. Can you find all the clues that you need to unlock the door?"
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