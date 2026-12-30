# enemy.py - ворожий танк
# Що має вийти: ворог сам їздить по полю, коли впирається в стіну - повертає
# у випадковий бік, а час від часу хоче стріляти.
#
# Змінюєш тільки цей файл. Кожен рядок пишеш сам.
# Перевірка: запусти main.py. Поки клас не написано, вороги з'являються і стоять.
#
# Що потрібно main.py (назви мають збігатися точно):
#   клас Enemy, дочірній від GameObject
#   Enemy(x, y)           - створення ворога
#   update(self, walls)   - main викликає його 60 разів на секунду
#   want_shoot(self)      - повертає True, коли ворог хоче вистрілити
#   self.direction        - 'up', 'down', 'left' або 'right'


# Крок 0. Імпорт
#   choice і randint з random
import pygame
import settings
from game_object import GameObject
from random import choice
from random import randint
#   усе з pygame, усе з settings, GameObject з game_object


# Крок 1. Клас Enemy і __init__(self, x, y)
#   __init__ батьківського класу: картинка 'enemy.png', розмір (TANK, TANK)
#   original - картинка без повороту
#   швидкість ENEMY_SPEED, напрямок 'down'
#   одразу поверни картинку вниз (transform.rotate, кут з ANGLES)
#   timer - випадкове число від 60 до 180: скільки кадрів їхати до наступного повороту
class Enemy(GameObject):
    def __init__(self, x, y):
        super().__init__(x, y, 'enemy.png', (settings.TANK, settings.TANK))
        self.original = self.image.copy()
        self.speed = settings.ENEMY_SPEED
        self.direction = 'down'
        self.image = pygame.transform.rotate(self.original, settings.ANGLES[self.direction])
        self.timer = randint(60, 180)



# Крок 2. Метод turn(self) - поворот у випадковий бік
#   новий напрямок - choice зі списку чотирьох напрямків
#   поверни картинку під новий напрямок
#   timer - знову випадковий, як у кроці 1
    def turn(self):
        self.direction = choice(['up', 'down', 'left', 'right'])
        self.image = pygame.transform.rotate(self.original, settings.ANGLES[self.direction])
        self.timer = randint(60, 180)


# Крок 3. update(self, walls)
#   запам'ятай координати до руху
#   у словнику DIRS для кожного напрямку записано, як міняються x і y (наприклад, 'up' -> (0, -1))
#   x змінюється на перше число * швидкість, y - на друге * швидкість
#   ворог виїхав за поле або наїхав на стіну -> координати назад і turn()
#   timer меншає на 1; дійшов до нуля -> turn()
    def update(self, walls):
        old_x, old_y = self.rect.x, self.rect.y
        dx, dy = settings.DIRS[self.direction]
        self.rect.x += dx * self.speed
        self.rect.y += dy * self.speed

        out_of_bounds = (
            self.rect.left < 0
            or self.rect.right > settings.WIDTH
            or self.rect.top < 0
            or self.rect.bottom > settings.HEIGHT
        )
        hit_wall = any(self.rect.colliderect(wall.rect) for wall in walls)

        if out_of_bounds or hit_wall:
            self.rect.x, self.rect.y = old_x, old_y
            self.turn()
            return

        self.timer -= 1
        if self.timer <= 0:
            self.turn()

# Крок 4. want_shoot(self)
#   повертає True приблизно раз на секунду, решту часу False
#   підказка: randint(1, 60) == 1 спрацьовує в середньому раз на 60 кадрів
    def want_shoot(self):
        return randint(1, 60) == 1