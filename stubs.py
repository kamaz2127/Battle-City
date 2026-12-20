# stubs.py - заглушки. Спільний файл, його не змінюємо.
# main.py бере їх, поки чийсь файл ще не готовий або з помилкою.
# Заглушки нічого не вміють: танки стоять, кулі не літають. Вони лише не дають грі впасти.

from pygame import *
from settings import *
from game_object import GameObject


class Player(GameObject):
    def __init__(self, x, y):
        super().__init__(x, y, 'player.png', (TANK, TANK))
        self.direction = 'up'

    def update(self, walls):
        pass

    def respawn(self):
        pass


class Enemy(GameObject):
    def __init__(self, x, y):
        super().__init__(x, y, 'enemy.png', (TANK, TANK))
        self.direction = 'down'

    def update(self, walls):
        pass

    def want_shoot(self):
        return False


class Bullet(GameObject):
    def __init__(self, x, y, direction, owner):
        super().__init__(x, y, 'bullet.png', (BULLET, BULLET))
        self.direction = direction
        self.owner = owner

    def update(self):
        self.kill()


class BrickWall(GameObject):
    def __init__(self, x, y):
        super().__init__(x, y, 'brick.png')

    def hit(self):
        pass


class SteelWall(GameObject):
    def __init__(self, x, y):
        super().__init__(x, y, 'steel.png')

    def hit(self):
        pass


class Base(GameObject):
    def __init__(self, x, y):
        super().__init__(x, y, 'base.png')
        self.alive = True

    def destroy(self):
        pass


class Gun:
    def __init__(self, cooldown):
        pass

    def ready(self):
        return False

    def muzzle(self, tank):
        return (0, 0)


class Hud:
    def draw(self, window, stats, enemies_left):
        draw.rect(window, GRAY, (FIELD_W, 0, PANEL_W, HEIGHT))


def load_level(filename):
    # файл карти тут не читається - це завжди одна й та сама маленька карта
    return {
        'bricks': [(240, 520), (280, 520), (320, 520), (240, 560), (320, 560),
                   (80, 160), (80, 200), (480, 160), (480, 200), (200, 360), (360, 360)],
        'steel': [(240, 280), (280, 280), (320, 280)],
        'player': (200, 560),
        'enemies': [(0, 0), (280, 0), (560, 0)],
        'base': (280, 560),
    }


def check_hits(bullets, walls, enemies, player, base, stats):
    pass


def draw_start(window):
    pass


def draw_game_over(window, win, score):
    pass
