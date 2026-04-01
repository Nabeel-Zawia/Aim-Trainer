import math
import random
import time
import pygame

pygame.init()

WIDTH, HEIGHT = 800, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Aim Trainer — Nabeel-Zawia")

TARGET_EVENT   = pygame.USEREVENT
TARGET_PADDING = 30
TOP_BAR_HEIGHT = 50
TITLE_FONT  = pygame.font.SysFont("comicsans", 52)
LABEL_FONT  = pygame.font.SysFont("comicsans", 24)
END_FONT    = pygame.font.SysFont("comicsans", 40)
BUTTON_FONT = pygame.font.SysFont("comicsans", 28)
DESC_FONT   = pygame.font.SysFont("comicsans", 18)
BG_COLOR   = (0, 25, 40)
BAR_COLOR  = (15, 15, 15)
WHITE      = (255, 255, 255)
GREY       = (160, 160, 160)
RED        = (220, 30, 30)
LIGHT_RED  = (255, 80, 80)
BLACK      = (0, 0, 0)

DIFFICULTIES = {
    "Easy": {
        "color":       (60, 200, 100),   
        "spawn_ms":    900,             
        "max_targets": 6,
        "max_size":    35,               
        "growth_rate": 0.10,             
        "lives":       9,
        "desc":        "Big targets · Slow · 7 lives",
    },
    "Medium": {
        "color":       (240, 200, 40),   
        "spawn_ms":    600,
        "max_targets": 8,
        "max_size":    28,
        "growth_rate": 0.15,
        "lives":       7,
        "desc":        "Standard targets · Normal · 5 lives",
    },
    "Hard": {
        "color":       (240, 100, 30),   
        "spawn_ms":    400,              
        "max_targets": 10,
        "max_size":    22,               
        "growth_rate": 0.22,
        "lives":       5,
        "desc":        "Small targets · Fast · 3 lives",
    },
    "Insane": {
        "color":       (220, 30, 30),    
        "spawn_ms":    230,              
        "max_targets": 14,
        "max_size":    16,              
        "growth_rate": 0.30,
        "lives":       3,             
        "desc":        "Tiny targets · Extreme · 1 life",
    },
}

DIFFICULTY_ORDER = ["Easy", "Medium", "Hard", "Insane"]


class Target:
    RED_DARK  = (180, 20, 20)
    RED_LIGHT = (220, 30, 30)

    def __init__(self, x, y, max_size, growth_rate):
        self.x           = x
        self.y           = y
        self.size        = 0.0
        self.grow        = True
        self.max_size    = max_size
        self.growth_rate = growth_rate

    def update(self):
        if self.grow:
            self.size += self.growth_rate
            if self.size >= self.max_size:
                self.grow = False
        else:
            self.size -= self.growth_rate

    def draw(self, win):
        s = int(self.size)
        if s < 1:
            return
        pygame.draw.circle(win, self.RED_LIGHT, (self.x, self.y), s)
        pygame.draw.circle(win, WHITE,          (self.x, self.y), int(s * 0.8))
        pygame.draw.circle(win, self.RED_LIGHT, (self.x, self.y), int(s * 0.6))
        pygame.draw.circle(win, WHITE,          (self.x, self.y), int(s * 0.4))
        pygame.draw.circle(win, self.RED_DARK,  (self.x, self.y), max(int(s * 0.2), 1))

    def collide(self, x, y):
        return math.hypot(self.x - x, self.y - y) <= self.size

