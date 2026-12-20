# game_object.py - батьківський клас для всіх предметів гри. Спільний файл, його не змінюємо.

from pygame import *
from settings import TILE


def load_image(name, size=(TILE, TILE)):
    # картинка з папки img потрібного розміру
    # якщо файлу немає - рожевий квадрат, щоб було видно, якої картинки бракує
    try:
        picture = image.load('img/' + name).convert_alpha()
    except Exception:
        picture = Surface(size)
        picture.fill((255, 0, 255))
    return transform.scale(picture, size)


class GameObject(sprite.Sprite):
    def __init__(self, x, y, picture, size=(TILE, TILE)):
        super().__init__()
        self.image = load_image(picture, size)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def reset(self, window):
        window.blit(self.image, (self.rect.x, self.rect.y))
