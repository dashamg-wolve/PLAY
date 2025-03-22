import pygame
import sqlite3
import time

flag_time = True
pygame.init()
window = pygame.display.set_mode((1300, 650))
window_design = pygame.image.load('вход.png') # вход и регистрация
window_design2 = pygame.image.load('основное.png') # данные игрока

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

while flag:
    if flag_start: # вход и регистрация
        window.blit(window_design, (0, 0))
    if flag_finish: # данные игрока
        flag_start = False
        if flag_time: # промежуток времени для моргания
            start = time.time()
            flag_time = False
        window.blit(window_design2, (0, 0))
        text_surf = font.render(text, True, (0, 0, 0)) # имя игрока
        window.blit(text_surf, (60, 65))
        elapsed = time.time()
        if elapsed-start>3:
            for i in range(0, 8):
                window.blit(BLINK[i], (0, 0))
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
            pos1 = element.pos
            text = ""
            if 1053 <= pos[0] <= 1300 and 450 <= pos[1] <= 650 and flag_finish: # переход на карту
                flag_play = True
                flag_finish = False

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
