import pygame
import sqlite3
import time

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

map_three0 = ['xx0xxxxxxxxxxxxxxxxxxxxxxx',
             '12121212121212121212121212',
             'xxxxxxxxxxxxxxx3xxxxxxxxxx']
map_bust0 = 'rxxx1xxx1xxxxxxxxx1xxxxxxx'
ln=6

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



def right_move(m_t, Xsp, ln):
    w = Xsp*217.5
    for i in range(0, 15):
        if PLAYER1:
            window.blit(RIGHT[i], (w, 202))
        elif PLAYER2:
            window.blit(RIGHT2[i], (w, 202))
        pygame.display.flip()
        m_b = 'xxxx1xxx1xxxxxxxxx1xxxxxxx'
        block_check(m_t, m_b, ln)
        clock.tick(17)

def left_move(m_t, Xsp, ln):
    w = (Xsp-1) * 217.5
    for i in range(0, 15):
        if PLAYER1:
            window.blit(LEFT[i], (w, 202))
        if PLAYER2:
            window.blit(LEFT2[i], (w, 202))
        pygame.display.flip()
        m_b = 'xxxx1xxx1xxxxxxxxx1xxxxxxx'
        block_check(m_t, m_b, ln)
        clock.tick(17)

def app_board(m_t, Xsp, ln):
    w = Xsp * 217.5
    for i in range(0, 11):
        window.blit(APP_BOARD[i], (w, 202))
        pygame.display.flip()
        m_b = 'xxxx1xxx1xxxxxxxxx1xxxxxxx'
        block_check(m_t, m_b, ln)
        clock.tick(14)

def app_sword(m_t, Xsp, ln):
    w = Xsp * 217.5
    for i in range(0, 3):
        window.blit(APP_SWORD[i], (w, 202))
        pygame.display.flip()
        m_b = 'xxxx1xxx1xxxxxxxxx1xxxxxxx'
        block_check(m_t, m_b, ln)
        clock.tick(14)

def app_fight(m_t, Xsp, ln):
    w = Xsp * 217.5
    for i in range(0, 3):
        window.blit(APP_FIGHT[i], (w, 202))
        pygame.display.flip()
        m_b = 'xxxx1xxx1xxxxxxxxx1xxxxxxx'
        block_check(m_t, m_b, ln)
        clock.tick(14)

def board_right(m_t, Xsp, ln):
    w = Xsp * 217.5
    for i in range(0, 3):
        window.blit(BOARD_RIGHT[i], (w, 202))
        pygame.display.flip()
        m_b = 'xxxx1xxx1xxxxxxxxx1xxxxxxx'
        block_check(m_t, m_b, ln)
        clock.tick(10)

def board_left(m_t, Xsp, ln):
    w = (Xsp - 1) * 217.5
    for i in range(0, 3):
        window.blit(BOARD_LEFT[i], (w, 202))
        pygame.display.flip()
        m_b = 'xxxx1xxx1xxxxxxxxx1xxxxxxx'
        block_check(m_t, m_b, ln)
        clock.tick(10)

def board_high(m_t, Xsp, ln):
    w = Xsp * 217.5
    for i in range(0, 3):
        window.blit(BOARD_HIDE[i], (w, 0))
        pygame.display.flip()
        m_b = 'xxxx1xxx1xxxxxxxxx1xxxxxxx'
        block_check(m_t, m_b, ln)
        clock.tick(5)
    for i in range(2, 0, -1):
        window.blit(BOARD_HIDE[i], (w, 0))
        pygame.display.flip()
        m_b = 'xxxx1xxx1xxxxxxxxx1xxxxxxx'
        block_check(m_t, m_b, ln)
        clock.tick(5)

def board_down(m_t, Xsp, ln):
    print(Xsp, 'HI')
    w = Xsp * 217.5
    for i in range(2, 0, -1):
        window.blit(BOARD_HIDE[i], (w, 202))
        pygame.display.flip()
        m_b = 'xxxx1xxx1xxxxxxxxx1xxxxxxx'
        block_check(m_t, m_b, ln)
        clock.tick(5)
    for i in range(0, 3):
        window.blit(BOARD_HIDE[i], (w, 202))
        pygame.display.flip()
        m_b = 'xxxx1xxx1xxxxxxxxx1xxxxxxx'
        block_check(m_t, m_b, ln)
        clock.tick(5)

def anim_enemy(m_t, m_b, ln, Xsp, X):
    global FIGHT
    if 'r' in m_b:
        ind = m_b.index('r')
        w = (Xsp+1) * 217.5
        if m_b[ind+1]=='1':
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

