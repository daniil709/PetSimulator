import os
import random
import pygame as pg
from modules.functions import load_image, text_render
from modules.constants import *


class Toy(pg.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.toys_images = '../images/toys'
        self.list_of_toys = self.get_toy_list()
        self.random_toy = random.choice(self.list_of_toys)
        self.image = load_image(f'{self.toys_images}/{self.random_toy}', TOY_SIZE, TOY_SIZE)
        self.rect = self.image.get_rect()
        self.rect.y = 30
        self.rect.x = random.randint(MENU_NAV_XPAD, SCREEN_WIDTH - MENU_NAV_XPAD - self.image.get_width())
        self.speedy = random.randint(1, 3)

    def get_toy_list(self):
        toy_list = list()

        for toy in os.listdir(self.toys_images):
            toy_list.append(toy)

        return toy_list

    def update(self):
        self.rect.y += self.speedy


class Dog(pg.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = load_image('../images/dog.png', DOG_WIDTH // 2, DOG_HEIGHT // 2)
        self.rect = self.image.get_rect()
        self.rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT - MENU_NAV_YPAD - 10)

    def update(self):
        keys = pg.key.get_pressed()

        if keys[pg.K_a]:
            self.rect.x -= 5
        elif keys[pg.K_d]:
            self.rect.x += 5

        if self.rect.x <= MENU_NAV_XPAD:
            self.rect.x += 5
        elif self.rect.x >= SCREEN_WIDTH - MENU_NAV_XPAD - DOG_WIDTH // 2:
            self.rect.x -= 5


class MiniGame:
    dog: Dog
    toys: pg.sprite.Group
    score: int
    start_time: int
    duration: int

    def __init__(self, game):
        self.game = game
        self.background = load_image('../images/game_background.png', SCREEN_WIDTH, SCREEN_HEIGHT)
        self.new_game()

    def new_game(self):
        self.dog = Dog()
        self.toys = pg.sprite.Group()
        self.score = 0
        self.start_time = pg.time.get_ticks()
        self.duration = 1000 * 30

    def update(self):
        if random.randint(50, 100) == 75:
            self.toys.add(Toy())
        self.dog.update()
        self.toys.update()

        hits = pg.sprite.spritecollide(self.dog, self.toys, True, pg.sprite.collide_rect_ratio(0.6))
        self.score += len(hits)

        if pg.time.get_ticks() - self.start_time > self.duration:
            self.game.happiness += self.score // 2
            self.game.mode = 'Main'

    def draw(self, screen):
        screen.blit(self.background, (0, 0))
        screen.blit(self.dog.image, self.dog.rect)
        screen.blit(text_render(self.score), (MENU_NAV_XPAD + 20, 80))
        self.toys.draw(screen)
