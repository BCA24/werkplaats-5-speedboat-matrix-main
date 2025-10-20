import pygame

def game_screen(width=1280, height=720):
    pygame.init()
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Speedboat Game")
    pygame.display.flip()    
    return screen

def main_screen():
    screen = game_screen()
    #achtergrond laden
    bg_image = pygame.image.load("src/medias/bg.jpg")
    bg_image = pygame.transform.scale(bg_image, (screen.get_width(), screen.get_height()))

    try:
        img = pygame.image.load("src/medias/bg.jpg")
        assert img is not None
    finally:
        pygame.quit()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.blit(bg_image, (0, 0))
        pygame.display.flip()
    pygame.quit()

if __name__ == "__main__":
    main_screen()