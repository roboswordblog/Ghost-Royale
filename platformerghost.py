import pygame
import math
from abc import ABC, abstractmethod
import random

pygame.init()
window = pygame.display.set_mode((928, 512))
pygame.display.set_caption("A PLATFORMER THING")
width, height = 928, 512
font = pygame.font.SysFont(None, 24)
world_map = []
map_file = open("levels.txt", "r")
void = open("nothing", "r")
tile_size = 32
# change deathy
death_y = 480
# add colors
RED = (255, 0, 0)
GREY = (128, 128, 128)
ORANGE = (255, 165, 0)
GREEN = (0, 128, 0)
player_speed = 0.5
vec = pygame.math.Vector2
px, py = 0, 0
block_group = pygame.sprite.Group()
damage_group = pygame.sprite.Group()
sike_group = pygame.sprite.Group()
zombie_group = pygame.sprite.Group()
killed = 0
coins = 0
gravity = 0.1
wins = 0
damage = 10


def get_coins():
    global coins, wins
    data = void.read().split("\n")
    coins = data[0]
    wins = data[1]


get_coins()
print(coins)
print(wins)


def write(text, color, pos, size):
    font = pygame.font.SysFont('Arial', size)
    img = font.render(text, True, color)
    window.blit(img, pos)


def draw_coins():
    global coins
    write(f"Coins {coins}", (0, 0, 0), (75, 75), 15)


button_list = []


class Button:
    def __init__(self, show, function, x, y, w, h, color1, color2, text, size):
        self.rect = pygame.Rect(x, y, w, h)
        self.show = show
        self.x, self.y, self.w, self.h = x, y, w, h
        self.function = function
        self.color1 = color1
        self.color2 = color2
        self.size = size
        if text:
            self.text = text

    def usage(self):
        if self.show:
            self.function()

    def draw(self):
        if self.show:
            pygame.draw.rect(window, self.color1, self.rect)
            write(self.text, self.color2, (int(self.x + self.w / 4), int(self.y + self.h / 4)), self.size)


runner = True


def quit():
    button_list.clear()
    global runner
    runner = False


runns = True


def exit_lead(exit_lead_button):
    global runns
    if exit_lead_button in button_list:
        button_list.remove(exit_lead_button)
    for button in button_list:
        button.show = True
    runns = False


def leaderboardfunc():
    global exit_lead_button
    for button in button_list:
        button.show = False
    quitter = Button(True, lambda: exit_lead(quitter), 75, 50, 25, 25, (255, 0, 0), (255, 255, 255), "X", 15)
    exit_lead_button = lambda: quitter(quitter)
    button_list.append(quitter)
    global runns
    runns = True
    while runns:
        window.fill((150, 75, 0))
        mouse_pos = pygame.mouse.get_pos()
        mouse_buttons = pygame.mouse.get_pressed()
        for button in button_list:
            button.draw()
            if mouse_buttons[0]:
                if mouse_pos[0] > button.x and mouse_pos[0] < button.x + button.w and mouse_pos[1] > button.y and \
                        mouse_pos[
                            1] < button.y + button.h:
                    button.usage()
            write("Leaderboard", (255, 255, 0), (200, 50), 75)
            write("1. Anmol Version: pre-alpha 1.2", (255, 255, 0), (200, 200), 30)
            write("SHOUT OUT TO VRISAN", (255, 255, 0), (100, 230), 30)
            write("2. Nikhil Version: pre-alpha 1", (255, 255, 0), (200, 260), 30)
            write("3. Dominic(Only got the farthest) Version: pre-alpha 1", (255, 255, 0), (200, 290), 30)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                runns = False
                pygame.quit()
                return
        pygame.display.update()


