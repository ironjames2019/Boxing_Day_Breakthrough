import pygame


class Screen:
    def __init__(self, backgrd_color, screen_size, text, txt_color, music, txt_loc, font_style, font_size, font_bold):
        self.screen_info = [screen_size, backgrd_color]
        self.message_list = text  # List of strings (lines)
        self.txt_color = txt_color
        self.txt_loc = txt_loc
        self.music = music
        self.user_input = ""  # Track what the user types

        # Setup Pygame display and font
        self.screen = pygame.display.set_mode(self.screen_info[0])
        self.font = pygame.font.SysFont(font_style, font_size, font_bold)

        # Animation State
        self.char_index = 0
        self.line_index = 0
        self.clock = pygame.time.Clock()
        self.last_update = pygame.time.get_ticks()

    def draw_text(self, text_string, position): # Helper to render a specific string to the screen
        surface = self.font.render(text_string, True, self.txt_color)
        self.screen.blit(surface, position)

    def render_message(self):
        current_time = pygame.time.get_ticks()
        line_spacing = 50  # Adjust based on font size

        # Update typing logic every 50ms
        if current_time - self.last_update > 50:
            if self.line_index < len(self.message_list):
                if self.char_index < len(self.message_list[self.line_index]):
                    self.char_index += 1
                else:
                    self.char_index = 0
                    self.line_index += 1
            self.last_update = current_time

        # 1. Draw completed lines
        for i in range(self.line_index):
            y_pos = self.txt_loc[1] + (i * line_spacing)
            self.draw_text(self.message_list[i], (self.txt_loc[0], y_pos))

        # 2. Draw current line being typed
        if self.line_index < len(self.message_list):
            current_line_text = self.message_list[self.line_index][:self.char_index]
            y_pos = self.txt_loc[1] + (self.line_index * line_spacing)
            self.draw_text(current_line_text, (self.txt_loc[0], y_pos))

        pygame.display.flip()
        self.clock.tick(60)

    def draw_background(self):
        self.screen.fill(self.screen_info[1])

    def draw_button(self, color, rect_dims, width=0):
        # rect_dims should be [x, y, width, height]
        pygame.draw.rect(self.screen, color, rect_dims, width)