import pygame as pg
import json

pg.init()
main_font = pg.font.Font(None, 40)
mini_font = pg.font.Font(None, 20)
maxi_font = pg.font.Font(None, 200)


def text_render(text, font='main', font_color='black'):
    text_surface = None

    if font == 'main':
        text_surface = main_font.render(str(text), True, font_color)
    elif font == 'mini':
        text_surface = mini_font.render(str(text), True, font_color)
    elif font == 'maxi':
        text_surface = maxi_font.render(str(text), True, font_color)

    return text_surface


def load_image(file, width, height):
    image = pg.image.load(file).convert_alpha()
    image = pg.transform.scale(image, (width, height))
    return image


def get_file(file_name: str):
    with open(file_name, 'r', encoding='utf-8') as file:
        return json.load(file)


def write_file(file_name: str, data: dict):
    with open(file_name, 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