def guidefunc():
    global exit_lead_button
    for button in button_list:
        button.show = False
    quitter = Button(True, lambda: exit_lead(quitter), 75, 50, 25, 25, (255, 0, 0), (255, 255, 255), "X", 15)
    exit_lead_button = lambda: quitter(quitter)
    button_list.append(quitter)
    global runns
    runns = True
    while runns:
        window.fill((150, 75, 0))
        mouse_pos = pygame.mouse.get_pos()
        mouse_buttons = pygame.mouse.get_pressed()
        for button in button_list:
            button.draw()
            if mouse_buttons[0]:
                if mouse_pos[0] > button.x and mouse_pos[0] < button.x + button.w and mouse_pos[1] > button.y and \
                        mouse_pos[
                            1] < button.y + button.h:
                    button.usage()
            write("Guide", (0, 255, 0), (200, 50), 75)
            write("1.Dont fall into the void, or fall into lava, or let your health bar drop to 0. ", (255, 255, 255),
                  (200, 200), 20)
            write("SHOUT OUT TO NIKHIL", (255, 255, 255), (100, 230), 30)
            write("2.Destroy ghosts with your fists(theres a few mini bosses, and a final one.)", (255, 255, 255),
                  (200, 260), 20)
            write("3. Lava oneshots, sike you fall through, acid sucks your hp, stone is normal.", (255, 255, 255),
                  (200, 290), 20)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                runns = False
                pygame.quit()
                return
        pygame.display.update()


def exit_lead_shop(buttons_to_remove):
    global runns
    # The for loop now correctly iterates over the list
    for button in buttons_to_remove:
        if button in button_list:
            button_list.remove(button)
    # Re-show the main menu buttons
    for button in button_list:
        button.show = True
    runns = False


def speed():
    global coins, player_speed
    if int(coins) >= 100:
        coins = str(int(coins) - 100)
        player_speed += 0.2


def grav_buff():
    global coins, gravity
    if int(coins) >= 500:
        coins = str(int(coins) - 500)
        gravity -= 0.01


def damage_buff():
    global coins, damage
    if int(coins) >= 200:
        coins = str(int(coins) - 200)
        damage += 10


def shopfunc():
    global runns
    for button in button_list:
        button.show = False

    # CORRECTED LINE: Pass `quitter` inside a list `[]`
    quitter = Button(True, lambda: exit_lead_shop([quitter]), 75, 50, 25, 25, (255, 0, 0), (255, 255, 255), "X", 15)

    # You had this line twice, which isn't a problem but can be confusing
    speeder = Button(True, lambda: speed(), 300, 200, 300, 50, (0, 0, 255), (0, 175, 255), "Gain SPEED: 100 coins", 20)
    graver = Button(True, lambda: grav_buff(), 300, 300, 300, 50, (0, 0, 255), (0, 175, 255), "Gain Gravity: 500 coins",
                    20)
    damager = Button(True, lambda: damage_buff(), 300, 400, 300, 50, (0, 0, 255), (0, 175, 255),
                     "Gain Strenght: 200 coins", 20)
    button_list.append(quitter)
    button_list.append(speeder)
    button_list.append(graver)
    button_list.append(damager)
    global runns
    runns = True
    while runns:
        window.fill((0, 175, 255))
        draw_coins()
        mouse_pos = pygame.mouse.get_pos()
        mouse_buttons = pygame.mouse.get_pressed()
        for button in button_list:
            button.draw()
            if mouse_buttons[0]:
                if mouse_pos[0] > button.x and mouse_pos[0] < button.x + button.w and mouse_pos[1] > button.y and \
                        mouse_pos[1] < button.y + button.h:
                    button.usage()
            write("Shop", (0, 0, 255), (300, 50), 75)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                runns = False
                pygame.quit()
                return
        pygame.display.update()


def start():
    start = Button(True, quit, 375, 175, 225, 60, (255, 255, 255), (255, 0, 0), "PLAY", 40)
    button_list.append(start)
    leaderboard = Button(True, leaderboardfunc, 300, 250, 400, 60, (255, 255, 0), (150, 75, 0), "Leaderboard", 40)
    button_list.append(leaderboard)
    guide = Button(True, guidefunc, 375, 325, 225, 60, (150, 75, 0), (0, 255, 0), "GUIDE", 40)
    button_list.append(guide)
    shop = Button(True, shopfunc, 375, 400, 225, 60, (0, 0, 155), (0, 175, 255), "SHOP", 40)
    button_list.append(shop)
    funny_trolls = ["Please do not try to summon a ghost upon ground-a person",
                    "Jumping on lava is not advised-a person", "Always jump off the cliffs with p2w enchants", "", "",
                    "", ""]
    global runner
    while runner:
        window.fill((135, 206, 235))
        write("GHOST ROYALE", (255, 255, 200), (200, 50), 75)
        mouse_pos = pygame.mouse.get_pos()
        mouse_buttons = pygame.mouse.get_pressed()
        for button in button_list:
            button.draw()
            if mouse_buttons[0]:
                if mouse_pos[0] > button.x and mouse_pos[0] < button.x + button.w and mouse_pos[1] > button.y and \
                        mouse_pos[1] < button.y + button.h:
                    button.usage()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                runner = False
        pygame.display.update()
    return


