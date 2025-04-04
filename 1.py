import pygame
import sqlite3
import time

pygame.init()
pygame.mixer.music.load("Future-Technology(chosic.com).mp3")  # музыка
pygame.mixer.music.play(1)

flag_time = True # данные игрока
flag_time_window = True # вход и регистрация
pygame.init()
window = pygame.display.set_mode((1300, 650))
window_design = pygame.image.load('вход.png') # вход и регистрация
window_design_2 = pygame.image.load('вход2.png')
window_design_3 = pygame.image.load('вход3.png')
window_design2 = pygame.image.load('основное.png') # данные игрока
window_design3 = pygame.image.load('основное2.png')

error = pygame.image.load('ошибка.png') # ошибка ввода
text = "" # текст для ввода данных
text_heart = ""
text_boost = ""
text_heart2 = ""
text_boost2 = ""
text_up = ""
text_up2 = ""
text_money = ""
clock = pygame.time.Clock()
font = pygame.font.Font(None, 50)
input_active = False # вход
input_active2 = False # регитрация
fl_error = False # ошибка ввода

flag = True
flag_start = True # вход и регистрация
flag_finish = False # данные игрока
flag_play = False # кнопка играть
flag_levels = False # карта

swip_1 = pygame.image.load('переход/1.png') # переход на карту
swip_2 = pygame.image.load('переход/2.png')
swip_3 = pygame.image.load('переход/3.png')
swip_4 = pygame.image.load('переход/4.png')
swip_5 = pygame.image.load('переход/5.png')
swip_6 = pygame.image.load('переход/6.png')
swip_7 = pygame.image.load('переход/7.png')
swip_8 = pygame.image.load('переход/8.png')
swip_9 = pygame.image.load('переход/9.png')
SWIP = [swip_1, swip_2, swip_3, swip_4, swip_5, swip_6, swip_7, swip_8, swip_9]

levels = pygame.image.load('уровни.png') # карта

blink_1 = pygame.image.load('моргание/1.png') # моргание
blink_2 = pygame.image.load('моргание/2.png')
blink_3 = pygame.image.load('моргание/3.png')
blink_4 = pygame.image.load('моргание/4.png')
blink_5 = pygame.image.load('моргание/5.png')
blink_6 = pygame.image.load('моргание/6.png')
blink_7 = pygame.image.load('моргание/7.png')
blink_8 = pygame.image.load('моргание/8.png')
BLINK = [blink_1, blink_2, blink_3, blink_4, blink_5, blink_6, blink_7, blink_8]

blink_12 = pygame.image.load('моргание2/1.png') # моргание 2
blink_22 = pygame.image.load('моргание2/2.png')
blink_32 = pygame.image.load('моргание2/3.png')
blink_42 = pygame.image.load('моргание2/4.png')
blink_52 = pygame.image.load('моргание2/5.png')
blink_62 = pygame.image.load('моргание2/6.png')
blink_72 = pygame.image.load('моргание2/7.png')
blink_82 = pygame.image.load('моргание2/8.png')
BLINK2 = [blink_12, blink_22, blink_32, blink_42, blink_52, blink_62, blink_72, blink_82]

player1 = True
player2 = False

block = pygame.image.load('блок.png')
block2 = pygame.image.load('блок2.png')
mainblock = pygame.image.load('оснблок.png')
mainblock_1 = pygame.image.load('оснблок_1.png')
mainblock2 = pygame.image.load('оснблок2.png')
mainblock3 = pygame.image.load('оснблок3.png')
level_0 = False
level_1 = False
level_2 = False
level_3 = False
level_4 = False
level_5 = False
level_6 = False
level_7 = False
level_8 = False
level_9 = False

right_1 = pygame.image.load('вправо1/1.png')
right_2 = pygame.image.load('вправо1/2.png')
right_3 = pygame.image.load('вправо1/3.png')
right_4 = pygame.image.load('вправо1/4.png')
right_5 = pygame.image.load('вправо1/5.png')
right_6 = pygame.image.load('вправо1/6.png')
right_7 = pygame.image.load('вправо1/7.png')
right_8 = pygame.image.load('вправо1/8.png')
right_9 = pygame.image.load('вправо1/9.png')
right_10 = pygame.image.load('вправо1/10.png')
right_11 = pygame.image.load('вправо1/11.png')
right_12 = pygame.image.load('вправо1/12.png')
right_13 = pygame.image.load('вправо1/13.png')
right_14 = pygame.image.load('вправо1/14.png')
right_15 = pygame.image.load('вправо1/15.png')
RIGHT = [right_1, right_2, right_3, right_4, right_5, right_6, right_7, right_8, right_9,
         right_10, right_11, right_12, right_13, right_14, right_15]

left_1 = pygame.image.load('влево1/1.png')
left_2 = pygame.image.load('влево1/2.png')
left_3 = pygame.image.load('влево1/3.png')
left_4 = pygame.image.load('влево1/4.png')
left_5 = pygame.image.load('влево1/5.png')
left_6 = pygame.image.load('влево1/6.png')
left_7 = pygame.image.load('влево1/7.png')
left_8 = pygame.image.load('влево1/8.png')
left_9 = pygame.image.load('влево1/9.png')
left_10 = pygame.image.load('влево1/10.png')
left_11 = pygame.image.load('влево1/11.png')
left_12 = pygame.image.load('влево1/12.png')
left_13 = pygame.image.load('влево1/13.png')
left_14 = pygame.image.load('влево1/14.png')
left_15 = pygame.image.load('влево1/15.png')
LEFT = [left_1, left_2, left_3, left_4, left_5, left_6, left_7, left_8, left_9,
         left_10, left_11, left_12, left_13, left_14, left_15]

right2_1 = pygame.image.load('вправо2/1.png')
right2_2 = pygame.image.load('вправо2/2.png')
right2_3 = pygame.image.load('вправо2/3.png')
right2_4 = pygame.image.load('вправо2/4.png')
right2_5 = pygame.image.load('вправо2/5.png')
right2_6 = pygame.image.load('вправо2/6.png')
right2_7 = pygame.image.load('вправо2/7.png')
right2_8 = pygame.image.load('вправо2/8.png')
right2_9 = pygame.image.load('вправо2/9.png')
right2_10 = pygame.image.load('вправо2/10.png')
right2_11 = pygame.image.load('вправо2/11.png')
right2_12 = pygame.image.load('вправо2/12.png')
right2_13 = pygame.image.load('вправо2/13.png')
right2_14 = pygame.image.load('вправо2/14.png')
right2_15 = pygame.image.load('вправо2/15.png')
RIGHT2 = [right2_1, right2_2, right2_3, right2_4, right2_5, right2_6, right2_7, right2_8, right2_9,
         right2_10, right2_11, right2_12, right2_13, right2_14, right2_15]

left2_1 = pygame.image.load('влево2/1.png')
left2_2 = pygame.image.load('влево2/2.png')
left2_3 = pygame.image.load('влево2/3.png')
left2_4 = pygame.image.load('влево2/4.png')
left2_5 = pygame.image.load('влево2/5.png')
left2_6 = pygame.image.load('влево2/6.png')
left2_7 = pygame.image.load('влево2/7.png')
left2_8 = pygame.image.load('влево2/8.png')
left2_9 = pygame.image.load('влево2/9.png')
left2_10 = pygame.image.load('влево2/10.png')
left2_11 = pygame.image.load('влево2/11.png')
left2_12 = pygame.image.load('влево2/12.png')
left2_13 = pygame.image.load('влево2/13.png')
left2_14 = pygame.image.load('влево2/14.png')
left2_15 = pygame.image.load('влево2/15.png')
LEFT2 = [left2_1, left2_2, left2_3, left2_4, left2_5, left2_6, left2_7, left2_8, left2_9,
         left2_10, left2_11, left2_12, left2_13, left2_14, left2_15]

app_board1 = pygame.image.load('появление доски/1.png')
app_board2 = pygame.image.load('появление доски/2.png')
app_board3 = pygame.image.load('появление доски/3.png')
app_board4 = pygame.image.load('появление доски/4.png')
app_board5 = pygame.image.load('появление доски/5.png')
app_board6 = pygame.image.load('появление доски/6.png')
app_board7 = pygame.image.load('появление доски/7.png')
app_board8 = pygame.image.load('появление доски/8.png')
app_board9 = pygame.image.load('появление доски/9.png')
app_board10 = pygame.image.load('появление доски/10.png')
app_board11 = pygame.image.load('появление доски/11.png')
APP_BOARD = [app_board1, app_board2, app_board3, app_board4, app_board5, app_board6, app_board7,
             app_board8, app_board9, app_board10, app_board11]

app_sword1 = pygame.image.load('появление меча/1.png')
app_sword2 = pygame.image.load('появление меча/2.png')
app_sword3 = pygame.image.load('появление меча/3.png')
APP_SWORD = [app_sword1, app_sword2, app_sword3]

app_fight1 = pygame.image.load('атака/1.png')
app_fight2 = pygame.image.load('атака/2.png')
app_fight3 = pygame.image.load('атака/3.png')
APP_FIGHT = [app_fight1, app_fight2, app_fight3]

board_right1 = pygame.image.load('доска вправо/1.png')
board_right2 = pygame.image.load('доска вправо/2.png')
board_right3 = pygame.image.load('доска вправо/3.png')
BOARD_RIGHT = [board_right1, board_right2, board_right3]

board_left1 = pygame.image.load('доска влево/1.png')
board_left2 = pygame.image.load('доска влево/2.png')
board_left3 = pygame.image.load('доска влево/3.png')
BOARD_LEFT = [board_left1, board_left2, board_left3]

hide_board1 = pygame.image.load('доска вверх/1.png')
hide_board2 = pygame.image.load('доска вверх/2.png')
hide_board3 = pygame.image.load('доска вверх/3.png')
BOARD_HIDE = [hide_board1, hide_board2, hide_board3]

enemy1 = pygame.image.load('враги/враг1.png')
enemy2 = pygame.image.load('враги/враг2.png')
enemy3 = pygame.image.load('враги/враг3.png')

anim_enemy1_1 = pygame.image.load('враги/враг1/1.png')
anim_enemy1_2 = pygame.image.load('враги/враг1/2.png')
ANIM_ENEMY1 = [enemy1, anim_enemy1_1, anim_enemy1_2]

anim_enemy2_1 = pygame.image.load('враги/враг2/1.png')
anim_enemy2_2 = pygame.image.load('враги/враг2/2.png')
ANIM_ENEMY2 = [enemy2, anim_enemy2_1, anim_enemy2_2]

anim_enemy3_1 = pygame.image.load('враги/враг3/1.png')
anim_enemy3_2 = pygame.image.load('враги/враг3/2.png')
ANIM_ENEMY3 = [enemy3, anim_enemy3_1, anim_enemy3_2]

