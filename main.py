# main.py - головний файл гри. Спільний файл, його не змінюємо.
# Він збирає гру з ваших файлів. Якщо чийсь файл ще не готовий або з помилкою,
# замість нього працює заглушка з stubs.py, а в консолі написано, що саме не так.
# Керування: стрілки - рух, пробіл - постріл.

import os
import sys
import importlib
import traceback

os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.getcwd())

from pygame import *
from settings import *

init()
window = display.set_mode((WIDTH, HEIGHT))
display.set_caption('Battle City')
clock = time.Clock()

import stubs

broken = set()


def report(part, error):
    # пише помилку в консоль один раз і вимикає цю частину гри
    if part in broken:
        return
    broken.add(part)
    print('[помилка]  ' + part + ': ' + type(error).__name__ + ': ' + str(error))
    if "attribute 'rect'" in str(error) or "attribute 'image'" in str(error) or 'Sprite' in str(error):
        print('           схоже, у __init__ не викликано __init__ батьківського класу (super().__init__)')
    if isinstance(error, SyntaxError):
        print('           файл ' + os.path.basename(str(error.filename)) + ', рядок ' + str(error.lineno))
    else:
        frames = traceback.extract_tb(error.__traceback__)
        for frame in reversed(frames):
            name = os.path.basename(frame.filename)
            if name not in ('main.py',):
                print('           файл ' + name + ', рядок ' + str(frame.lineno))
                break


def take(module_name, name):
    # бере клас або функцію з файлу учня, а якщо там ще нічого немає - з заглушок
    try:
        module = importlib.import_module(module_name)
    except Exception as error:
        report(module_name + '.py', error)
        print('[заглушка] ' + module_name + '.py -> ' + name)
        return getattr(stubs, name), False
    if hasattr(module, name):
        print('[готово]   ' + module_name + '.py -> ' + name)
        return getattr(module, name), True
    print('[заглушка] ' + module_name + '.py -> ' + name + ' ще не написано')
    return getattr(stubs, name), False


def safe(part, action):
    # виконує код учня; якщо він падає - пише помилку і більше його не викликає
    if part in broken:
        return None
    try:
        return action()
    except Exception as error:
        report(part, error)
        return None


def make(cls, stub_cls, part, *args):
    # створює об'єкт класу учня; якщо не вийшло - об'єкт заглушки
    if part not in broken:
        try:
            obj = cls(*args)
            if isinstance(obj, sprite.Sprite):
                obj.rect.x
                obj.image.get_size()
                sprite.Group(obj).empty()
            return obj
        except Exception as error:
            report(part, error)
    return stub_cls(*args)


print('--- Збираємо гру ---')
Player, player_ok = take('player', 'Player')
Enemy, enemy_ok = take('enemy', 'Enemy')
Bullet, bullet_ok = take('bullet', 'Bullet')
BrickWall, _ = take('walls', 'BrickWall')
SteelWall, _ = take('walls', 'SteelWall')
Base, base_ok = take('base', 'Base')
Gun, gun_ok = take('gun', 'Gun')
load_level, level_ok = take('level', 'load_level')
check_hits, hits_ok = take('collisions', 'check_hits')
Hud, hud_ok = take('hud', 'Hud')
draw_start, start_ok = take('menu', 'draw_start')
draw_game_over, over_ok = take('menu', 'draw_game_over')
menu_ok = start_ok and over_ok
print('--------------------')


def good_level(data):
    try:
        for key_name in ('bricks', 'steel', 'enemies'):
            for x, y in data[key_name]:
                int(x) + int(y)
        int(data['player'][0]) + int(data['player'][1])
        int(data['base'][0]) + int(data['base'][1])
        return len(data['enemies']) > 0
    except Exception:
        return False


