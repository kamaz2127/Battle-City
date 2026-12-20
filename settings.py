# settings.py - налаштування гри. Спільний файл, його не змінюємо.

TILE = 40           # розмір клітинки поля
TANK = 34           # розмір танка (менший за клітинку, щоб проїжджати між стінами)
BULLET = 10         # розмір кулі

COLS = 15
ROWS = 15
FIELD_W = TILE * COLS   # ширина поля - 600
FIELD_H = TILE * ROWS   # висота поля - 600
PANEL_W = 200           # панель з рахунком справа
WIDTH = FIELD_W + PANEL_W
HEIGHT = FIELD_H
FPS = 60

PLAYER_SPEED = 3
ENEMY_SPEED = 2
BULLET_SPEED = 8

LIVES = 3
ENEMIES_TOTAL = 10      # скільки ворогів треба знищити
ENEMIES_AT_ONCE = 3     # скільки ворогів одночасно на полі
PLAYER_COOLDOWN = 400   # перезарядка гравця, мс
ENEMY_COOLDOWN = 1200   # перезарядка ворога, мс

LEVEL_FILE = 'levels/level1.txt'

# напрямок -> на скільки змінюються x і y за один крок
DIRS = {'up': (0, -1), 'down': (0, 1), 'left': (-1, 0), 'right': (1, 0)}
# напрямок -> кут повороту картинки (усі картинки танків намальовані дулом вгору)
ANGLES = {'up': 0, 'left': 90, 'down': 180, 'right': -90}

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (60, 60, 60)