minus_life1 = pygame.image.load('-жизнь/игрок.png')
minus_life2 = pygame.image.load('-жизнь/враг1.png')
minus_life3 = pygame.image.load('-жизнь/игрок2.png')
minus_life4 = pygame.image.load('-жизнь/враг2.png')
minus_life5 = pygame.image.load('-жизнь/враг3.png')

game_over = pygame.image.load('game over.png')
win = pygame.image.load('win.png')

X = 0
Xsp = 0
Q1 = False
Q2 = False
right = False
left = False
PLAYER1 = True
PLAYER2 = False
WIN = False
OVER = False
FIGHT = False
hide = False
stop = False
stop_enemy = False
flag_time_enemy = True
ENEMY1 = False
ENEMY2 = False
ENEMY3 = False
TIME = True

map_three0 = ['x0xxxxxxxxxxxxxxxxxxxxxxxx',
             '12121212121212121212121212',
             'xxxxxxxxxxxxxx3xxxxxxxxxxx']
map_bust0 = 'rxxx1xxx2xxxxxxxxx3xxxxxxx'
ln=6
l1 = 0
l2 = 0
l3 = 0
x, y = 0, 0

L0 = False
L1 = False
L2 = False
L3 = False
L4 = False
L5 = False
L6 = False
L7 = False
L8 = False
L9 = False

def block_check(m_t, m_b, ln):
    if PLAYER1:
        window.blit(block, (0, 0))
        window.blit(text_surf2, (65, 25))
        window.blit(text_surf3, (65, 75))
    if PLAYER2:
        window.blit(block2, (0, 0))
        window.blit(text_surf4, (65, 25))
        window.blit(text_surf5, (65, 75))
    k = 0
    for i in m_t:
        r = 0
        for j in range(ln-6, ln):
            if i[j]=='0':
                window.blit(mainblock2, (r, k+2))
            if i[j]=='1':
                window.blit(mainblock, (r, k))
            if i[j]=='2':
                window.blit(mainblock_1, (r, k))
            if i[j]=='3':
                window.blit(mainblock3, (r, k))
            r += 217.5
        k += 202
    t = 0
    for i in range(ln-6, ln):
        if m_b[i]=='1':
            window.blit(enemy1, (t, 202))
        if m_b[i]=='2':
            window.blit(enemy2, (t, 202))
        if m_b[i]=='3':
            window.blit(enemy3, (t, 202))
        if m_b[i]=='m' and PLAYER1:
            window.blit(minus_life1, (t, 202))
        elif m_b[i]=='m' and PLAYER2:
            window.blit(minus_life3, (t, 202))

        if Q1 and m_b[i]=='r':
            window.blit(board_right1, (t, 202))
        elif Q2 and m_b[i]=='r':
            window.blit(app_sword3, (t, 202))
        elif m_b[i]=='r' and PLAYER1:
            window.blit(right_1, (t, 202))
        elif m_b[i]=='r' and PLAYER2:
            window.blit(right2_1, (t, 202))

        if Q1 and m_b[i]=='l':
            window.blit(board_left1, (t-217.5, 202))
        elif m_b[i]=='l' and PLAYER1:
            window.blit(left_1, (t-217.5, 202))
        elif m_b[i]=='l' and PLAYER2:
            window.blit(left2_1, (t-217.5, 202))
        t+=217.5
    return 0



def right_move(m_t, Xsp, ln, X, m_b):
    w = Xsp*217.5
    for i in range(0, 15):
        if PLAYER1:
            window.blit(RIGHT[i], (w, 202))
        elif PLAYER2:
            window.blit(RIGHT2[i], (w, 202))
        pygame.display.flip()
        if 'r' in m_b:
            m_b = m_b.replace('r', 'x')
        else:
            m_b = m_b.replace('l', 'x')
        block_check(m_t, m_b, ln)
        clock.tick(17)

def left_move(m_t, Xsp, ln, X, m_b):
    w = (Xsp-1) * 217.5
    for i in range(0, 15):
        if PLAYER1:
            window.blit(LEFT[i], (w, 202))
        if PLAYER2:
            window.blit(LEFT2[i], (w, 202))
        pygame.display.flip()
        if 'r' in m_b:
            m_b = m_b.replace('r', 'x')
        else:
            m_b = m_b.replace('l', 'x')
        block_check(m_t, m_b, ln)
        clock.tick(17)

def app_board(m_t, Xsp, ln, X, m_b):
    w = Xsp * 217.5
    for i in range(0, 11):
        window.blit(APP_BOARD[i], (w, 202))
        pygame.display.flip()
        m_b = m_b[:X]+'x'+m_b[X+1:]
        block_check(m_t, m_b, ln)
        clock.tick(14)

def app_sword(m_t, Xsp, ln, X, m_b):
    w = Xsp * 217.5
    for i in range(0, 3):
        window.blit(APP_SWORD[i], (w, 202))
        pygame.display.flip()
        m_b = m_b[:X]+'x'+m_b[X+1:]
        block_check(m_t, m_b, ln)
        clock.tick(14)

def app_fight(m_t, Xsp, ln, X, m_b):
    w = Xsp * 217.5
    for i in range(0, 3):
        window.blit(APP_FIGHT[i], (w, 202))
        pygame.display.flip()
        m_b = m_b[:X]+'x'+m_b[X+1:]
        block_check(m_t, m_b, ln)
        clock.tick(14)
    window.blit(APP_FIGHT[2], (w, 202))
    if m_b[X+1]=='1':
        window.blit(minus_life2, (((Xsp+1) * 217.5), 202))
    elif m_b[X+1]=='2':
        window.blit(minus_life4, (((Xsp+1) * 217.5), 202))
    elif m_b[X+1]=='3':
        window.blit(minus_life5, (((Xsp+1) * 217.5), 202))
    pygame.display.flip()
    block_check(m_t, m_b, ln)
    clock.tick(3)

def board_right(m_t, Xsp, ln, X, m_b):
    w = Xsp * 217.5
    for i in range(0, 3):
        window.blit(BOARD_RIGHT[i], (w, 202))
        pygame.display.flip()
        m_b = m_b[:X]+'x'+m_b[X+1:]
        block_check(m_t, m_b, ln)
        clock.tick(10)

def board_left(m_t, Xsp, ln, X, m_b):
    w = (Xsp - 1) * 217.5
    for i in range(0, 3):
        window.blit(BOARD_LEFT[i], (w, 202))
        pygame.display.flip()
        m_b = m_b[:X]+'x'+m_b[X+1:]
        block_check(m_t, m_b, ln)
        clock.tick(10)

def board_high(m_t, Xsp, ln, X, m_b):
    w = Xsp * 217.5
    for i in range(0, 3):
        window.blit(BOARD_HIDE[i], (w, 0))
        pygame.display.flip()
        m_b = m_b[:X]+'x'+m_b[X+1:]
        block_check(m_t, m_b, ln)
        clock.tick(5)
    for i in range(2, 0, -1):
        window.blit(BOARD_HIDE[i], (w, 0))
        pygame.display.flip()
        m_b = m_b[:X]+'x'+m_b[X+1:]
        block_check(m_t, m_b, ln)
        clock.tick(5)

def board_down(m_t, Xsp, ln, X, m_b):
    print(Xsp, 'HI')
    w = Xsp * 217.5
    for i in range(2, 0, -1):
        window.blit(BOARD_HIDE[i], (w, 202))
        pygame.display.flip()
        m_b = m_b[:X]+'x'+m_b[X+1:]
        block_check(m_t, m_b, ln)
        clock.tick(5)
    for i in range(0, 3):
        window.blit(BOARD_HIDE[i], (w, 202))
        pygame.display.flip()
        m_b = m_b[:X]+'x'+m_b[X+1:]
        block_check(m_t, m_b, ln)
        clock.tick(5)

def anim_enemy(m_t, m_b, ln, Xsp, X, ):
    global FIGHT
    if 'r' in m_b:
        ind = m_b.index('r')
        w = (Xsp+1) * 217.5
        if m_b[ind+1]=='1' and not hide:
            FIGHT = True
            for i in range(3):
                window.blit(ANIM_ENEMY1[i], (w, 202))
                pygame.display.flip()
                m_b = m_b[:X]+'rx'+m_b[X+2:]
                block_check(m_t, m_b, ln)
                clock.tick(5)
            m_b = m_b[:X] + 'm1' + m_b[X + 2:]
            block_check(m_t, m_b, ln)
            pygame.display.flip()
            clock.tick(5)
        elif m_b[ind+1]=='2' and not hide:
            FIGHT = True
            for i in range(3):
                window.blit(ANIM_ENEMY2[i], (w, 202))
                pygame.display.flip()
                m_b = m_b[:X]+'rx'+m_b[X+2:]
                block_check(m_t, m_b, ln)
                clock.tick(5)
            m_b = m_b[:X] + 'm2' + m_b[X + 2:]
            block_check(m_t, m_b, ln)
            pygame.display.flip()
            clock.tick(5)
        elif m_b[ind+1]=='3' and not hide:
            FIGHT = True
            for i in range(3):
                window.blit(ANIM_ENEMY3[i], (w, 202))
                pygame.display.flip()
                m_b = m_b[:X]+'rx'+m_b[X+2:]
                block_check(m_t, m_b, ln)
                clock.tick(5)
            m_b = m_b[:X] + 'm3' + m_b[X + 2:]
            block_check(m_t, m_b, ln)
            pygame.display.flip()
            clock.tick(5)

def move_enemy(m_b, m_t, ln, r):
    m_b = map_bust0[:X + 1] + 'xxx' + map_bust0[X + 4:]

    if ENEMY1:
        block_check(m_t, m_b, ln)
        window.blit(enemy1, ((Xsp + r) * 217.5 - 72.5, 202))
        pygame.display.flip()
        clock.tick(3)
        block_check(m_t, m_b, ln)
        window.blit(enemy1, ((Xsp + r) * 217.5 - 108.75, 202))
        pygame.display.flip()
        clock.tick(3)
        block_check(m_t, m_b, ln)
        window.blit(enemy1, ((Xsp + r) * 217.5 -181.25, 202))
        pygame.display.flip()
        clock.tick(3)
    elif ENEMY2:
        block_check(m_t, m_b, ln)
        window.blit(enemy2, ((Xsp + r) * 217.5 - 72.5, 202))
        pygame.display.flip()
        clock.tick(3)
        block_check(m_t, m_b, ln)
        window.blit(enemy2, ((Xsp + r) * 217.5 - 108.75, 202))
        pygame.display.flip()
        clock.tick(3)
        block_check(m_t, m_b, ln)
        window.blit(enemy2, ((Xsp + r) * 217.5 -181.25, 202))
        pygame.display.flip()
        clock.tick(3)

    elif ENEMY3:
        block_check(m_t, m_b, ln)
        window.blit(enemy3, ((Xsp + r) * 217.5 - 72.5, 202))
        pygame.display.flip()
        clock.tick(3)
        block_check(m_t, m_b, ln)
        window.blit(enemy3, ((Xsp + r) * 217.5 - 108.75, 202))
        pygame.display.flip()
        clock.tick(3)
        block_check(m_t, m_b, ln)
        window.blit(enemy3, ((Xsp + r) * 217.5 -181.25, 202))
        pygame.display.flip()
        clock.tick(3)