class Zombie(pygame.sprite.Sprite):
    def __init__(self, x, y, d, hp=50, speed=1, typeo=1):
        pygame.sprite.Sprite.__init__(self)
        self.rect = pygame.Rect(x, y, tile_size, tile_size * 2)
        self.distance = d * 32
        self.x = x
        self.y = y
        self.color = (255, 255, 200)
        self.mov = 0
        self.dir = -1
        self.hp = hp
        self.speed = speed
        self.type = typeo

    def move(self):
        if self.mov < self.distance:
            self.x += self.dir / 10
            self.mov += self.speed
        else:
            self.dir *= -1
            self.mov = 0

    def checkdeath(self):
        global killed, coins, wins
        if self.hp <= 0:
            self.kill()
            coins = str(int(coins) + 2)
            if self.type == 2:
                killed += 1
                coins = str(int(coins) + 10)
                if killed == 10:
                    while True:
                        win = int(wins)
                        win += 1
                        wins = str(win)
                        write(
                            "VICTORY ROYALE NUMBER ONE VICTORY ROYALE NUMBER ONE VICTORY ROYALE NUMBER ONE VICTORY ROYALE NUMBER ONE VICTORY ROYALE NUMBER ONE VICTORY ROYALE NUMBER ONE VICTORY ROYALE NUMBER ONE VICTORY ROYALE NUMBER ONE VICTORY ROYALE NUMBER ONE VICTORY ROYALE NUMBER ONE VICTORY ROYALE NUMBER ONE VICTORY ROYALE NUMBER ONE VICTORY ROYALE NUMBER ONE VICTORY ROYALE NUMBER ONE VICTORY ROYALE NUMBER ONE ",
                            (255, 255, 255), (20, 256), 100)
                        pygame.display.update()
        if self.y > death_y:
            self.kill()

    def collide(self, collider):
        player_rect = pygame.Rect(collider.rectx, collider.recty, tile_size, tile_size * 2)
        if self.rect.colliderect(player_rect):
            self.attack(collider)

    def attack(self, person):
        person.hp -= 0.1

    def draw(self, surface, offset):
        pygame.draw.rect(surface, self.color, (self.x - offset.x, self.y - offset.y, tile_size, tile_size * 2))

    def update(self):
        self.rect = pygame.Rect(self.x, self.y, tile_size, tile_size * 2)
        self.move()


