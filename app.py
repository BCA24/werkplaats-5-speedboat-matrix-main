import pygame
import src.main_menu as main_menu



pygame.init()
screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Peedboat race nyewwww")



running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    main_menu.MainMenu().start_screen(screen)

pygame.quit()