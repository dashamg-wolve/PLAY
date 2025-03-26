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
mainblock = pygame.image.load('оснблок.png')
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

def block_check():
    window.blit(block, (0, 0))
    window.blit(mainblock, (0, 202))
    window.blit(mainblock, (435, 202))
    window.blit(mainblock, (870, 202))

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
        elapsed = time.time()
        if elapsed-start>3 and player1:
            for i in range(0, 8):
                window.blit(BLINK[i], (0, 0))
                window.blit(text_surf, (60, 65))
                pygame.display.flip()
                clock.tick(17)
            flag_time=True
        elif elapsed-start>3 and player2:
            for i in range(0, 8):
                window.blit(BLINK2[i], (0, 0))
                window.blit(text_surf, (60, 65))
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
        flag_levels = False
        block_check()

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
            if 73 <= pos[0] <= 185 and 69 <= pos[1] <= 174 and flag_levels:
                level_0 = True

            if 254 <= pos[0] <= 365 and 97 <= pos[1] <= 203 and flag_levels:
                level_1 = True

            if 448 <= pos[0] <= 557 and 70 <= pos[1] <= 178 and flag_levels:
                level_2 = True

            if 626 <= pos[0] <= 735 and 137 <= pos[1] <= 243 and flag_levels:
                level_3 = True

            if 138 <= pos[0] <= 246 and 277 <= pos[1] <= 384 and flag_levels:
                level_4 = True

            if 419 <= pos[0] <= 530 and 241 <= pos[1] <= 345 and flag_levels:
                level_5 = True

            if 634 <= pos[0] <= 744 and 321 <= pos[1] <= 427 and flag_levels:
                level_6 = True

            if 84 <= pos[0] <= 193 and 466 <= pos[1] <= 574 and flag_levels:
                level_7 = True

            if 321 <= pos[0] <= 432 and 400 <= pos[1] <= 509 and flag_levels:
                level_8 = True

            if 519 <= pos[0] <= 631 and 478 <= pos[1] <= 588 and flag_levels:
                level_9 = True

            if 0 <= pos[0] <= 56 and 235 <= pos[1] <= 390 and flag_levels: # переход на данные игрока
                flag_finish = True
                flag_levels = False

            if 1053 <= pos[0] <= 1300 and 450 <= pos[1] <= 650 and flag_finish: # переход на карту
                flag_play = True
                flag_finish = False

            if (((270 <= pos[0] <= 325 and 294 <= pos[1] <= 348) or
                    (956 <= pos[0] <= 1022 and 294 <= pos[1] <= 348)) and flag_finish and player1):
                print(1)
                player2 = True
                player1 = False

            elif (((270 <= pos[0] <= 325 and 294 <= pos[1] <= 348) or
                    (956 <= pos[0] <= 1022 and 294 <= pos[1] <= 348)) and flag_finish and player2):
                print(2)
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
                                                                      (id, heart, boost)
                                                                      VALUES
                                                                      (?, ?, ?);"""
                    data_tuple = (text, 1, 1)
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
                                                  (id, heart, boost)
                                                  VALUES
                                                  (?, ?, ?);"""
                        data_tuple = (text, 1, 1)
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
                lev = []
                for row in records:
                    t.append(row[0])
                    lev.append(row[1])
                if text in t:
                    level = str(lev[t.index(text)])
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
