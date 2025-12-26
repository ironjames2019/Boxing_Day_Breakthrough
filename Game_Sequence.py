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
    "You and your team are a highly trained team of historian spies.",
    "The government has contracted you to try and find the headquartes of The Magi Guild.",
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
    "their dungeon. Can you find all the clues that you need to unlock the door and",
    "uncover the headquarters of The Magi Guild?",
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

escaped_message = [
    "The door is now unlocked!",
    "",
    "In unlocking the door you have tripped a hidden alarm!",
    "",
    "You now have 2 hrs to finish your quest before The Magi Guild catch up to you",
    "and throw you back into prision.",
]

first_clue = [
    "Before getting caught you had found this clue that you think will lead you",
    "to their headquarters:",
    "",
    "In ages past, the seekers of old followed my light to find the Child of Promise.",
    "Know this: the path of the Magi is timeless,",
    "and the trail they blazed leads every true follower back to this very same wood.",
    "",
    ""
]

### --- Intro Screen --- ###
# Create Intro Screen
start_up_screen = Screen(
    backgrd_color="black",
    screen_size=SCREEN_DIMENSIONS,
    text=intro_message,
    txt_color="green",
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
        pygame.time.delay(1000) # Give the players extra time to finish reading the message
        intro_running = False

### --- Mission Brief --- ###
# Create the Mission Brief Screen
mission_brief_screen = Screen(
    backgrd_color="black",
    screen_size=SCREEN_DIMENSIONS,
    text=mission_brief,
    txt_color="green",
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
    backgrd_color="black",
    screen_size=SCREEN_DIMENSIONS,
    text=escape_room_message,
    txt_color="green",
    music="song", # Placeholder
    txt_loc=[20, 20],
    font_style=FONT_STYLE,
    font_size=FONT_SIZE,
    font_bold=FONT_BOLD
)

CORRECT_CODE = "1234" #TODO: UPDATE TO CORRECT CODE
CORRECT_SEQUENCE = [1, 2, 1]  # The sequence needed to unlock #TODO: UPDATE TO THE CORRECT SEQUENCE
code_1_running = True
code_2_running = True

# Run the code for the first lock
while code_1_running:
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

            # Skip if needed #TODO: DELETE
            if event.key == pygame.K_SPACE:
                code_1_running = False


    # Draw logic
    escape_room_message[3] = f"Input: {escape_screen.user_input}"  # This replaces the Input line with what the player has inputed
    escape_screen.draw_background()
    escape_screen.render_message()

    # Check if code is correct
    if len(escape_screen.user_input) >= 4 and escape_screen.user_input != CORRECT_CODE:
        fail_text = "You entered the wrong code. Please try again."

        if fail_text not in escape_room_message:
            escape_room_message.append(fail_text)

        # Clear the input
        escape_screen.user_input = ""

        # This will bypass the 'typewritter' effect
        escape_screen.line_index = 4  # The index of the line we just updated
        escape_screen.char_index = len(fail_text)

        escape_screen.draw_background()
        escape_screen.render_message()

    if escape_screen.user_input == CORRECT_CODE:
        # Clear the fail code if there is one
        if "You entered the wrong code. Please try again." in escape_room_message:
            escape_room_message.remove("You entered the wrong code. Please try again.")

        success_text = "Lock 1 Unlocked. One more to go."
        escape_room_message.append(success_text)

        # This will bypass the 'typewritter' effect
        escape_screen.line_index = 4  # The index of the line we just updated
        escape_screen.char_index = len(success_text)

        escape_screen.draw_background()
        escape_screen.render_message()
        code_1_running = False

# Run the second code to unlock the door
# Define button areas (x, y, width, height)
button_1 = pygame.Rect(100, 300, 100, 100)
button_2 = pygame.Rect(300, 300, 100, 100)
current_sequence = []
# Add space so that the message appears below the buttons
for i in range(3):
    escape_room_message.append("")

while code_2_running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            if button_1.collidepoint(mouse_pos):
                current_sequence.append(1)
            elif button_2.collidepoint(mouse_pos):
                current_sequence.append(2)

        if event.type == pygame.KEYDOWN: # TODO: DELETE
            # Skip if neede
            if event.key == pygame.K_SPACE:
                code_2_running = False

    # Redraw the background
    escape_screen.draw_background()

    # Draw the buttons
    escape_screen.draw_button("red", button_1) #TODO: UPDATE TO CORRECT COLORS
    escape_screen.draw_button("teal", button_2) #TODO: UPDATE TO CORRECT COLORS

    # Draw the message
    escape_screen.render_message()

    # Check if the player sequence maches the required
    if len(CORRECT_SEQUENCE) == len(current_sequence):
        if current_sequence == CORRECT_SEQUENCE:
            # Clear the fail code if there is one
            if "Sequence Incorrect. Please Try Again." in escape_room_message:
                escape_room_message.remove("Sequence Incorrect. Please Try Again.")

            success_text = "Sequence Correct!"
            escape_room_message.append(success_text)

            # This will bypass the 'typewritter' effect
            escape_screen.line_index = 8  # The index of the line we just updated
            escape_screen.char_index = len(success_text)

            escape_screen.draw_background()
            escape_screen.render_message()
            pygame.time.delay(1000)
            code_2_running = False
        else:
            # Clear the Current Sequence
            current_sequence.clear()

            fail_text = "Sequence Incorrect. Please Try Again."
            escape_room_message.append(fail_text)

            # This will bypass the 'typewritter' effect
            escape_screen.line_index = 8  # The index of the line we just updated
            escape_screen.char_index = len(fail_text)

            escape_screen.draw_background()
            escape_screen.render_message()

### --- Escaped Screen --- ###
escaped_screen = Screen(
    backgrd_color="black",
    screen_size=SCREEN_DIMENSIONS,
    text=escaped_message,
    txt_color="green",
    music="song",
    txt_loc=[20,20],
    font_style=FONT_STYLE,
    font_bold=FONT_BOLD,
    font_size=FONT_SIZE
)

# Start the final phase
final_message_running = True
while final_message_running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Optional: Skip intro if space is pressed TODO: DETLETE
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                final_message_running = False

    escaped_screen.draw_background()
    escaped_screen.render_message()

    # Check if all lines and characters have been rendered
    if escaped_screen.line_index >= len(escaped_screen.message_list):
        pygame.time.delay(1000)  # Give the players extra time to finish reading the message
        final_message_running = False

### --- Countdown Screen --- ###
countdown_screen = Screen(
    backgrd_color="black",
    screen_size=SCREEN_DIMENSIONS,
    text=first_clue,
    txt_color="green",
    music="song",
    txt_loc=[20,20],
    font_style=FONT_STYLE,
    font_bold=FONT_BOLD,
    font_size=FONT_SIZE
)

# Set the countdown time (15 minutes)
start_ticks = pygame.time.get_ticks()
total_seconds = 240 * 60

timer_running = True
while timer_running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Calculate time remaining
    seconds_passed = (pygame.time.get_ticks() - start_ticks) // 1000
    time_left = total_seconds - seconds_passed

    if time_left <= 0:
        time_left = 0
        countdown_screen.message_list[7] = "MISSION FAILED: TIME EXPIRED"
    else:
        # Format as MM:SS
        mins = time_left // 60
        secs = time_left % 60
        countdown_screen.message_list[7] = f"TIME REMAINING: {mins:02}:{secs:02}"

    # Draw Logic using your Screen class methods
    countdown_screen.draw_background()
    countdown_screen.render_message()