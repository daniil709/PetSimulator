import time
from modules.clothes import ClothesMenu
from modules.buttons import *
from modules.food import FoodMenu
from modules.mini_game import *


class Game:
    def __init__(self):
        self.screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.background = load_image('../images/background.png', SCREEN_WIDTH, SCREEN_HEIGHT)
        self.coin = load_image('../images/money.png', ICON_SIZE, ICON_SIZE)
        self.happiness_image = load_image('../images/happiness.png', ICON_SIZE, ICON_SIZE)
        self.satiety_image = load_image('../images/satiety.png', ICON_SIZE, ICON_SIZE)
        self.health_image = load_image('../images/health.png', ICON_SIZE, ICON_SIZE)
        self.body = load_image('../images/dog.png', DOG_WIDTH, DOG_HEIGHT)
        self.background = pg.transform.scale(self.background, (SCREEN_WIDTH, SCREEN_HEIGHT))
        self.screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pg.display.set_caption("Виртуальный питомец")
        self.data = get_file('save.json')

        self.happiness = self.data['happiness']
        self.satiety = self.data['satiety']
        self.health = self.data['health']
        self.money = self.data['money']
        self.coins_per_second = self.data['coins_per_second']
        self.costs_of_upgrade = {}

        for key, value in self.data['costs_of_upgrade'].items():
            self.costs_of_upgrade[int(key)] = value

        self.mode = 'Main'
        button_x = SCREEN_WIDTH - BUTTON_WIDTH - PADDING
        self.eat_button = Button('ЕДА', button_x, PADDING + ICON_SIZE, func=self.food_menu_on)
        self.clothes_button = Button('ОДЕЖДА', button_x, PADDING + ICON_SIZE + 65, func=self.menu_on)
        self.game_button = Button('ИГРЫ', button_x, PADDING + ICON_SIZE + 130, func=self.game_on)
        self.upgrade_button = Button(
            'Улучшить',
            SCREEN_WIDTH - ICON_SIZE,
            0,
            width=BUTTON_WIDTH // 3,
            height=BUTTON_HEIGHT // 3,
            font='mini',
            func=self.increase_money
        )
        self.buttons = [self.eat_button, self.clothes_button, self.game_button, self.upgrade_button]

        self.INCREASE_COINS = pg.USEREVENT + 1
        pg.time.set_timer(self.INCREASE_COINS, 1000)
        self.DECREASE = pg.USEREVENT + 2
        pg.time.set_timer(self.DECREASE, 1000)
        self.clothes_menu = ClothesMenu(self, self.data['clothes'])
        self.food_menu = FoodMenu(self)
        self.mini_game = MiniGame(self)
        self.clock = pg.time.Clock()

        self.run()

    def update_data(self):
        self.data['happiness'] = self.happiness
        self.data['satiety'] = self.satiety
        self.data['health'] = self.health
        self.data['money'] = self.money
        self.data['coins_per_second'] = self.coins_per_second
        self.costs_of_upgrade = {}
        for key, value in self.data['costs_of_upgrade'].items():
            self.costs_of_upgrade[int(key)] = value
        self.data['clothes'] = []
        for item in self.clothes_menu.items:
            self.data['clothes'].append({
                "name": item.name,
                "price": item.price,
                "image": item.file,
                "is_using": item.is_using,
                "is_bought": item.is_bought,
            })

    def menu_on(self):
        self.mode = 'Clothes menu'

    def food_menu_on(self):
        self.mode = 'Food menu'

    def game_on(self):
        self.mode = 'Game'
        self.mini_game.new_game()

    def run(self):
        while True:
            self.event()
            self.update()
            self.draw()
            self.clock.tick(FPS)

    def increase_money(self):
        for cost, used in self.costs_of_upgrade.items():
            print('increase_money')
            if not used and self.money >= cost:
                print('increase_money1')
                self.coins_per_second += 1
                self.money -= cost
                self.costs_of_upgrade[cost] = True
                break

    def event(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                if self.mode != 'Game over':
                    self.update_data()
                    write_file('save.json', self.data)
                else:
                    base_data = get_file('base_data.json')
                    write_file('save.json', base_data)
                pg.quit()
                exit()

            if self.mode != 'Game over':
                if event.type == pg.KEYDOWN:
                    # print(event.key)
                    if event.key == pg.K_ESCAPE:
                        self.mode = 'Main'
                        # print(event.key)

                if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                    self.money += self.coins_per_second

                if event.type == self.INCREASE_COINS:
                    self.money += self.coins_per_second
                    time.time()

                if event.type == self.DECREASE:
                    chance = random.randint(1, 10)

                    if chance <= 5:
                        self.satiety -= 1
                    elif 5 < chance <= 9:
                        self.happiness -= 1
                    else:
                        self.health -= 1
            else:
                if event.type == pg.KEYDOWN:
                    self.mode = 'Main'

            if self.mode == 'Main':
                for button in self.buttons:
                    button.is_clicked(event)
            elif self.mode == 'Clothes menu':
                self.clothes_menu.is_clicked(event)
            elif self.mode == 'Food menu':
                self.food_menu.is_clicked(event)

    def update(self):
        if self.mode == 'Clothes menu':
            self.clothes_menu.update()
        elif self.mode == 'Food menu':
            self.food_menu.update()
        elif self.mode == 'Game':
            self.mini_game.update()
        else:
            for button in self.buttons:
                button.update()

        if self.happiness <= 0:
            self.happiness = 0
        elif self.satiety <= 0:
            self.satiety = 0
        elif self.health <= 0:
            self.health = 0

        if self.happiness <= 0 or self.satiety <= 0 or self.health <= 0:
            self.mode = 'Game over'


    def draw_hint(self):
        self.screen.blit(text_render('ESC — Bыход.', 'mini'), (150, 110))

    def draw(self):
        self.screen.blit(self.background, (0, 0))
        self.screen.blit(self.happiness_image, (PADDING, PADDING))
        self.screen.blit(self.satiety_image, (PADDING, PADDING + 75))
        self.screen.blit(self.health_image, (PADDING, PADDING + 150))
        self.screen.blit(text_render(self.happiness), (PADDING + ICON_SIZE, PADDING * 6))
        self.screen.blit(text_render(self.satiety), (PADDING + ICON_SIZE, PADDING * 6 + 75))
        self.screen.blit(text_render(self.health), (PADDING + ICON_SIZE, PADDING * 6 + 150))
        self.screen.blit(self.coin, (PADDING + 807, PADDING))
        self.screen.blit(text_render(self.money), (SCREEN_WIDTH - 160, PADDING * 7))
        self.screen.blit(self.body, (SCREEN_WIDTH // 2 - DOG_WIDTH // 2, DOG_Y))

        for button in self.buttons:
            button.draw(self.screen)

        for item in self.clothes_menu.items:
            if item.is_using:
                self.screen.blit(item.full_image, (SCREEN_WIDTH // 2 - DOG_WIDTH // 2, DOG_Y))

        if self.mode == 'Clothes menu':
            self.clothes_menu.draw(self.screen)
            self.draw_hint()
        elif self.mode == 'Food menu':
            self.food_menu.draw(self.screen)
            self.draw_hint()
        elif self.mode == 'Game':
            self.mini_game.draw(self.screen)
        elif self.mode == 'Game over':
            game_over_text = text_render('ПРОИГРЫШ', font='maxi', font_color='red')
            game_over_text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            self.screen.blit(game_over_text, game_over_text_rect)

        pg.display.flip()


if __name__ == "__main__":
    Game()
