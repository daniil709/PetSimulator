from constants import *
from functions import load_image, text_render
from modules.buttons import Button


class Item:
    def __init__(self, name, price, file, is_bought, is_using):
        self.name = name
        self.price = price
        self.file = file
        self.is_bought = is_bought
        self.is_using = is_using

        self.image = load_image(file, DOG_WIDTH // 1.7, DOG_HEIGHT // 1.7)
        self.full_image = load_image(file, DOG_WIDTH, DOG_HEIGHT)


class ClothesMenu:
    def __init__(self, game, data):
        self.game = game
        self.menu_page = load_image('../images/menu/menu_page.png', SCREEN_WIDTH, SCREEN_HEIGHT)

        self.bottom_label_on = load_image('../images/menu/bottom_label_on.png', SCREEN_WIDTH, SCREEN_HEIGHT)
        self.bottom_label_off = load_image('../images/menu/bottom_label_off.png', SCREEN_WIDTH, SCREEN_HEIGHT)
        self.top_label_off = load_image('../images/menu/top_label_off.png', SCREEN_WIDTH, SCREEN_HEIGHT)
        self.top_label_on = load_image('../images/menu/top_label_on.png', SCREEN_WIDTH, SCREEN_HEIGHT)

        self.items = [Item(*item.values()) for item in data]

        self.current_item = 0

        self.use_text = text_render('Надето')
        self.use_text_rect = self.use_text.get_rect()
        self.use_text_rect.midright = (SCREEN_WIDTH - 150, 130)

        self.buy_text = text_render('Куплено')
        self.buy_text_rect = self.buy_text.get_rect()
        self.buy_text_rect.midright = (SCREEN_WIDTH - 140, 200)

        self.name_text = text_render(self.items[self.current_item].name)
        self.name_text_rect = self.name_text.get_rect()
        self.name_text_rect.center = (SCREEN_WIDTH // 2, 120)

        self.price_text = text_render(self.items[self.current_item].price)
        self.price_text_rect = self.price_text.get_rect()
        self.price_text_rect.center = (SCREEN_WIDTH // 2, 180)

        self.item_rect = self.items[self.current_item].image.get_rect()
        self.item_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

        self.next_button = Button(
            'Вперёд',
            SCREEN_WIDTH - MENU_NAV_XPAD - BUTTON_WIDTH,
            SCREEN_HEIGHT - MENU_NAV_YPAD,
            width=BUTTON_WIDTH // 1.2,
            height=BUTTON_HEIGHT // 1.2,
            func=self.to_next
        )

        self.previous_button = Button(
            'Назад',
            MENU_NAV_XPAD + 30,
            SCREEN_HEIGHT - MENU_NAV_YPAD,
            width=BUTTON_WIDTH // 1.2,
            height=BUTTON_HEIGHT // 1.2,
            func=self.to_prev
        )

        self.buy_button = Button(
            'Купить',
            SCREEN_WIDTH // 2 - BUTTON_WIDTH // 3,
            SCREEN_HEIGHT // 2 + 95,
            width=BUTTON_WIDTH // 1.5,
            height=BUTTON_HEIGHT // 1.5,
            func=self.buy
        )

        self.use_button = Button(
            'Надеть',
            MENU_NAV_XPAD + 30,
            SCREEN_HEIGHT - MENU_NAV_YPAD - 55,
            width=BUTTON_WIDTH // 1.2,
            height=BUTTON_HEIGHT // 1.2,
            func=self.use_item
        )

    def to_next(self):
        if self.current_item != len(self.items):
            self.current_item += 1

    def to_prev(self):
        if self.current_item != 0:
            self.current_item -= 1

    def buy(self):
        if self.game.money >= self.items[self.current_item].price:
            self.game.money -= self.items[self.current_item].price
            self.items[self.current_item].is_bought = True

    def use_item(self):
        self.items[self.current_item].is_using = not self.items[self.current_item].is_using

    def update(self):
        self.next_button.update()
        self.previous_button.update()
        self.buy_button.update()
        self.use_button.update()

    def is_clicked(self, event):
        self.next_button.is_clicked(event)
        self.previous_button.is_clicked(event)
        self.buy_button.is_clicked(event)
        self.use_button.is_clicked(event)

    def draw(self, screen):
        screen.blit(self.menu_page, (0, 0))
        screen.blit(self.items[self.current_item].image, self.item_rect)

        if self.items[self.current_item].is_bought:
            screen.blit(self.bottom_label_on, (0, 0))
        else:
            screen.blit(self.bottom_label_off, (0, 0))

        if self.items[self.current_item].is_using:
            screen.blit(self.top_label_on, (0, 0))
        else:
            screen.blit(self.top_label_off, (0, 0))

        self.next_button.draw(screen)
        self.previous_button.draw(screen)
        self.buy_button.draw(screen)
        self.use_button.draw(screen)

        screen.blit(self.use_text, self.use_text_rect)
        screen.blit(self.buy_text, self.buy_text_rect)
        screen.blit(self.name_text, self.name_text_rect)
        screen.blit(self.price_text, self.price_text_rect)