class Block(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.x = x
        self.y = y

    def draw(self, surface, offset):
        pygame.draw.rect(surface, GREY,
                         (self.x - offset.x, self.y - offset.y, tile_size, tile_size))

    def collide(self, collider):
        block_rect = pygame.Rect(self.x, self.y, tile_size, tile_size)
        player_rect = pygame.Rect(collider.rectx, collider.recty, tile_size, tile_size * 2)

        if block_rect.colliderect(player_rect):
            # Find overlap distances
            dx_left = player_rect.right - block_rect.left  # overlap if hitting from left
            dx_right = block_rect.right - player_rect.left  # overlap if hitting from right
            dy_top = player_rect.bottom - block_rect.top  # overlap if hitting from top
            dy_bottom = block_rect.bottom - player_rect.top  # overlap if hitting from bottom

            # Pick smallest overlap (closest side)
            min_overlap = min(dx_left, dx_right, dy_top, dy_bottom)

            if min_overlap == dx_left:
                return "left"  # player is hitting from left → push them back left
            elif min_overlap == dx_right:
                return "right"  # player is hitting from right → push them back right
            elif min_overlap == dy_top:
                return "top"  # player is hitting from top → push them up
            elif min_overlap == dy_bottom:
                return "bottom"  # player is hitting from bottom → push them down
        return None


# voidw = open("nothing", "w")
class SikeBlock(pygame.sprite.Sprite):
    def __init__(self, x, y, color):
        pygame.sprite.Sprite.__init__(self)
        self.x = x
        self.y = y
        self.color = color

    def draw(self, surface, offset):
        pygame.draw.rect(surface, self.color,
                         (self.x - offset.x, self.y - offset.y, tile_size, tile_size))


class DamageSprite(pygame.sprite.Sprite):
    def __init__(self, x, y, color, damage):
        pygame.sprite.Sprite.__init__(self)
        self.x = x
        self.y = y
        self.color = color
        self.damage = damage

    def draw(self, surface, offset):
        pygame.draw.rect(surface, self.color,
                         (self.x - offset.x, self.y - offset.y, tile_size, tile_size))

    def collision(self, collider):
        damage_rect = pygame.Rect(self.x, self.y, tile_size, tile_size)
        player_rect = pygame.Rect(collider.rectx, collider.recty, tile_size, tile_size * 2)

        if damage_rect.colliderect(player_rect):
            player.hp -= self.damage


def make_map():
    global px, py
    block_group.empty()
    damage_group.empty()
    sike_group.empty()
    zombie_group.empty()

    with open("levels.txt", "r") as f:
        for i, line in enumerate(f.read().split("\n")):
            tiles = line.split(",")
            for j, tile in enumerate(tiles):
                if tile == "w":
                    block = Block(j * tile_size, i * tile_size)
                    block_group.add(block)
                if tile == "P":
                    px = j * tile_size
                    py = i * tile_size - tile_size
                if tile == "l":
                    damagesprite = DamageSprite(j * tile_size, i * tile_size, ORANGE, 100)
                    damage_group.add(damagesprite)
                if tile == "s":
                    sike = SikeBlock(j * tile_size, i * tile_size, (144, 238, 144))
                    sike_group.add(sike)
                if tile == "z":
                    zombie = Zombie(j * tile_size, i * tile_size, 50)
                    zombie_group.add(zombie)
                if tile == "Z":
                    zombie = Zombie(j * tile_size, i * tile_size, 150, 500, 2, typeo=2)
                    zombie_group.add(zombie)
                if tile == "a":
                    acid = DamageSprite(j * tile_size, i * tile_size, GREEN, 2)
                    damage_group.add(acid)
                if tile == "p":
                    sike = SikeBlock(j * tile_size, i * tile_size, (255, 192, 203))
                    sike_group.add(sike)


make_map()


class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.sx = x
        self.sy = y
        self.rectx = self.x
        self.recty = self.y
        self.inair = False
        self.gravity = gravity
        self.hp = 100

    def respawn(self):
        make_map()
        self.hp = 100
        self.x = self.sx
        self.y = self.sy
        self.vel_y = 0

    def check_death(self):
        if self.y >= death_y:
            self.respawn()
        for damage in damage_group:
            damage.collision(self)
        for zombie in zombie_group:
            zombie.collide(player)
        if self.hp <= 0:
            self.respawn()

    def draw_hpbar(self):
        pygame.draw.rect(window, RED, (70, 400, 140, 20))
        pygame.draw.rect(window, (144, 238, 144), (70, 400, 40 + player.hp, 20))
        write("HP", (0, 0, 0), (70, 402), 20)

    def draw(self, surface, offset):
        pygame.draw.rect(surface, RED,
                         (self.x - offset.x, self.y - offset.y, tile_size, tile_size * 2))

    def update(self):
        self.check_death()
        if self.inair:
            self.y += self.gravity
        self.rectx = self.x
        self.recty = self.y
        self.inair = True

        for block in [b for b in block_group if abs(b.x - self.x) < 64 and abs(b.y - self.y) < 64]:
            side = block.collide(self)
            if side == "left":
                self.x = block.x - tile_size
            if side == "right":
                self.x = block.x + tile_size
            if side == "top":
                self.y = block.y - tile_size * 2
                self.vel_y = 0
                self.inair = False
            if side == "bottom":
                self.y = block.y + tile_size
                self.vel_y = 0
            if side == "bottom":
                self.y = block.y + tile_size
                self.vel_y = 0


class Fist:
    def __init__(self, player):
        self.player = player
        self.dir = 1
        self.width = tile_size
        self.height = tile_size // 2
        self.attacking = False
        self.attack_timer = 0
        self.attack_duration = 15
        self.update_position()
        self.damage = damage

    def update_position(self):
        # only snap to player if not currently attacking
        if not self.attacking:
            if self.dir == 1:  # facing right
                self.x = self.player.x + 2 * tile_size
            else:
                self.x = self.player.x - self.width - tile_size
            self.y = self.player.y + tile_size // 2
            self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

    def attack(self):
        if not self.attacking:
            self.attacking = True
            self.attack_timer = self.attack_duration
            if self.dir == 1:
                self.x = self.player.x + 4 * tile_size
            else:
                self.x = self.player.x - self.width - 3 * tile_size
            self.y = self.player.y + tile_size // 2
            self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

            for zombie in zombie_group:
                if self.rect.colliderect(zombie.rect):
                    zombie.hp -= self.damage
                    if self.dir == 1:
                        zombie.x += 50
                    else:
                        zombie.x -= 50

    def update(self):
        if self.attacking:
            self.attack_timer -= 1
            if self.attack_timer <= 0:
                self.attacking = False  # snap back to following player
        self.update_position()

    def draw(self, surface, offset):
        pygame.draw.rect(surface, RED,
                         (self.x - offset.x, self.y - offset.y, self.width, self.height))

    def flip(self, direction):
        self.dir = direction


class Camera:
    def __init__(self, player):
        self.player = player
        self.offset = vec(0, 0)
        self.offset_float = vec(0, 0)
        self.DISPLAY_W, self.DISPLAY_H = width, height
        self.CONST = vec(-self.DISPLAY_W // 2, -self.DISPLAY_H // 2)

    def setmethod(self, method):
        self.method = method

    def scroll(self):
        self.method.scroll()


class CamScroll(ABC):
    def __init__(self, camera, player):
        self.camera = camera
        self.player = player

    @abstractmethod
    def scroll(self):
        pass


class Follow(CamScroll):
    def __init__(self, camera, player):
        CamScroll.__init__(self, camera, player)

    def scroll(self):
        player_rect = pygame.Rect(self.player.x, self.player.y, tile_size, tile_size * 2)
        self.camera.offset_float.x = player_rect.centerx + self.camera.CONST.x
        self.camera.offset_float.y = player_rect.centery + self.camera.CONST.y
        self.camera.offset.x, self.camera.offset.y = int(self.camera.offset_float.x), int(self.camera.offset_float.y)


def exit():
    global running
    with open("nothing", "w") as f:
        f.write(f"{coins}\n{wins}")
    map_file.close()
    running = False


player = Player(px, py)
fist = Fist(player)
camera = Camera(player)
follow = Follow(camera, player)
camera.setmethod(follow)
start()
running = True
clock = pygame.time.Clock()
quitter = Button(True, exit, 75, 50, 25, 25, (255, 0, 0), (255, 255, 255), "X", 15)
button_list = [quitter]
while running:
    mouse_pos = pygame.mouse.get_pos()
    mouse_buttons = pygame.mouse.get_pressed()
    void.close()
    keys = pygame.key.get_pressed()
    if mouse_buttons[0]:
        fist.attack()
    if keys[pygame.K_w] or keys[pygame.K_UP] or keys[pygame.K_SPACE]:
        if not player.inair:
            player.y -= tile_size * 2

    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        player.x -= player_speed
        fist.flip(-1)
    if keys[pygame.K_y]:
        # for zombie in zombie_group:
        #  zombie.hp = 0
        pass
    elif keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        player.x += player_speed
        fist.flip(1)

    if keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]:
        if not player.inair:
            player.y -= player_speed * 2
            player.inair = True

    # update camera
    camera.scroll()
    # clock.tick(60)
    window.fill((173, 216, 230))

    player.update()
    # draw world with camera offset
    player.draw(window, camera.offset)
    for button in button_list:
        button.draw()
        if mouse_buttons[0]:
            if mouse_pos[0] > button.x and mouse_pos[0] < button.x + button.w and mouse_pos[1] > button.y and \
                    mouse_pos[1] < button.y + button.h:
                button.usage()
    for block in block_group:
        block.draw(window, camera.offset)
    for damage_thing in damage_group:
        damage_thing.draw(window, camera.offset)
    for sike in sike_group:
        sike.draw(window, camera.offset)
    for zombie in zombie_group:
        zombie.update()
        zombie.checkdeath()
        zombie.draw(window, camera.offset)
    fist.update()
    fist.draw(window, camera.offset)

    player.draw_hpbar()
    draw_coins()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            running = False
    pygame.display.update()