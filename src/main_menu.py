import pygame

class MainMenu:
    # atributen activeren
    def __init__(self):
        self.font = pygame.font.Font(None, 36)
        self.options = ["Play", "Instructions", "Sound", "Exit"]

    def Labels(self):
        return self.options
    
    def click(self, option):
        if option in self.options:
            return option
        return None
    
    def location_text(self):
        #draw
        play_button = pygame.Rect(540, 200, 200, 50)
        play_button_text = pygame.font.Font(None, 36).render("Play", True, (255, 255, 255))
        play_button_text_rect = play_button_text.get_rect(center=play_button.center)
        print(self.options)

    # achtergrond tekenen
    def start_screen(self, screen):
        green = (0, 255, 0)
        bg = pygame.image.load("src/medias/bg.jpg")
        bg = pygame.transform.scale(bg, (screen.get_width(), screen.get_height()))
        screen.blit(bg, (0, 0))

        font = pygame.font.Font(None, 74)
        text = font.render("Play", True, green)
        text_rect = text.get_rect(center=(screen.get_width() // 1.5, 240))
        screen.blit(text, text_rect)
        self.rect_list = [1, 2, 3, 4]
        pygame.display.flip()