def finish_game():
    if OVER:
        window.blit(game_over, (300, 120))
    elif WIN:
        window.blit(win, (300, 120))
        window.blit(text_surf8, (860, 253))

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
        flag_start = False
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
        anim_enemy(map_three0, map_bust0, ln, Xsp, X)
        if FIGHT:
            if PLAYER1 and int(text_heart)>0:
                text_heart = str(int(text_heart)-1)
                text_surf2 = font.render(text_heart, True, (0, 0, 0))
                FIGHT = False
            elif PLAYER2 and int(text_heart2) > 0:
                text_heart2 = str(int(text_heart2)-1)
                text_surf4 = font.render(text_heart2, True, (0, 0, 0))
                FIGHT = False
        if text_heart=='0' and text_heart2=='0':
            level_0 = False
            OVER = True
            finish_game()
        flag_levels = False # движение игрока
        if Xsp==3 and right and ln<26:
            right = False
            ln+=1
            Xsp-=1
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

            if pressed[0] and Q2:
                app_fight(map_three0, Xsp, ln)
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    PLAYER1 = True
                    PLAYER2 = False
                if event.key == pygame.K_2:
                    PLAYER1 = False
                    PLAYER2 = True
                if event.key == pygame.K_d:
                    if X==24:
                        WIN = True
                        if text_money == '0':
                            text_money = '100'
                        elif str(text_money)[0] == 1:
                            text_money = str(int(text_money) * 5)
                        else:
                            text_money = str(int(text_money) * 10)
                        text_surf8 = font.render(text_money, True, (0, 0, 0))
                        finish_game()
                        level_0 = False
                    if X<24:
                        right = True
                        if Q1:
                            board_right(map_three0, Xsp, ln)
                        else:
                            Q2 = False
                            right_move(map_three0, Xsp, ln)
                        if map_bust0[X+1]=='1':
                            X+=1
                            ln += 1
                            if Q1:
                                board_right(map_three0, Xsp, ln)
                            else:
                                Q2 = False
                                right_move(map_three0, Xsp, ln)
                            map_bust0 = map_bust0[:X - 1] + 'x1r' + map_bust0[X + 2:]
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
                            board_left(map_three0, Xsp, ln)
                        else:
                            Q2 = False
                            left_move(map_three0, Xsp, ln)
                        if map_bust0[X-1]=='1':
                            X-=1
                            ln -= 1
                            if Q1:
                                board_left(map_three0, Xsp, ln)
                            else:
                                Q2 = False
                                left_move(map_three0, Xsp, ln)
                            map_bust0 = map_bust0[:X - 1] + 'l1x' + map_bust0[X + 2:]
                            X -= 1
                            Xsp -= 1
                        else:
                            X -= 1
                            Xsp-=1
                            map_bust0 = map_bust0[:X] + 'lx' + map_bust0[X + 2:]
                    else:
                        left = False

                if event.key == pygame.K_s and Q1 and map_three0[2][X]=='3':
                    board_down(map_three0, Xsp, ln)

                if event.key == pygame.K_w and Q1 and map_three0[0][X]=='0':
                    board_high(map_three0, Xsp, ln)

                if event.key == pygame.K_q:
                    if PLAYER1:
                        Q1 = True
                        app_board(map_three0, Xsp, ln)
                    if PLAYER2:
                        Q2 = True
                        app_sword(map_three0, Xsp, ln)
                    map_bust0 = map_bust0[:X] + 'rx' + map_bust0[X + 2:]

                if event.key == pygame.K_x:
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
        window.blit(levels, (0, 0))

    if fl_error: # ошибка ввода
        window.blit(error, (935, 33))

    for element in pygame.event.get():
        pos = pygame.mouse.get_pos()
        if element.type == pygame.QUIT:
            flag = False
            pygame.quit()
            exit()

        elif element.type == pygame.MOUSEBUTTONDOWN:
            if 300 <= pos[0] <= 1063 and 120 <= pos[1] <= 517 and (WIN == True or OVER):
                flag_levels = True

            if 73 <= pos[0] <= 185 and 69 <= pos[1] <= 174 and flag_levels and (not WIN or not OVER):
                level_0 = True

            if 254 <= pos[0] <= 365 and 97 <= pos[1] <= 203 and flag_levels and (not WIN or not OVER):
                level_1 = True

            if 448 <= pos[0] <= 557 and 70 <= pos[1] <= 178 and flag_levels and (not WIN or not OVER):
                level_2 = True

            if 626 <= pos[0] <= 735 and 137 <= pos[1] <= 243 and flag_levels and (not WIN or not OVER):
                level_3 = True

            if 138 <= pos[0] <= 246 and 277 <= pos[1] <= 384 and flag_levels and (not WIN or not OVER):
                level_4 = True

            if 419 <= pos[0] <= 530 and 241 <= pos[1] <= 345 and flag_levels and (not WIN or not OVER):
                level_5 = True

            if 634 <= pos[0] <= 744 and 321 <= pos[1] <= 427 and flag_levels and (not WIN or not OVER):
                level_6 = True

            if 84 <= pos[0] <= 193 and 466 <= pos[1] <= 574 and flag_levels and (not WIN or not OVER):
                level_7 = True

            if 321 <= pos[0] <= 432 and 400 <= pos[1] <= 509 and flag_levels and (not WIN or not OVER):
                level_8 = True

            if 519 <= pos[0] <= 631 and 478 <= pos[1] <= 588 and flag_levels and (not WIN or not OVER):
                level_9 = True

            if 0 <= pos[0] <= 56 and 235 <= pos[1] <= 390 and flag_levels: # переход на данные игрока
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
                t = []
                heart = []
                boost = []
                heart2 = []
                boost2 = []
                up = []
                up2 = []
                mon = []
                for row in records:
                    t.append(row[0])
                    heart.append(row[1])
                    boost.append(row[2])
                    heart2.append(row[3])
                    boost2.append(row[4])
                    up.append(row[5])
                    up2.append(row[6])
                    mon.append(row[7])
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