def finish_game():
    if OVER:
        window.blit(game_over, (300, 120))
    elif WIN:
        window.blit(win, (300, 120))
        window.blit(text_surf8, (860, 253))
        window.blit(text_surf9, (820, 353))

while flag:
    if flag_start: # вход и регистрация
        window.blit(window_design, (0, 0))
        if flag_time_window: # промежуток времени для моргания
            start = time.time()
            flag_time_window = False
        elapsed = time.time()
        if elapsed - start > 3:
            window.blit(window_design_3, (0, 0))
            pygame.display.flip()
            window.blit(window_design_2, (0, 0))
            pygame.display.flip()
            window.blit(window_design_3, (0, 0))
            clock.tick(0.3)
            flag_time_window = True

    if flag_finish: # данные игрока
        pygame.mixer.music.pause()
        flag_start = False
        flag_play = False
        flag_levels = False
        if flag_time: # промежуток времени для моргания
            start = time.time()
            flag_time = False
        if player1:
            window.blit(window_design2, (0, 0))
        elif player2:
            window.blit(window_design3, (0, 0))
        text_surf = font.render(text, True, (0, 0, 0)) # имя игрока
        window.blit(text_surf, (60, 65))
        text_surf2 = font.render(text_heart, True, (0, 0, 0))  # жизнь 1
        text_surf3 = font.render(text_boost, True, (0, 0, 0))  # буст 1
        text_surf4 = font.render(text_heart2, True, (0, 0, 0))  # жизнь 2
        text_surf5 = font.render(text_boost2, True, (0, 0, 0))  # буст 2
        text_surf6 = font.render(text_up, True, (0, 0, 0))  # улучшить 1
        text_surf7 = font.render(text_up2, True, (0, 0, 0))  # улучшить 2
        text_surf8 = font.render(text_money, True, (0, 0, 0))  # деньги
        window.blit(text_surf8, (132, 155))
        elapsed = time.time()
        if player1:
            window.blit(text_surf2, (1155, 60))
            window.blit(text_surf3, (1155, 149))
            window.blit(text_surf6, (159, 562))
        if player2:
            window.blit(text_surf4, (1155, 60))
            window.blit(text_surf5, (1155, 149))
            window.blit(text_surf7, (159, 562))

        if elapsed-start>3 and player1:
            for i in range(0, 8):
                window.blit(BLINK[i], (0, 0))
                window.blit(text_surf, (60, 65))
                window.blit(text_surf8, (132, 155))
                window.blit(text_surf2, (1155, 60))
                window.blit(text_surf3, (1155, 149))
                window.blit(text_surf6, (159, 562))
                pygame.display.flip()
                clock.tick(17)
            flag_time=True
        elif elapsed-start>3 and player2:
            for i in range(0, 8):
                window.blit(BLINK2[i], (0, 0))
                window.blit(text_surf, (60, 65))
                window.blit(text_surf8, (132, 155))
                window.blit(text_surf4, (1155, 60))
                window.blit(text_surf5, (1155, 149))
                window.blit(text_surf7, (159, 562))
                pygame.display.flip()
                clock.tick(17)
            flag_time=True

    if flag_play: # переход на карту
        for i in range(0, 9):
            window.blit(SWIP[i], (0, 0))
            pygame.display.flip()
            clock.tick(15)
        clock.tick(5)
        flag_play = False
        flag_levels = True

    if level_0:
        L0 = True
        if TIME:
            START = time.time()
            TIME = False
        if flag_time_enemy:
            start = time.time()
            flag_time_enemy = False
        finish = time.time()
        if X < 22 and (map_bust0[X + 3] == '1' or map_bust0[X + 3] == '2'
        or map_bust0[X + 3] == '3') and finish-start > 3:
            if map_bust0[X + 3] == '1':
                ENEMY1 = True
            elif map_bust0[X + 3] == '2':
                ENEMY2 = True
            elif map_bust0[X + 3] == '3':
                ENEMY3 = True
            stop = True
            flag_time_enemy = True
            r = 3
            move_enemy(map_bust0, map_three0, ln, r)
            if map_bust0[X + 3] == '1':
                map_bust0 = map_bust0[:X+2]+'1x'+map_bust0[X+4:]
                ENEMY1 = False
            elif map_bust0[X + 3] == '2':
                map_bust0 = map_bust0[:X+2]+'2x'+map_bust0[X+4:]
                ENEMY2 = False
            elif map_bust0[X + 3] == '3':
                map_bust0 = map_bust0[:X+2]+'3x'+map_bust0[X+4:]
                ENEMY3 = False
            stop = False

        elif X < 22 and (map_bust0[X + 2] == '1' or map_bust0[X + 2] == '2'
        or map_bust0[X + 2] == '3') and finish-start > 3:
            if map_bust0[X + 2] == '1':
                ENEMY1 = True
            elif map_bust0[X + 2] == '2':
                ENEMY2 = True
            elif map_bust0[X + 2] == '3':
                ENEMY3 = True
            stop = True
            flag_time_enemy = True
            r = 2
            move_enemy(map_bust0, map_three0, ln, r)
            if map_bust0[X + 2] == '1':
                map_bust0 = map_bust0[:X + 1] + '1x' + map_bust0[X + 3:]
                ENEMY1 = False
            elif map_bust0[X + 2] == '2':
                map_bust0 = map_bust0[:X + 1] + '2x' + map_bust0[X + 3:]
                ENEMY2 = False
            elif map_bust0[X + 2] == '3':
                map_bust0 = map_bust0[:X + 1] + '3x' + map_bust0[X + 3:]
                ENEMY3 = False
            stop = False

        elif X < 22 and (map_bust0[X + 1] == '1' or map_bust0[X + 1] == '2'
        or map_bust0[X + 1] == '3') and hide:
            if map_bust0[X + 1] == '1':
                ENEMY1 = True
            elif map_bust0[X + 1] == '2':
                ENEMY2 = True
            elif map_bust0[X + 1] == '3':
                ENEMY3 = True
            stop = True
            flag_time_enemy = True
            r = 1
            move_enemy(map_bust0, map_three0, ln, r)
            if map_bust0[X + 1] == '1':
                map_bust0 = map_bust0 = map_bust0[:X - 1] + '1rx' + map_bust0[X+2:]
                ENEMY1 = False
            if map_bust0[X + 1] == '2':
                map_bust0 = map_bust0 = map_bust0[:X - 1] + '2rx' + map_bust0[X+2:]
                ENEMY2 = False
            if map_bust0[X + 1] == '3':
                map_bust0 = map_bust0 = map_bust0[:X - 1] + '3rx' + map_bust0[X+2:]
                ENEMY3 = False
            stop = False
            hide = False

        if not stop_enemy:
            anim_enemy(map_three0, map_bust0, ln, Xsp, X)
        if FIGHT:
            if PLAYER1 and Q1:
                text_boost = str(int(text_boost) - 1)
                text_surf3 = font.render(text_boost, True, (0, 0, 0))
                Q1 = False
            if PLAYER1 and int(text_heart)>0:
                text_heart = str(int(text_heart)-1)
                text_surf2 = font.render(text_heart, True, (0, 0, 0))
                FIGHT = False
            elif PLAYER2 and int(text_heart2) > 0:
                text_heart2 = str(int(text_heart2)-1)
                text_surf4 = font.render(text_heart2, True, (0, 0, 0))
                FIGHT = False
        if text_heart == '0' and text_heart2 != '0':
            PLAYER1 = False
            PLAYER2 = True
        if text_heart != '0' and text_heart2 == '0':
            PLAYER1 = True
            PLAYER2 = False
        if text_heart=='0' and text_heart2=='0':
            block_check(map_three0, map_bust0, ln)
            level_0 = False
            OVER = True
            finish_game()
        flag_levels = False # движение игрока
        if Xsp==3 and right and ln<26:
            right = False
            ln+=1
            Xsp-=1
            block_check(map_three0, map_bust0, ln)
        if Xsp>3 and right and ln<26:
            block_check(map_three0, map_bust0, ln)
        elif Xsp==3 and left and 6<ln:
            left = False
            block_check(map_three0, map_bust0, ln)
        elif Xsp<3 and left and 6<ln:
            left = False
            Xsp+=1
            ln-=1
            block_check(map_three0, map_bust0, ln)
        elif text_heart!='0' and text_heart2!='0':
            block_check(map_three0, map_bust0, ln)

        for event in pygame.event.get():
            pos = pygame.mouse.get_pos()
            if event.type == pygame.QUIT:
                flag = False
                pygame.quit()
                exit()
            pressed = pygame.mouse.get_pressed()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if 1186 <= pos[0] <= 1300 and 0 <= pos[1] <= 27 and level_0:
                    level_0 = False
                    OVER = True
                    finish_game()
            if pressed[0] and Q2 and int(text_boost2)>0:
                stop_enemy = True
                if map_bust0[X + 1] == '1':
                    app_fight(map_three0, Xsp, ln, X, map_bust0)
                    l1 += 1
                    if l1 == 1:
                        map_bust0 = map_bust0[:X+1] + 'x' + map_bust0[X+2:]
                    l1 = 0
                    stop_enemy = False
                elif map_bust0[X + 1] == '2':
                    app_fight(map_three0, Xsp, ln, X, map_bust0)
                    l2 += 1
                    if l2 == 2:
                        map_bust0 = map_bust0[:X+1] + 'x' + map_bust0[X+2:]
                        l2 = 0
                    stop_enemy = False
                elif map_bust0[X + 1] == '3':
                    app_fight(map_three0, Xsp, ln, X, map_bust0)
                    l3 += 1
                    if l3 == 3:
                        map_bust0 = map_bust0[:X+1] + 'x' + map_bust0[X+2:]
                        l3 = 0
                    stop_enemy = False
                else:
                    app_fight(map_three0, Xsp, ln, X, map_bust0)
                text_boost2 = str(int(text_boost2) - 1)
                text_surf5 = font.render(text_boost2, True, (0, 0, 0))

            if event.type == pygame.KEYDOWN and not stop:
                if event.key == pygame.K_1 and text_heart != '0':
                    PLAYER1 = True
                    PLAYER2 = False
                    Q2 = False
                if event.key == pygame.K_2 and text_heart2 != '0':
                    PLAYER1 = False
                    PLAYER2 = True
                    Q1 = False
                if event.key == pygame.K_d:
                    if X==24:
                        FINISH = time.time()
                        tick = str(round(FINISH - START))
                        text_surf9 = font.render(tick+' сек', True, (0, 0, 0))
                        WIN = True
                        text_money = str(int(text_money) + round((int(text_heart)+int(text_heart2))*100/6))
                        text_surf8 = font.render(text_money, True, (0, 0, 0))
                        finish_game()
                        level_0 = False
                    if X<24:
                        right = True
                        if Q1:
                            board_right(map_three0, Xsp, ln, X, map_bust0)
                        else:
                            Q2 = False
                            right_move(map_three0, Xsp, ln, X, map_bust0)
                        if map_bust0[X+1]=='1':
                            l1 = 0
                            l2 = 0
                            l3 = 0
                            X+=1
                            ln += 1
                            if Q1:
                                board_right(map_three0, Xsp, ln, X, map_bust0)
                            else:
                                Q2 = False
                                right_move(map_three0, Xsp, ln, X, map_bust0)
                            map_bust0 = map_bust0[:X - 1] + 'x1r' + map_bust0[X + 2:]
                            Xsp += 1
                            X+=1
                        elif map_bust0[X+1]=='2':
                            l1 = 0
                            l2 = 0
                            l3 = 0
                            X+=1
                            ln += 1
                            if Q1:
                                board_right(map_three0, Xsp, ln, X, map_bust0)
                            else:
                                Q2 = False
                                right_move(map_three0, Xsp, ln, X, map_bust0)
                            map_bust0 = map_bust0[:X - 1] + 'x2r' + map_bust0[X + 2:]
                            Xsp += 1
                            X+=1
                        elif map_bust0[X+1]=='3':
                            l1 = 0
                            l2 = 0
                            l3 = 0
                            X+=1
                            ln += 1
                            if Q1:
                                board_right(map_three0, Xsp, ln, X, map_bust0)
                            else:
                                Q2 = False
                                right_move(map_three0, Xsp, ln, X, map_bust0)
                            map_bust0 = map_bust0[:X - 1] + 'x3r' + map_bust0[X + 2:]
                            Xsp += 1
                            X+=1
                        else:
                            X += 1
                            Xsp += 1
                            map_bust0 = map_bust0[:X - 1] + 'xr' + map_bust0[X + 1:]

                if event.key == pygame.K_a:
                    if X>0:
                        left = True
                        if Q1:
                            board_left(map_three0, Xsp, ln, X, map_bust0)
                        else:
                            Q2 = False
                            left_move(map_three0, Xsp, ln, X, map_bust0)
                        if map_bust0[X-1]=='1':
                            l1 = 0
                            l2 = 0
                            l3 = 0
                            X-=1
                            ln -= 1
                            if Q1:
                                board_left(map_three0, Xsp, ln, X, map_bust0)
                            else:
                                Q2 = False
                                left_move(map_three0, Xsp, ln, X, map_bust0)
                            map_bust0 = map_bust0[:X - 1] + 'l1x' + map_bust0[X + 2:]
                            X -= 1
                            Xsp -= 1
                        elif map_bust0[X-1]=='2':
                            l1 = 0
                            l2 = 0
                            l3 = 0
                            X-=1
                            ln -= 1
                            if Q1:
                                board_left(map_three0, Xsp, ln, X, map_bust0)
                            else:
                                Q2 = False
                                left_move(map_three0, Xsp, ln, X, map_bust0)
                            map_bust0 = map_bust0[:X - 1] + 'l2x' + map_bust0[X + 2:]
                            X -= 1
                            Xsp -= 1
                        elif map_bust0[X-1]=='3':
                            l1 = 0
                            l2 = 0
                            l3 = 0
                            X-=1
                            ln -= 1
                            if Q1:
                                board_left(map_three0, Xsp, ln, X, map_bust0)
                            else:
                                Q2 = False
                                left_move(map_three0, Xsp, ln, X, map_bust0)
                            map_bust0 = map_bust0[:X - 1] + 'l3x' + map_bust0[X + 2:]
                            X -= 1
                            Xsp -= 1
                        else:
                            X -= 1
                            Xsp-=1
                            map_bust0 = map_bust0[:X] + 'lx' + map_bust0[X + 2:]
                    else:
                        left = False

                if event.key == pygame.K_s and Q1 and map_three0[2][X]=='3':
                    hide = True
                    board_down(map_three0, Xsp, ln, X, map_bust0)

                if event.key == pygame.K_w and Q1 and map_three0[0][X]=='0':
                    hide = True
                    board_high(map_three0, Xsp, ln, X, map_bust0)

                if event.key == pygame.K_q:
                    if PLAYER1 and int(text_boost)>0:
                        Q1 = True
                        app_board(map_three0, Xsp, ln, X, map_bust0)
                    if PLAYER2:
                        stop_enemy = True
                        Q2 = True
                        app_sword(map_three0, Xsp, ln, X, map_bust0)

                if event.key == pygame.K_x:
                    if Q1:
                        text_boost = str(int(text_boost) - 1)
                        text_surf3 = font.render(text_boost, True, (0, 0, 0))
                    Q1 = False
                    Q2 = False

    if level_1:
        flag_levels = False
        block_check()

    if level_2:
        flag_levels = False
        block_check()

    if level_3:
        flag_levels = False
        block_check()

    if level_4:
        flag_levels = False
        block_check()

    if level_5:
        flag_levels = False
        block_check()

    if level_6:
        flag_levels = False
        block_check()

    if level_7:
        flag_levels = False
        block_check()

    if level_8:
        flag_levels = False
        block_check()

    if level_9:
        flag_levels = False
        block_check()

    if flag_levels:
        WIN = False
        OVER = False
        window.blit(levels, (0, 0))
        LEV0 = sorted(LEV0, key=lambda x: (x[1]))
        text_sort1 = '1. ' + LEV0[0][0] + '  ' + str(LEV0[0][1]) + 'сек'
        text_sort2 = '2. ' + LEV0[1][0] + '  ' + str(LEV0[1][1]) + 'сек'
        text_sort3 = '3. ' + LEV0[2][0] + '  ' + str(LEV0[2][1]) + 'сек'
        text_sort4 = '4. ' + LEV0[3][0] + '  ' + str(LEV0[3][1]) + 'сек'
        text_sort5 = '5. ' + LEV0[4][0] + '  ' + str(LEV0[4][1]) + 'сек'
        text_sort6 = '6. ' + LEV0[5][0] + '  ' + str(LEV0[5][1]) + 'сек'
        text_sort7 = '7. ' + LEV0[6][0] + '  ' + str(LEV0[6][1]) + 'сек'
        text_sort8 = '8. ' + LEV0[7][0] + '  ' + str(LEV0[7][1]) + 'сек'
        text_sort9 = '9. ' + LEV0[8][0] + '  ' + str(LEV0[8][1]) + 'сек'
        text_sort10 = '10. ' + LEV0[9][0] + '  ' + str(LEV0[9][1]) + 'сек'
        text_surf10 = font.render(text_sort1, True, (255, 255, 255))
        text_surf11 = font.render(text_sort2, True, (255, 255, 255))
        text_surf12 = font.render(text_sort3, True, (255, 255, 255))
        text_surf13 = font.render(text_sort4, True, (255, 255, 255))
        text_surf14 = font.render(text_sort5, True, (255, 255, 255))
        text_surf15 = font.render(text_sort6, True, (255, 255, 255))
        text_surf16 = font.render(text_sort7, True, (255, 255, 255))
        text_surf17 = font.render(text_sort8, True, (255, 255, 255))
        text_surf18 = font.render(text_sort9, True, (255, 255, 255))
        text_surf19 = font.render(text_sort10, True, (255, 255, 255))

        LEV1 = sorted(LEV1, key=lambda x: (x[1]))
        text_sort11 = '1. ' + LEV1[0][0] + '  ' + str(LEV1[0][1]) + 'сек'
        text_sort12 = '2. ' + LEV1[1][0] + '  ' + str(LEV1[1][1]) + 'сек'
        text_sort13 = '3. ' + LEV1[2][0] + '  ' + str(LEV1[2][1]) + 'сек'
        text_sort14 = '4. ' + LEV1[3][0] + '  ' + str(LEV1[3][1]) + 'сек'
        text_sort15 = '5. ' + LEV1[4][0] + '  ' + str(LEV1[4][1]) + 'сек'
        text_sort16 = '6. ' + LEV1[5][0] + '  ' + str(LEV1[5][1]) + 'сек'
        text_sort17 = '7. ' + LEV1[6][0] + '  ' + str(LEV1[6][1]) + 'сек'
        text_sort18 = '8. ' + LEV1[7][0] + '  ' + str(LEV1[7][1]) + 'сек'
        text_sort19 = '9. ' + LEV1[8][0] + '  ' + str(LEV1[8][1]) + 'сек'
        text_sort20 = '10. ' + LEV1[9][0] + '  ' + str(LEV1[9][1]) + 'сек'
        text_surf20 = font.render(text_sort11, True, (255, 255, 255))
        text_surf21 = font.render(text_sort12, True, (255, 255, 255))
        text_surf22 = font.render(text_sort13, True, (255, 255, 255))
        text_surf23 = font.render(text_sort14, True, (255, 255, 255))
        text_surf24 = font.render(text_sort15, True, (255, 255, 255))
        text_surf25 = font.render(text_sort16, True, (255, 255, 255))
        text_surf26 = font.render(text_sort17, True, (255, 255, 255))
        text_surf27 = font.render(text_sort18, True, (255, 255, 255))
        text_surf28 = font.render(text_sort19, True, (255, 255, 255))
        text_surf29 = font.render(text_sort20, True, (255, 255, 255))

        LEV2 = sorted(LEV2, key=lambda x: (x[1]))
        text_sort21 = '1. ' + LEV2[0][0] + '  ' + str(LEV2[0][1]) + 'сек'
        text_sort22 = '2. ' + LEV2[1][0] + '  ' + str(LEV2[1][1]) + 'сек'
        text_sort23 = '3. ' + LEV2[2][0] + '  ' + str(LEV2[2][1]) + 'сек'
        text_sort24 = '4. ' + LEV2[3][0] + '  ' + str(LEV2[3][1]) + 'сек'
        text_sort25 = '5. ' + LEV2[4][0] + '  ' + str(LEV2[4][1]) + 'сек'
        text_sort26 = '6. ' + LEV2[5][0] + '  ' + str(LEV2[5][1]) + 'сек'
        text_sort27 = '7. ' + LEV2[6][0] + '  ' + str(LEV2[6][1]) + 'сек'
        text_sort28 = '8. ' + LEV2[7][0] + '  ' + str(LEV2[7][1]) + 'сек'
        text_sort29 = '9. ' + LEV2[8][0] + '  ' + str(LEV2[8][1]) + 'сек'
        text_sort30 = '10. ' + LEV2[9][0] + '  ' + str(LEV2[9][1]) + 'сек'
        text_surf30 = font.render(text_sort21, True, (255, 255, 255))
        text_surf31 = font.render(text_sort22, True, (255, 255, 255))
        text_surf32 = font.render(text_sort23, True, (255, 255, 255))
        text_surf33 = font.render(text_sort24, True, (255, 255, 255))
        text_surf34 = font.render(text_sort25, True, (255, 255, 255))
        text_surf35 = font.render(text_sort26, True, (255, 255, 255))
        text_surf36 = font.render(text_sort27, True, (255, 255, 255))
        text_surf37 = font.render(text_sort28, True, (255, 255, 255))
        text_surf38 = font.render(text_sort29, True, (255, 255, 255))
        text_surf39 = font.render(text_sort30, True, (255, 255, 255))

        LEV3 = sorted(LEV3, key=lambda x: (x[1]))
        text_sort31 = '1. ' + LEV3[0][0] + '  ' + str(LEV3[0][1]) + 'сек'
        text_sort32 = '2. ' + LEV3[1][0] + '  ' + str(LEV3[1][1]) + 'сек'
        text_sort33 = '3. ' + LEV3[2][0] + '  ' + str(LEV3[2][1]) + 'сек'
        text_sort34 = '4. ' + LEV3[3][0] + '  ' + str(LEV3[3][1]) + 'сек'
        text_sort35 = '5. ' + LEV3[4][0] + '  ' + str(LEV3[4][1]) + 'сек'
        text_sort36 = '6. ' + LEV3[5][0] + '  ' + str(LEV3[5][1]) + 'сек'
        text_sort37 = '7. ' + LEV3[6][0] + '  ' + str(LEV3[6][1]) + 'сек'
        text_sort38 = '8. ' + LEV3[7][0] + '  ' + str(LEV3[7][1]) + 'сек'
        text_sort39 = '9. ' + LEV3[8][0] + '  ' + str(LEV3[8][1]) + 'сек'
        text_sort40 = '10. ' + LEV3[9][0] + '  ' + str(LEV3[9][1]) + 'сек'
        text_surf40 = font.render(text_sort31, True, (255, 255, 255))
        text_surf41 = font.render(text_sort32, True, (255, 255, 255))
        text_surf42 = font.render(text_sort33, True, (255, 255, 255))
        text_surf43 = font.render(text_sort34, True, (255, 255, 255))
        text_surf44 = font.render(text_sort35, True, (255, 255, 255))
        text_surf45 = font.render(text_sort36, True, (255, 255, 255))
        text_surf46 = font.render(text_sort37, True, (255, 255, 255))
        text_surf47 = font.render(text_sort38, True, (255, 255, 255))
        text_surf48 = font.render(text_sort39, True, (255, 255, 255))
        text_surf49 = font.render(text_sort40, True, (255, 255, 255))

        LEV4 = sorted(LEV4, key=lambda x: (x[1]))
        text_sort41 = '1. ' + LEV4[0][0] + '  ' + str(LEV4[0][1]) + 'сек'
        text_sort42 = '2. ' + LEV4[1][0] + '  ' + str(LEV4[1][1]) + 'сек'
        text_sort43 = '3. ' + LEV4[2][0] + '  ' + str(LEV4[2][1]) + 'сек'
        text_sort44 = '4. ' + LEV4[3][0] + '  ' + str(LEV4[3][1]) + 'сек'
        text_sort45 = '5. ' + LEV4[4][0] + '  ' + str(LEV4[4][1]) + 'сек'
        text_sort46 = '6. ' + LEV4[5][0] + '  ' + str(LEV4[5][1]) + 'сек'
        text_sort47 = '7. ' + LEV4[6][0] + '  ' + str(LEV4[6][1]) + 'сек'
        text_sort48 = '8. ' + LEV4[7][0] + '  ' + str(LEV4[7][1]) + 'сек'
        text_sort49 = '9. ' + LEV4[8][0] + '  ' + str(LEV4[8][1]) + 'сек'
        text_sort50 = '10. ' + LEV4[9][0] + '  ' + str(LEV4[9][1]) + 'сек'
        text_surf50 = font.render(text_sort41, True, (255, 255, 255))
        text_surf51 = font.render(text_sort42, True, (255, 255, 255))
        text_surf52 = font.render(text_sort43, True, (255, 255, 255))
        text_surf53 = font.render(text_sort44, True, (255, 255, 255))
        text_surf54 = font.render(text_sort45, True, (255, 255, 255))
        text_surf55 = font.render(text_sort46, True, (255, 255, 255))
        text_surf56 = font.render(text_sort47, True, (255, 255, 255))
        text_surf57 = font.render(text_sort48, True, (255, 255, 255))
        text_surf58 = font.render(text_sort49, True, (255, 255, 255))
        text_surf59 = font.render(text_sort50, True, (255, 255, 255))

        LEV5 = sorted(LEV5, key=lambda x: (x[1]))
        text_sort51 = '1. ' + LEV5[0][0] + '  ' + str(LEV5[0][1]) + 'сек'
        text_sort52 = '2. ' + LEV5[1][0] + '  ' + str(LEV5[1][1]) + 'сек'
        text_sort53 = '3. ' + LEV5[2][0] + '  ' + str(LEV5[2][1]) + 'сек'
        text_sort54 = '4. ' + LEV5[3][0] + '  ' + str(LEV5[3][1]) + 'сек'
        text_sort55 = '5. ' + LEV5[4][0] + '  ' + str(LEV5[4][1]) + 'сек'
        text_sort56 = '6. ' + LEV5[5][0] + '  ' + str(LEV5[5][1]) + 'сек'
        text_sort57 = '7. ' + LEV5[6][0] + '  ' + str(LEV5[6][1]) + 'сек'
        text_sort58 = '8. ' + LEV5[7][0] + '  ' + str(LEV5[7][1]) + 'сек'
        text_sort59 = '9. ' + LEV5[8][0] + '  ' + str(LEV5[8][1]) + 'сек'
        text_sort60 = '10. ' + LEV5[9][0] + '  ' + str(LEV5[9][1]) + 'сек'
        text_surf60 = font.render(text_sort51, True, (255, 255, 255))
        text_surf61 = font.render(text_sort52, True, (255, 255, 255))
        text_surf62 = font.render(text_sort53, True, (255, 255, 255))
        text_surf63 = font.render(text_sort54, True, (255, 255, 255))
        text_surf64 = font.render(text_sort55, True, (255, 255, 255))
        text_surf65 = font.render(text_sort56, True, (255, 255, 255))
        text_surf66 = font.render(text_sort57, True, (255, 255, 255))
        text_surf67 = font.render(text_sort58, True, (255, 255, 255))
        text_surf68 = font.render(text_sort59, True, (255, 255, 255))
        text_surf69 = font.render(text_sort60, True, (255, 255, 255))

        LEV6 = sorted(LEV6, key=lambda x: (x[1]))
        text_sort61 = '1. ' + LEV6[0][0] + '  ' + str(LEV6[0][1]) + 'сек'
        text_sort62 = '2. ' + LEV6[1][0] + '  ' + str(LEV6[1][1]) + 'сек'
        text_sort63 = '3. ' + LEV6[2][0] + '  ' + str(LEV6[2][1]) + 'сек'
        text_sort64 = '4. ' + LEV6[3][0] + '  ' + str(LEV6[3][1]) + 'сек'
        text_sort65 = '5. ' + LEV6[4][0] + '  ' + str(LEV6[4][1]) + 'сек'
        text_sort66 = '6. ' + LEV6[5][0] + '  ' + str(LEV6[5][1]) + 'сек'
        text_sort67 = '7. ' + LEV6[6][0] + '  ' + str(LEV6[6][1]) + 'сек'
        text_sort68 = '8. ' + LEV6[7][0] + '  ' + str(LEV6[7][1]) + 'сек'
        text_sort69 = '9. ' + LEV6[8][0] + '  ' + str(LEV6[8][1]) + 'сек'
        text_sort70 = '10. ' + LEV6[9][0] + '  ' + str(LEV6[9][1]) + 'сек'
        text_surf70 = font.render(text_sort61, True, (255, 255, 255))
        text_surf71 = font.render(text_sort62, True, (255, 255, 255))
        text_surf72 = font.render(text_sort63, True, (255, 255, 255))
        text_surf73 = font.render(text_sort64, True, (255, 255, 255))
        text_surf74 = font.render(text_sort65, True, (255, 255, 255))
        text_surf75 = font.render(text_sort66, True, (255, 255, 255))
        text_surf76 = font.render(text_sort67, True, (255, 255, 255))
        text_surf77 = font.render(text_sort68, True, (255, 255, 255))
        text_surf78 = font.render(text_sort69, True, (255, 255, 255))
        text_surf79 = font.render(text_sort70, True, (255, 255, 255))

        LEV7 = sorted(LEV7, key=lambda x: (x[1]))
        text_sort71 = '1. ' + LEV7[0][0] + '  ' + str(LEV7[0][1]) + 'сек'
        text_sort72 = '2. ' + LEV7[1][0] + '  ' + str(LEV7[1][1]) + 'сек'
        text_sort73 = '3. ' + LEV7[2][0] + '  ' + str(LEV7[2][1]) + 'сек'
        text_sort74 = '4. ' + LEV7[3][0] + '  ' + str(LEV7[3][1]) + 'сек'
        text_sort75 = '5. ' + LEV7[4][0] + '  ' + str(LEV7[4][1]) + 'сек'
        text_sort76 = '6. ' + LEV7[5][0] + '  ' + str(LEV7[5][1]) + 'сек'
        text_sort77 = '7. ' + LEV7[6][0] + '  ' + str(LEV7[6][1]) + 'сек'
        text_sort78 = '8. ' + LEV7[7][0] + '  ' + str(LEV7[7][1]) + 'сек'
        text_sort79 = '9. ' + LEV7[8][0] + '  ' + str(LEV7[8][1]) + 'сек'
        text_sort80 = '10. ' + LEV7[9][0] + '  ' + str(LEV7[9][1]) + 'сек'
        text_surf80 = font.render(text_sort71, True, (255, 255, 255))
        text_surf81 = font.render(text_sort72, True, (255, 255, 255))
        text_surf82 = font.render(text_sort73, True, (255, 255, 255))
        text_surf83 = font.render(text_sort74, True, (255, 255, 255))
        text_surf84 = font.render(text_sort75, True, (255, 255, 255))
        text_surf85 = font.render(text_sort76, True, (255, 255, 255))
        text_surf86 = font.render(text_sort77, True, (255, 255, 255))
        text_surf87 = font.render(text_sort78, True, (255, 255, 255))
        text_surf88 = font.render(text_sort79, True, (255, 255, 255))
        text_surf89 = font.render(text_sort80, True, (255, 255, 255))

        LEV8 = sorted(LEV8, key=lambda x: (x[1]))
        text_sort81 = '1. ' + LEV8[0][0] + '  ' + str(LEV8[0][1]) + 'сек'
        text_sort82 = '2. ' + LEV8[1][0] + '  ' + str(LEV8[1][1]) + 'сек'
        text_sort83 = '3. ' + LEV8[2][0] + '  ' + str(LEV8[2][1]) + 'сек'
        text_sort84 = '4. ' + LEV8[3][0] + '  ' + str(LEV8[3][1]) + 'сек'
        text_sort85 = '5. ' + LEV8[4][0] + '  ' + str(LEV8[4][1]) + 'сек'
        text_sort86 = '6. ' + LEV8[5][0] + '  ' + str(LEV8[5][1]) + 'сек'
        text_sort87 = '7. ' + LEV8[6][0] + '  ' + str(LEV8[6][1]) + 'сек'
        text_sort88 = '8. ' + LEV8[7][0] + '  ' + str(LEV8[7][1]) + 'сек'
        text_sort89 = '9. ' + LEV8[8][0] + '  ' + str(LEV8[8][1]) + 'сек'
        text_sort90 = '10. ' + LEV8[9][0] + '  ' + str(LEV8[9][1]) + 'сек'
        text_surf90 = font.render(text_sort81, True, (255, 255, 255))
        text_surf91 = font.render(text_sort82, True, (255, 255, 255))
        text_surf92 = font.render(text_sort83, True, (255, 255, 255))
        text_surf93 = font.render(text_sort84, True, (255, 255, 255))
        text_surf94 = font.render(text_sort85, True, (255, 255, 255))
        text_surf95 = font.render(text_sort86, True, (255, 255, 255))
        text_surf96 = font.render(text_sort87, True, (255, 255, 255))
        text_surf97 = font.render(text_sort88, True, (255, 255, 255))
        text_surf98 = font.render(text_sort89, True, (255, 255, 255))
        text_surf99 = font.render(text_sort90, True, (255, 255, 255))

        LEV9 = sorted(LEV9, key=lambda x: (x[1]))
        text_sort91 = '1. ' + LEV9[0][0] + '  ' + str(LEV9[0][1]) + 'сек'
        text_sort92 = '2. ' + LEV9[1][0] + '  ' + str(LEV9[1][1]) + 'сек'
        text_sort93 = '3. ' + LEV9[2][0] + '  ' + str(LEV9[2][1]) + 'сек'
        text_sort94 = '4. ' + LEV9[3][0] + '  ' + str(LEV9[3][1]) + 'сек'
        text_sort95 = '5. ' + LEV9[4][0] + '  ' + str(LEV9[4][1]) + 'сек'
        text_sort96 = '6. ' + LEV9[5][0] + '  ' + str(LEV9[5][1]) + 'сек'
        text_sort97 = '7. ' + LEV9[6][0] + '  ' + str(LEV9[6][1]) + 'сек'
        text_sort98 = '8. ' + LEV9[7][0] + '  ' + str(LEV9[7][1]) + 'сек'
        text_sort99 = '9. ' + LEV9[8][0] + '  ' + str(LEV9[8][1]) + 'сек'
        text_sort100 = '10. ' + LEV9[9][0] + '  ' + str(LEV9[9][1]) + 'сек'
        text_surf100 = font.render(text_sort91, True, (255, 255, 255))
        text_surf101 = font.render(text_sort92, True, (255, 255, 255))
        text_surf102 = font.render(text_sort93, True, (255, 255, 255))
        text_surf103 = font.render(text_sort94, True, (255, 255, 255))
        text_surf104 = font.render(text_sort95, True, (255, 255, 255))
        text_surf105 = font.render(text_sort96, True, (255, 255, 255))
        text_surf106 = font.render(text_sort97, True, (255, 255, 255))
        text_surf107 = font.render(text_sort98, True, (255, 255, 255))
        text_surf108 = font.render(text_sort99, True, (255, 255, 255))
        text_surf109 = font.render(text_sort100, True, (255, 255, 255))

    if fl_error: # ошибка ввода
        window.blit(error, (935, 33))

    if 73 <= x <= 185 and 69 <= y <= 174 and flag_levels and (not WIN or not OVER):
        window.blit(text_surf10, (907, 114))
        window.blit(text_surf11, (907, 157))
        window.blit(text_surf12, (907, 200))
        window.blit(text_surf13, (907, 243))
        window.blit(text_surf14, (907, 286))
        window.blit(text_surf15, (907, 329))
        window.blit(text_surf16, (907, 372))
        window.blit(text_surf17, (907, 415))
        window.blit(text_surf18, (907, 458))
        window.blit(text_surf19, (907, 501))

    if 254 <= x <= 365 and 97 <= y <= 203 and flag_levels and (not WIN or not OVER):
        window.blit(text_surf20, (907, 114))
        window.blit(text_surf21, (907, 157))
        window.blit(text_surf22, (907, 200))
        window.blit(text_surf23, (907, 243))
        window.blit(text_surf24, (907, 286))
        window.blit(text_surf25, (907, 329))
        window.blit(text_surf26, (907, 372))
        window.blit(text_surf27, (907, 415))
        window.blit(text_surf28, (907, 458))
        window.blit(text_surf29, (907, 501))

    if 448 <= x <= 557 and 70 <= y <= 178 and flag_levels and (not WIN or not OVER):
        window.blit(text_surf30, (907, 114))
        window.blit(text_surf31, (907, 157))
        window.blit(text_surf32, (907, 200))
        window.blit(text_surf33, (907, 243))
        window.blit(text_surf34, (907, 286))
        window.blit(text_surf35, (907, 329))
        window.blit(text_surf36, (907, 372))
        window.blit(text_surf37, (907, 415))
        window.blit(text_surf38, (907, 458))
        window.blit(text_surf39, (907, 501))

    if 626 <= x <= 735 and 137 <= y <= 243 and flag_levels and (not WIN or not OVER):
        window.blit(text_surf40, (907, 114))
        window.blit(text_surf41, (907, 157))
        window.blit(text_surf42, (907, 200))
        window.blit(text_surf43, (907, 243))
        window.blit(text_surf44, (907, 286))
        window.blit(text_surf45, (907, 329))
        window.blit(text_surf46, (907, 372))
        window.blit(text_surf47, (907, 415))
        window.blit(text_surf48, (907, 458))
        window.blit(text_surf49, (907, 501))

    if 138 <= x <= 246 and 277 <= y <= 384 and flag_levels and (not WIN or not OVER):
        window.blit(text_surf50, (907, 114))
        window.blit(text_surf51, (907, 157))
        window.blit(text_surf52, (907, 200))
        window.blit(text_surf53, (907, 243))
        window.blit(text_surf54, (907, 286))
        window.blit(text_surf55, (907, 329))
        window.blit(text_surf56, (907, 372))
        window.blit(text_surf57, (907, 415))
        window.blit(text_surf58, (907, 458))
        window.blit(text_surf59, (907, 501))

    if 419 <= x <= 530 and 241 <= y <= 345 and flag_levels and (not WIN or not OVER):
        window.blit(text_surf60, (907, 114))
        window.blit(text_surf61, (907, 157))
        window.blit(text_surf62, (907, 200))
        window.blit(text_surf63, (907, 243))
        window.blit(text_surf64, (907, 286))
        window.blit(text_surf65, (907, 329))
        window.blit(text_surf66, (907, 372))
        window.blit(text_surf67, (907, 415))
        window.blit(text_surf68, (907, 458))
        window.blit(text_surf69, (907, 501))

    if 634 <= x <= 744 and 321 <= y <= 427 and flag_levels and (not WIN or not OVER):
        window.blit(text_surf70, (907, 114))
        window.blit(text_surf71, (907, 157))
        window.blit(text_surf72, (907, 200))
        window.blit(text_surf73, (907, 243))
        window.blit(text_surf74, (907, 286))
        window.blit(text_surf75, (907, 329))
        window.blit(text_surf76, (907, 372))
        window.blit(text_surf77, (907, 415))
        window.blit(text_surf78, (907, 458))
        window.blit(text_surf79, (907, 501))

    if 84 <= x <= 193 and 466 <= y <= 574 and flag_levels and (not WIN or not OVER):
        window.blit(text_surf80, (907, 114))
        window.blit(text_surf81, (907, 157))
        window.blit(text_surf82, (907, 200))
        window.blit(text_surf83, (907, 243))
        window.blit(text_surf84, (907, 286))
        window.blit(text_surf85, (907, 329))
        window.blit(text_surf86, (907, 372))
        window.blit(text_surf87, (907, 415))
        window.blit(text_surf88, (907, 458))
        window.blit(text_surf89, (907, 501))

    if 321 <= x <= 432 and 400 <= y <= 509 and flag_levels and (not WIN or not OVER):
        window.blit(text_surf90, (907, 114))
        window.blit(text_surf91, (907, 157))
        window.blit(text_surf92, (907, 200))
        window.blit(text_surf93, (907, 243))
        window.blit(text_surf94, (907, 286))
        window.blit(text_surf95, (907, 329))
        window.blit(text_surf96, (907, 372))
        window.blit(text_surf97, (907, 415))
        window.blit(text_surf98, (907, 458))
        window.blit(text_surf99, (907, 501))

    if 519 <= x <= 631 and 478 <= y <= 588 and flag_levels and (not WIN or not OVER):
        window.blit(text_surf100, (907, 114))
        window.blit(text_surf101, (907, 157))
        window.blit(text_surf102, (907, 200))
        window.blit(text_surf103, (907, 243))
        window.blit(text_surf104, (907, 286))
        window.blit(text_surf105, (907, 329))
        window.blit(text_surf106, (907, 372))
        window.blit(text_surf107, (907, 415))
        window.blit(text_surf108, (907, 458))
        window.blit(text_surf109, (907, 501))

    for element in pygame.event.get():
        pos = pygame.mouse.get_pos()
        if element.type == pygame.QUIT:
            flag = False
            pygame.quit()
            exit()
        x, y = pos[0], pos[1]

        if element.type == pygame.MOUSEBUTTONDOWN:
            if 300 <= pos[0] <= 1063 and 120 <= pos[1] <= 517 and (WIN == True or OVER):
                sqlite_connection = sqlite3.connect('BD')
                cursor = sqlite_connection.cursor()
                sql_update_query = """Update players set money = ? where id = ?"""
                data = (int(text_money), text)
                cursor.execute(sql_update_query, data)
                sqlite_connection.commit()
                cursor.close()

                sqlite_connection = sqlite3.connect('BD')
                cursor = sqlite_connection.cursor()
                if L0:
                    for i in range(len(LEV0)):
                        if LEV0[i][0]==text:
                            r = i
                            break
                    if int(tick) <= int(LEV0[r][1]):
                        sql_update_query = """Update lev0 set time = ? where id = ?"""
                        data = (tick, text)
                if L1:
                    for i in range(len(LEV1)):
                        if LEV1[i][0] == text:
                            r = i
                            break
                    if int(tick) <= int(LEV1[r][1]):
                        sql_update_query = """Update lev1 set time = ? where id = ?"""
                        data = (tick, text)
                if L2:
                    for i in range(len(LEV2)):
                        if LEV2[i][0] == text:
                            r = i
                            break
                    if int(tick) <= int(LEV2[r][1]):
                        sql_update_query = """Update lev2 set time = ? where id = ?"""
                        data = (tick, text)
                if L3:
                    for i in range(len(LEV3)):
                        if LEV3[i][0] == text:
                            r = i
                            break
                    if int(tick) <= int(LEV3[r][1]):
                        sql_update_query = """Update lev3 set time = ? where id = ?"""
                        data = (tick, text)
                if L4:
                    for i in range(len(LEV4)):
                        if LEV4[i][0] == text:
                            r = i
                            break
                    if int(tick) <= int(LEV4[r][1]):
                        sql_update_query = """Update lev4 set time = ? where id = ?"""
                        data = (tick, text)
                if L5:
                    for i in range(len(LEV5)):
                        if LEV5[i][0] == text:
                            r = i
                            break
                    if int(tick) <= int(LEV5[r][1]):
                        sql_update_query = """Update lev5 set time = ? where id = ?"""
                        data = (tick, text)
                if L6:
                    for i in range(len(LEV6)):
                        if LEV6[i][0] == text:
                            r = i
                            break
                    if int(tick) <= int(LEV6[r][1]):
                        sql_update_query = """Update lev6 set time = ? where id = ?"""
                        data = (tick, text)
                if L7:
                    for i in range(len(LEV7)):
                        if LEV7[i][0] == text:
                            r = i
                            break
                    if int(tick) <= int(LEV7[r][1]):
                        sql_update_query = """Update lev7 set time = ? where id = ?"""
                        data = (tick, text)
                if L8:
                    for i in range(len(LEV8)):
                        if LEV8[i][0] == text:
                            r = i
                            break
                    if int(tick) <= int(LEV8[r][1]):
                        sql_update_query = """Update lev8 set time = ? where id = ?"""
                        data = (tick, text)
                if L9:
                    for i in range(len(LEV9)):
                        if LEV9[i][0] == text:
                            r = i
                            break
                    if int(tick) <= int(LEV9[r][1]):
                        sql_update_query = """Update lev9 set time = ? where id = ?"""
                        data = (tick, text)
                cursor.execute(sql_update_query, data)
                sqlite_connection.commit()
                flag_play = False
                flag_levels = True
                L0 = False

            if 73 <= pos[0] <= 185 and 69 <= pos[1] <= 174 and flag_levels and (not WIN and not OVER):
                level_0 = True

            if 254 <= pos[0] <= 365 and 97 <= pos[1] <= 203 and flag_levels and (not WIN and not OVER):
                level_1 = True

            if 448 <= pos[0] <= 557 and 70 <= pos[1] <= 178 and flag_levels and (not WIN and not OVER):
                level_2 = True

            if 626 <= pos[0] <= 735 and 137 <= pos[1] <= 243 and flag_levels and (not WIN and not OVER):
                level_3 = True

            if 138 <= pos[0] <= 246 and 277 <= pos[1] <= 384 and flag_levels and (not WIN and not OVER):
                level_4 = True

            if 419 <= pos[0] <= 530 and 241 <= pos[1] <= 345 and flag_levels and (not WIN and not OVER):
                level_5 = True

            if 634 <= pos[0] <= 744 and 321 <= pos[1] <= 427 and flag_levels and (not WIN and not OVER):
                level_6 = True

            if 84 <= pos[0] <= 193 and 466 <= pos[1] <= 574 and flag_levels and (not WIN and not OVER):
                level_7 = True

            if 321 <= pos[0] <= 432 and 400 <= pos[1] <= 509 and flag_levels and (not WIN and not OVER):
                level_8 = True

            if 519 <= pos[0] <= 631 and 478 <= pos[1] <= 588 and flag_levels and (not WIN and not OVER):
                level_9 = True

            if 0 <= pos[0] <= 56 and 235 <= pos[1] <= 390 and flag_levels: # переход на данные игрока
                player1 = True
                player2 = False
                flag_finish = True
                flag_levels = False

            if 1053 <= pos[0] <= 1300 and 450 <= pos[1] <= 650 and flag_finish: # переход на карту
                flag_play = True
                flag_finish = False

            if (((270 <= pos[0] <= 325 and 294 <= pos[1] <= 348) or
                    (956 <= pos[0] <= 1022 and 294 <= pos[1] <= 348)) and flag_finish and player1):
                player2 = True
                player1 = False

            elif (((270 <= pos[0] <= 325 and 294 <= pos[1] <= 348) or
                    (956 <= pos[0] <= 1022 and 294 <= pos[1] <= 348)) and flag_finish and player2):
                player1 = True
                player2 = False

            if 72 <= pos[0] <= 333 and 486 <= pos[1] <= 584  and flag_finish:
                if player1:
                    if int(text_money)>=int(text_up):
                        text_money = int(text_money)-int(text_up)
                        text_heart = int(text_heart)+2
                        text_boost = int(text_boost)+2
                        if str(text_up)[0] == '1':
                            text_up = int(text_up) * 5
                        else:
                            text_up = int(text_up) * 10
                        sqlite_connection = sqlite3.connect('BD')
                        cursor = sqlite_connection.cursor()
                        sql_update_query = """Update players set heart = ?, boost = ?, up = ?, money = ? where id = ?"""
                        data = (text_heart, text_boost, text_up, text_money, text)
                        cursor.execute(sql_update_query, data)
                        sqlite_connection.commit()
                        cursor.close()
                        text_money = str(text_money)
                        text_heart = str(text_heart)
                        text_boost = str(text_boost)
                        text_up = str(text_up)
                elif player2:
                    if int(text_money)>=int(text_up2):
                        text_money = int(text_money)-int(text_up2)
                        text_heart2 = int(text_heart2)+2
                        text_boost2 = int(text_boost2)+2
                        if str(text_up2)[0] == '1':
                            text_up2 = int(text_up) * 5
                        else:
                            text_up2 = int(text_up2) * 10
                        sqlite_connection = sqlite3.connect('BD')
                        cursor = sqlite_connection.cursor()
                        sql_update_query = """Update players set heart2 = ?, boost2 = ?, up2 = ?, money = ? where id = ?"""
                        data = (text_heart2, text_boost2, text_up2, text_money, text)
                        cursor.execute(sql_update_query, data)
                        sqlite_connection.commit()
                        cursor.close()
                        text_money = str(text_money)
                        text_heart2 = str(text_heart2)
                        text_boost2 = str(text_boost2)
                        text_up2 = str(text_up2)

            pos1 = element.pos

            if 957 <= pos1[0] <= 1236  and 206 <= pos1[1] <= 227 and flag_start: # вход
                text = ""
                input_active2 = False
                input_active = True

            if 957 <= pos1[0] <= 1236  and 400 <= pos1[1] <= 427 and flag_start: # регитрация
                text = ""
                input_active = False
                input_active2 = True

        elif element.type == pygame.KEYDOWN and input_active: # вход
            if element.key == pygame.K_RETURN:
                fl_error = False
                connection = sqlite3.connect('BD')
                cursor = connection.cursor()

                sqlite_select_query0 = """SELECT * from lev0"""
                sqlite_select_query1 = """SELECT * from lev1"""
                sqlite_select_query2 = """SELECT * from lev2"""
                sqlite_select_query3 = """SELECT * from lev3"""
                sqlite_select_query4 = """SELECT * from lev4"""
                sqlite_select_query5 = """SELECT * from lev5"""
                sqlite_select_query6 = """SELECT * from lev6"""
                sqlite_select_query7 = """SELECT * from lev7"""
                sqlite_select_query8 = """SELECT * from lev8"""
                sqlite_select_query9 = """SELECT * from lev9"""

                sqlite_select_query = """SELECT * from players"""
                cursor.execute(sqlite_select_query)
                records = cursor.fetchall()
                if len(records) == 0:
                    sqlite_insert_with_param = """INSERT INTO players
                                                                      (id, heart, boost, heart2, boost2, up, up2, money)
                                                                      VALUES
                                                                      (?, ?, ?, ?, ?, ?, ?, ?);"""
                    data_tuple = (text, 3, 1, 3, 1, 100, 100, 0)
                    cursor.execute(sqlite_insert_with_param, data_tuple)

                    #0
                    cursor.execute(sqlite_select_query0)
                    records0 = cursor.fetchall()
                    sqlite_insert_with_param0 = """INSERT INTO lev0
                                                                      (id, time)
                                                                      VALUES
                                                                      (?, ?);"""
                    data_tuple0 = (text, '0')
                    cursor.execute(sqlite_insert_with_param0, data_tuple0)
                    #1
                    cursor.execute(sqlite_select_query1)
                    records1 = cursor.fetchall()
                    sqlite_insert_with_param1 = """INSERT INTO lev1
                                                                    (id, time)
                                                                    VALUES
                                                                    (?, ?);"""
                    data_tuple1 = (text, '0')
                    cursor.execute(sqlite_insert_with_param1, data_tuple1)
                    #2
                    cursor.execute(sqlite_select_query2)
                    records2 = cursor.fetchall()
                    sqlite_insert_with_param2 = """INSERT INTO lev2
                                                                   (id, time)
                                                                    VALUES
                                                                    (?, ?);"""
                    data_tuple2 = (text, '0')
                    cursor.execute(sqlite_insert_with_param2, data_tuple2)
                    #3
                    cursor.execute(sqlite_select_query3)
                    records3 = cursor.fetchall()
                    sqlite_insert_with_param3 = """INSERT INTO lev3
                                                                     (id, time)
                                                                     VALUES
                                                                     (?, ?);"""
                    data_tuple3 = (text, '0')
                    cursor.execute(sqlite_insert_with_param3, data_tuple3)
                    #4
                    cursor.execute(sqlite_select_query4)
                    records4 = cursor.fetchall()
                    sqlite_insert_with_param4 = """INSERT INTO lev4
                                                                     (id, time)
                                                                     VALUES
                                                                     (?, ?);"""
                    data_tuple4 = (text, '0')
                    cursor.execute(sqlite_insert_with_param4, data_tuple4)
                    #5
                    cursor.execute(sqlite_select_query5)
                    records5 = cursor.fetchall()
                    sqlite_insert_with_param5 = """INSERT INTO lev5
                                                                     (id, time)
                                                                     VALUES
                                                                     (?, ?);"""
                    data_tuple5 = (text, '0')
                    cursor.execute(sqlite_insert_with_param5, data_tuple5)
                    #6
                    cursor.execute(sqlite_select_query6)
                    records6 = cursor.fetchall()
                    sqlite_insert_with_param6 = """INSERT INTO lev6
                                                                     (id, time)
                                                                     VALUES
                                                                     (?, ?);"""
                    data_tuple6 = (text, '0')
                    cursor.execute(sqlite_insert_with_param6, data_tuple6)
                    #7
                    cursor.execute(sqlite_select_query7)
                    records7 = cursor.fetchall()
                    sqlite_insert_with_param7 = """INSERT INTO lev7
                                                                      (id, time)
                                                                      VALUES
                                                                      (?, ?);"""
                    data_tuple7 = (text, '0')
                    cursor.execute(sqlite_insert_with_param7, data_tuple7)
                    #8
                    cursor.execute(sqlite_select_query8)
                    records8 = cursor.fetchall()
                    sqlite_insert_with_param8 = """INSERT INTO lev8
                                                                     (id, time)
                                                                     VALUES
                                                                     (?, ?);"""
                    data_tuple8 = (text, '0')
                    cursor.execute(sqlite_insert_with_param8, data_tuple8)
                    #9
                    cursor.execute(sqlite_select_query9)
                    records9 = cursor.fetchall()
                    sqlite_insert_with_param9 = """INSERT INTO lev9
                                                                    (id, time)
                                                                    VALUES
                                                                    (?, ?);"""
                    data_tuple9 = (text, '0')
                    cursor.execute(sqlite_insert_with_param9, data_tuple9)

                    connection.commit()
                    cursor.close()
                    flag_finish = True
                    input_active = False
                else:
                    t = []
                    for row in records:
                        t.append(row[0])
                    if text in t:
                        fl_error = True
                        connection.commit()
                        cursor.close()
                    else:
                        sqlite_insert_with_param = """INSERT INTO players
                                                  (id, heart, boost, heart2, boost2, up, up2, money)
                                                  VALUES
                                                  (?, ?, ?, ?, ?, ?, ?, ?);"""
                        data_tuple = (text, 3, 1, 3, 1, 100, 100, 0)
                        cursor.execute(sqlite_insert_with_param, data_tuple)

                        # 0
                        cursor.execute(sqlite_select_query0)
                        records0 = cursor.fetchall()
                        sqlite_insert_with_param0 = """INSERT INTO lev0
                                                                       (id, time)
                                                                       VALUES
                                                                       (?, ?);"""
                        data_tuple0 = (text, '0')
                        cursor.execute(sqlite_insert_with_param0, data_tuple0)
                        # 1
                        cursor.execute(sqlite_select_query1)
                        records1 = cursor.fetchall()
                        sqlite_insert_with_param1 = """INSERT INTO lev1
                                                                        (id, time)
                                                                        VALUES
                                                                        (?, ?);"""
                        data_tuple1 = (text, '0')
                        cursor.execute(sqlite_insert_with_param1, data_tuple1)
                        # 2
                        cursor.execute(sqlite_select_query2)
                        records2 = cursor.fetchall()
                        sqlite_insert_with_param2 = """INSERT INTO lev2
                                                                        (id, time)
                                                                        VALUES
                                                                        (?, ?);"""
                        data_tuple2 = (text, '0')
                        cursor.execute(sqlite_insert_with_param2, data_tuple2)
                        # 3
                        cursor.execute(sqlite_select_query3)
                        records3 = cursor.fetchall()
                        sqlite_insert_with_param3 = """INSERT INTO lev3
                                                                         (id, time)
                                                                         VALUES
                                                                         (?, ?);"""
                        data_tuple3 = (text, '0')
                        cursor.execute(sqlite_insert_with_param3, data_tuple3)
                        # 4
                        cursor.execute(sqlite_select_query4)
                        records4 = cursor.fetchall()
                        sqlite_insert_with_param4 = """INSERT INTO lev4
                                                                         (id, time)
                                                                         VALUES
                                                                         (?, ?);"""
                        data_tuple4 = (text, '0')
                        cursor.execute(sqlite_insert_with_param4, data_tuple4)
                        # 5
                        cursor.execute(sqlite_select_query5)
                        records5 = cursor.fetchall()
                        sqlite_insert_with_param5 = """INSERT INTO lev5
                                                                         (id, time)
                                                                         VALUES
                                                                         (?, ?);"""
                        data_tuple5 = (text, '0')
                        cursor.execute(sqlite_insert_with_param5, data_tuple5)
                        # 6
                        cursor.execute(sqlite_select_query6)
                        records6 = cursor.fetchall()
                        sqlite_insert_with_param6 = """INSERT INTO lev6
                                                                         (id, time)
                                                                         VALUES
                                                                         (?, ?);"""
                        data_tuple6 = (text, '0')
                        cursor.execute(sqlite_insert_with_param6, data_tuple6)
                        # 7
                        cursor.execute(sqlite_select_query7)
                        records7 = cursor.fetchall()
                        sqlite_insert_with_param7 = """INSERT INTO lev7
                                                                         (id, time)
                                                                         VALUES
                                                                         (?, ?);"""
                        data_tuple7 = (text, '0')
                        cursor.execute(sqlite_insert_with_param7, data_tuple7)
                        # 8
                        cursor.execute(sqlite_select_query8)
                        records8 = cursor.fetchall()
                        sqlite_insert_with_param8 = """INSERT INTO lev8
                                                                         (id, time)
                                                                         VALUES
                                                                         (?, ?);"""
                        data_tuple8 = (text, '0')
                        cursor.execute(sqlite_insert_with_param8, data_tuple8)
                        # 9
                        cursor.execute(sqlite_select_query9)
                        records9 = cursor.fetchall()
                        sqlite_insert_with_param9 = """INSERT INTO lev9
                                                                        (id, time)
                                                                        VALUES
                                                                        (?, ?);"""
                        data_tuple9 = (text, '0')
                        cursor.execute(sqlite_insert_with_param9, data_tuple9)

                        connection.commit()
                        cursor.close()
                        flag_finish = True
                        input_active = False
            elif element.key == pygame.K_BACKSPACE:
                text = text[:-1]
            else:
                if len(text) < 10:
                    text += element.unicode

        elif element.type == pygame.KEYDOWN and input_active2: # регитрация
            if element.key == pygame.K_RETURN:
                fl_error = False
                input_active2 = False

                connection = sqlite3.connect('BD')
                cursor = connection.cursor()

                sqlite_select_query = """SELECT * from players"""
                cursor.execute(sqlite_select_query)
                records = cursor.fetchall()

                sqlite_select_query0 = """SELECT * from lev0"""
                cursor.execute(sqlite_select_query0)
                records0 = cursor.fetchall()

                sqlite_select_query1 = """SELECT * from lev1"""
                cursor.execute(sqlite_select_query1)
                records1 = cursor.fetchall()

                sqlite_select_query2 = """SELECT * from lev2"""
                cursor.execute(sqlite_select_query2)
                records2 = cursor.fetchall()

                sqlite_select_query3 = """SELECT * from lev3"""
                cursor.execute(sqlite_select_query3)
                records3 = cursor.fetchall()

                sqlite_select_query4 = """SELECT * from lev4"""
                cursor.execute(sqlite_select_query4)
                records4 = cursor.fetchall()

                sqlite_select_query5 = """SELECT * from lev5"""
                cursor.execute(sqlite_select_query5)
                records5 = cursor.fetchall()

                sqlite_select_query6 = """SELECT * from lev6"""
                cursor.execute(sqlite_select_query6)
                records6 = cursor.fetchall()

                sqlite_select_query7 = """SELECT * from lev7"""
                cursor.execute(sqlite_select_query7)
                records7 = cursor.fetchall()

                sqlite_select_query8 = """SELECT * from lev8"""
                cursor.execute(sqlite_select_query8)
                records8 = cursor.fetchall()

                sqlite_select_query9 = """SELECT * from lev9"""
                cursor.execute(sqlite_select_query9)
                records9 = cursor.fetchall()

                t = []
                heart = []
                boost = []
                heart2 = []
                boost2 = []
                up = []
                up2 = []
                mon = []
                LEV0 = []
                LEV1 = []
                LEV2 = []
                LEV3 = []
                LEV4 = []
                LEV5 = []
                LEV6 = []
                LEV7 = []
                LEV8 = []
                LEV9 = []
                for row in records:
                    t.append(row[0])
                    heart.append(row[1])
                    boost.append(row[2])
                    heart2.append(row[3])
                    boost2.append(row[4])
                    up.append(row[5])
                    up2.append(row[6])
                    mon.append(row[7])
                for row in records0:
                    LEV0.append([row[0], int(row[1])])
                for row in records1:
                    LEV1.append([row[0], int(row[1])])
                for row in records2:
                    LEV2.append([row[0], int(row[1])])
                for row in records3:
                    LEV3.append([row[0], int(row[1])])
                for row in records4:
                    LEV4.append([row[0], int(row[1])])
                for row in records5:
                    LEV5.append([row[0], int(row[1])])
                for row in records6:
                    LEV6.append([row[0], int(row[1])])
                for row in records7:
                    LEV7.append([row[0], int(row[1])])
                for row in records8:
                    LEV8.append([row[0], int(row[1])])
                for row in records9:
                    LEV9.append([row[0], int(row[1])])
                if text in t:
                    text_heart = str(heart[t.index(text)])
                    text_boost = str(boost[t.index(text)])
                    text_heart2 = str(heart2[t.index(text)])
                    text_boost2 = str(boost2[t.index(text)])
                    text_up = str(up[t.index(text)])
                    text_up2 = str(up2[t.index(text)])
                    text_money = str(mon[t.index(text)])
                    fl_error = False
                    connection.commit()
                    cursor.close()
                    flag_finish = True

            elif element.key == pygame.K_BACKSPACE:
                text = text[:-1]
            else:
                if len(text) < 10:
                    text += element.unicode
    if input_active: # вход
        text_surf = font.render(text, True, (75, 0, 130))
        window.blit(text_surf, (957, 198))
    if input_active2: # регитрация
        text_surf = font.render(text, True, (75, 0, 130))
        window.blit(text_surf, (957, 399))

    pygame.display.flip()
