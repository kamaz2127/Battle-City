# bullet.py - куля
# Що має вийти: куля летить у свій бік і зникає, коли вилітає за поле.
#
# Змінюєш тільки цей файл. Кожен рядок пишеш сам.
# Перевірка: запусти main.py і стріляй пробілом. Поки клас не написано, куля зникає одразу.
# (стріляти танк почне, коли буде готовий gun.py, а влучати - коли буде готовий collisions.py)
#
# Що потрібно main.py (назви мають збігатися точно):
#   клас Bullet, дочірній від GameObject
#   Bullet(x, y, direction, owner)  - x, y - центр кулі; owner - 'player' або 'enemy'
#   update(self)                     - main викликає його 60 разів на секунду
#   self.direction, self.owner       - їх читає collisions.py


# Крок 0. Імпорт
#   усе з pygame, усе з settings, GameObject з game_object


# Крок 1. Клас Bullet і __init__(self, x, y, direction, owner)
#   __init__ батьківського класу: картинка 'bullet.png', розмір (BULLET, BULLET)
#   x і y - це центр кулі, а не кут: перестав rect.center на (x, y)
#   збережи direction і owner
#   швидкість - BULLET_SPEED


# Крок 2. update(self) - політ
#   DIRS[напрямок] дає пару чисел: як міняються x і y (наприклад, 'left' -> (-1, 0))
#   x змінюється на перше число * швидкість, y - на друге * швидкість


# Крок 3. Вихід за поле (кінець update)
#   куля повністю вилетіла за поле -> self.kill()
#   (поле - від 0 до FIELD_W по x і від 0 до FIELD_H по y;
#    у rect є left, right, top, bottom - зручно перевіряти кожен край)


#Не міг ніяк перевірити чи робоче 
#до слова

from pygame import *
from settings import *
from game_object import GameObject


class Bullet(GameObject):
    def __init__(self, x, y, direction, owner):
        super().__init__(x, y, 'bullet.png', (BULLET, BULLET))
        self.rect.center = (x, y)
        self.direction = direction
        self.owner = owner
        self.speed = BULLET_SPEED

    def update(self):
        dx, dy = DIRS[self.direction]
        self.rect.x += dx * self.speed
        self.rect.y += dy * self.speed

        if (self.rect.right < 0 or self.rect.left > FIELD_W
                or self.rect.bottom < 0 or self.rect.top > FIELD_H):
            self.kill()