class World:
    def __init__(self):
        data = None
        if level_ok:
            data = safe('level.py: load_level', lambda: load_level(LEVEL_FILE))
            if data is not None and not good_level(data):
                print('[помилка]  level.py: load_level повернула не той словник, беремо стандартну карту')
                data = None
        if data is None:
            data = stubs.load_level(LEVEL_FILE)

        self.walls = sprite.Group()
        for x, y in data['bricks']:
            self.walls.add(make(BrickWall, stubs.BrickWall, 'walls.py: BrickWall', x, y))
        for x, y in data['steel']:
            self.walls.add(make(SteelWall, stubs.SteelWall, 'walls.py: SteelWall', x, y))

        bx, by = data['base']
        self.base = make(Base, stubs.Base, 'base.py: Base', bx, by)
        self.base_group = sprite.Group(self.base)
        # перешкоди для танків: усі стіни і база
        self.blocks = sprite.Group(self.walls.sprites(), self.base)

        px, py = data['player']
        shift = (TILE - TANK) // 2
        self.player = make(Player, stubs.Player, 'player.py: Player', px + shift, py + shift)
        self.player_group = sprite.Group(self.player)
        self.player_gun = make(Gun, stubs.Gun, 'gun.py: Gun', PLAYER_COOLDOWN)

        self.spawn_points = [(x + shift, y + shift) for x, y in data['enemies']]
        self.enemies = sprite.Group()
        self.guns = {}
        self.spawned = 0
        self.spawn_timer = 0
        self.bullets = sprite.Group()
        self.hud = make(Hud, stubs.Hud, 'hud.py: Hud')
        self.stats = {'score': 0, 'lives': LIVES}
        self.finished = False
        self.win = False
        self.end_timer = 0

    def enemies_left(self):
        return ENEMIES_TOTAL - self.spawned + len(self.enemies)

    def spawn_enemy(self):
        self.spawn_timer -= 1
        if self.spawn_timer > 0:
            return
        self.spawn_timer = FPS * 2
        if len(self.enemies) >= ENEMIES_AT_ONCE or self.spawned >= ENEMIES_TOTAL:
            return
        point = self.spawn_points[self.spawned % len(self.spawn_points)]
        enemy = make(Enemy, stubs.Enemy, 'enemy.py: Enemy', point[0], point[1])
        tanks = sprite.Group(self.enemies.sprites(), self.player)
        if sprite.spritecollideany(enemy, tanks):
            return
        self.enemies.add(enemy)
        self.guns[enemy] = make(Gun, stubs.Gun, 'gun.py: Gun', ENEMY_COOLDOWN)
        self.spawned += 1

    def shoot(self, tank, gun, owner):
        if safe('gun.py: ready', lambda: gun.ready()):
            point = safe('gun.py: muzzle', lambda: gun.muzzle(tank))
            if point is None:
                return
            direction = getattr(tank, 'direction', 'up')
            bullet = make(Bullet, stubs.Bullet, 'bullet.py: Bullet', point[0], point[1], direction, owner)
            self.bullets.add(bullet)

    def step(self):
        if self.finished:
            self.end_timer -= 1
            return
        safe('player.py: update', lambda: self.player.update(self.blocks))
        self.spawn_enemy()
        for enemy in self.enemies.sprites():
            safe('enemy.py: update', lambda: enemy.update(self.blocks))
            if safe('enemy.py: want_shoot', lambda: enemy.want_shoot()):
                self.shoot(enemy, self.guns[enemy], 'enemy')
        for bullet in self.bullets.sprites():
            safe('bullet.py: update', lambda: bullet.update())
        safe('collisions.py: check_hits', lambda: check_hits(
            self.bullets, self.walls, self.enemies, self.player, self.base, self.stats))
        for enemy in list(self.guns):
            if not enemy.alive():
                del self.guns[enemy]

        lost = self.stats['lives'] <= 0 or not getattr(self.base, 'alive', True)
        won = self.spawned >= ENEMIES_TOTAL and len(self.enemies) == 0
        if lost or won:
            self.finished = True
            self.win = won and not lost
            self.end_timer = FPS
            if not menu_ok:
                print('Гра закінчена. Натисни пробіл, щоб почати знову.')

    def draw(self):
        window.fill(BLACK)
        self.walls.draw(window)
        self.base_group.draw(window)
        self.bullets.draw(window)
        self.enemies.draw(window)
        self.player_group.draw(window)
        safe('hud.py: draw', lambda: self.hud.draw(window, self.stats, self.enemies_left()))
        if 'hud.py: draw' in broken:
            stubs.Hud().draw(window, self.stats, self.enemies_left())


state = 'menu' if menu_ok else 'game'
world = World()

while True:
    for e in event.get():
        if e.type == QUIT:
            quit()
            sys.exit()
        if e.type == KEYDOWN and e.key == K_SPACE:
            if state == 'menu':
                state = 'game'
                world = World()
            elif state == 'over':
                state = 'menu' if menu_ok else 'game'
                world = World()
            elif state == 'game' and not world.finished:
                world.shoot(world.player, world.player_gun, 'player')

    if state == 'menu':
        window.fill(BLACK)
        safe('menu.py: draw_start', lambda: draw_start(window))
        if 'menu.py: draw_start' in broken:
            state = 'game'
    elif state == 'game':
        world.step()
        world.draw()
        if world.finished and world.end_timer <= 0:
            state = 'over'
    elif state == 'over':
        if menu_ok and 'menu.py: draw_game_over' not in broken:
            window.fill(BLACK)
            safe('menu.py: draw_game_over', lambda: draw_game_over(window, world.win, world.stats['score']))
        else:
            world.draw()

    display.update()
    clock.tick(FPS)