def draw_menu(win, hovered):
    win.fill(BG_COLOR)

    title = TITLE_FONT.render("AIM TRAINER", 1, WHITE)
    sub   = LABEL_FONT.render("by Nabeel-Zawia  —  choose your difficulty", 1, GREY)
    win.blit(title, (WIDTH // 2 - title.get_width() // 2, 60))
    win.blit(sub,   (WIDTH // 2 - sub.get_width()   // 2, 125))

    btn_w, btn_h = 380, 72
    start_y      = 185
    button_rects = {}

    for i, name in enumerate(DIFFICULTY_ORDER):
        cfg  = DIFFICULTIES[name]
        rect = pygame.Rect(WIDTH // 2 - btn_w // 2, start_y + i * (btn_h + 14), btn_w, btn_h)
        button_rects[name] = rect
        base  = cfg["color"]
        fill  = tuple(min(c + 45, 255) for c in base) if hovered == name else base
        border = WHITE if hovered == name else GREY

        pygame.draw.rect(win, fill,   rect, border_radius=12)
        pygame.draw.rect(win, border, rect, 2, border_radius=12)

        name_surf = BUTTON_FONT.render(name, 1, BLACK)
        desc_surf = DESC_FONT.render(cfg["desc"], 1, BLACK)
        win.blit(name_surf, (rect.x + 18,rect.y + btn_h // 2 - name_surf.get_height() // 2))
        win.blit(desc_surf, (rect.right - desc_surf.get_width() - 14,rect.y + btn_h // 2 - desc_surf.get_height() // 2))

    pygame.display.update()
    return button_rects


def menu_loop():
    hovered = None
    clock   = pygame.time.Clock()

    while True:
        mouse_pos = pygame.mouse.get_pos()
        btn_rects = draw_menu(WIN, hovered)

        hovered = None
        for name, rect in btn_rects.items():
            if rect.collidepoint(mouse_pos):
                hovered = name
                break

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                for name, rect in btn_rects.items():
                    if rect.collidepoint(mouse_pos):
                        return name  

        clock.tick(60)



def format_time(secs):
    tenths  = math.floor(int(secs * 1000 % 1000) / 100)
    seconds = int(secs % 60)
    minutes = int(secs // 60)
    return f"{minutes:02d}:{seconds:02d}.{tenths}"


def draw_top_bar(win, elapsed_time, hits, misses, clicks, lives, diff_color, diff_name):
    pygame.draw.rect(win, BAR_COLOR, (0, 0, WIDTH, TOP_BAR_HEIGHT))

    accuracy   = round(hits / clicks * 100, 1) if clicks > 0 else 100.0
    lives_left = lives - misses

    labels = [
        (f"Time: {format_time(elapsed_time)}",WHITE),
        (f"Hits: {hits}",WHITE),
        (f"Lives: {lives_left}",WHITE),
        (f"Acc: {accuracy}%",WHITE),
        (diff_name.upper(),diff_color)
    ]

    spacing = WIDTH // len(labels)
    for i, (text, color) in enumerate(labels):
        surf = LABEL_FONT.render(text, 1, color)
        x    = spacing * i + spacing // 2 - surf.get_width() // 2
        win.blit(surf, (x, TOP_BAR_HEIGHT // 2 - surf.get_height() // 2))


def draw_end_screen(win, elapsed_time, hits, clicks, misses, diff_name, diff_color):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 190))
    win.blit(overlay, (0, 0))

    accuracy = round(hits / clicks * 100, 1) if clicks > 0 else 0.0
    speed    = round(hits / elapsed_time, 1)  if elapsed_time > 0 else 0

    cx = WIDTH // 2
    rows = [
        (END_FONT,    "GAME OVER",                              RED,        140),
        (LABEL_FONT,  f"Difficulty: {diff_name}",              diff_color, 205),
        (LABEL_FONT,  f"Time:       {format_time(elapsed_time)}", WHITE,   255),
        (LABEL_FONT,  f"Speed:      {speed} tgt/s",            WHITE,      295),
        (LABEL_FONT,  f"Hits:       {hits}",                   WHITE,      335),
        (LABEL_FONT,  f"Accuracy:   {accuracy}%",              WHITE,      375),
        (BUTTON_FONT, "[ R ] Replay   [ M ] Menu   [ Q ] Quit", LIGHT_RED, 450),
    ]

    for font, text, color, y in rows:
        surf = font.render(text, 1, color)
        win.blit(surf, (cx - surf.get_width() // 2, y))

    pygame.display.update()

def game_loop(difficulty_name):
    cfg = DIFFICULTIES[difficulty_name]

    spawn_ms    = cfg["spawn_ms"]
    max_targets = cfg["max_targets"]
    max_size    = cfg["max_size"]
    growth_rate = cfg["growth_rate"]
    lives       = cfg["lives"]
    diff_color  = cfg["color"]

    targets      = []
    clock        = pygame.time.Clock()
    hits         = 0
    clicks       = 0
    misses       = 0
    game_over    = False
    elapsed_time = 0
    start_time   = time.time()

    pygame.time.set_timer(TARGET_EVENT, spawn_ms)

    while True:
        clock.tick(165)
        click     = False
        mouse_pos = pygame.mouse.get_pos()

        if not game_over:
            elapsed_time = time.time() - start_time

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == TARGET_EVENT and not game_over:
                if len(targets) < max_targets:
                    x = random.randint(TARGET_PADDING, WIDTH  - TARGET_PADDING)
                    y = random.randint(TARGET_PADDING + TOP_BAR_HEIGHT, HEIGHT - TARGET_PADDING)
                    targets.append(Target(x, y, max_size, growth_rate))

            if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                click   = True
                clicks += 1

            if game_over and event.type == pygame.KEYDOWN:
                pygame.time.set_timer(TARGET_EVENT, 0)
                if event.key == pygame.K_q:
                    pygame.quit()
                    exit()
                if event.key == pygame.K_r:
                    game_loop(difficulty_name)  
                    return
                if event.key == pygame.K_m:
                    chosen = menu_loop()          
                    game_loop(chosen)
                    return

        if not game_over:
            for target in targets[:]:
                target.update()

                if target.size <= 0:
                    targets.remove(target)
                    misses += 1
                elif click and target.collide(*mouse_pos):
                    targets.remove(target)
                    hits  += 1
                    click  = False   

            if misses >= lives:
                game_over = True
                pygame.time.set_timer(TARGET_EVENT, 0)

        WIN.fill(BG_COLOR)
        for target in targets:
            target.draw(WIN)

        if game_over:
            draw_end_screen(WIN, elapsed_time, hits, clicks, misses, difficulty_name, diff_color)
        else:
            draw_top_bar(WIN, elapsed_time, hits, misses, clicks, lives, diff_color, difficulty_name)
            pygame.display.update()

if __name__ == "__main__":
    chosen = menu_loop()
    game_loop(chosen)