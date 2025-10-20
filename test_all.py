import pygame
from src.screen import game_screen
from src.main_menu import MainMenu

def test_game_screen():
    screen = game_screen()
    assert screen is not None
    assert screen.get_width() == 1280
    assert screen.get_height() == 720
    pygame.quit()

def test_main_menu():
    pygame.init()
    menu = MainMenu()
    # eerst doen we de teksten/clickable opties
    assert menu.Labels() == ["Play", "Instructions", "Sound", "Exit"]
    # checken of het geklikt wordt
    assert menu.click("Play") == "Play"
    assert menu.click("Instructions") == "Instructions"
    assert menu.click("Sound") == "Sound"
    assert menu.click("Exit") == "Exit"

def test_buttons_rectangle():
    pygame.init()
    pygame.display.init()
    screen = pygame.display.set_mode((1280, 720))
    menu = MainMenu()
    menu.start_screen(screen)
    assert len(menu.rect_list) == 4
    pygame.quit()


def test_bg_main_menu(): 
    pygame.init()
    #check of background geladen is
    bg = pygame.image.load("src/medias/bg.jpg")
    assert bg is not None
    pygame.quit()