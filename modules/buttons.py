from pygame import MOUSEBUTTONUP
from functions import *

BUTTON_WIDTH = 200
BUTTON_HEIGHT = 60


class Button:
    def __init__(self, text, x, y, font='main', width=BUTTON_WIDTH, height=BUTTON_HEIGHT, func=None):
        self.func = func
        self.idle_image = load_image('../images/button.png', width, height)
        self.pressed_image = load_image('../images/button_clicked.png', width, height)
        self.image = self.idle_image
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.is_pressed = False
        self.text = text_render(text, font)
        self.text_rect = self.text.get_rect()
        self.text_rect.center = self.rect.center

    def draw(self, screen):
        screen.blit(self.image, self.rect)
        screen.blit(self.text, self.text_rect)

    def update(self):
        mouse_pos = pg.mouse.get_pos()
        if self.rect.collidepoint(mouse_pos):
            if self.is_pressed:
                self.image = self.pressed_image
            else:
                self.image = self.idle_image

    def is_clicked(self, event):
        if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.is_pressed = True
                self.func()
            elif event.type == MOUSEBUTTONUP and event.button == 1:
                self.is_pressed = False
