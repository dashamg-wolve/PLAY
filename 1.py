import pygame
import sqlite3

pygame.init()
window = pygame.display.set_mode((1300, 650))
window_design = pygame.image.load('вход.png')
window_design2 = pygame.image.load('основное.png')

error = pygame.image.load('ошибка.png')
text = ""
clock = pygame.time.Clock()
font = pygame.font.Font(None, 50)
input_active = False
input_active2 = False
fl_error = False

flag = True
flag_start = True
flag_finish = False
flag_play1 = False
level = ''
fl_level1 = False
fl_level2 = False
fl_level3 = False
fl_level4 = False
fl_level5 = False
fl_level6 = False
k = 0
x, y = 0, 0
xp, yp = 455, 0

while flag:
    if flag_start:
        window.blit(window_design, (0, 0))
    if flag_finish:
        window.blit(window_design2, (0, 0))
        text_surf = font.render(text, True, (255, 255, 255))
        window.blit(text_surf, (157, 91))
        text_surf1 = font.render(level, True, (0, 0, 0))
        window.blit(text_surf1, (70, 60))
        if fl_level1:
            window.blit(level1, (0, 0))
        if fl_level2:
            window.blit(level2, (0, 0))
        if fl_level3:
            window.blit(level3, (0, 0))
        if fl_level4:
            window.blit(level4, (0, 0))
        if fl_level5:
            window.blit(level5, (0, 0))
        if fl_level6:
            window.blit(level6, (0, 0))

    if flag_play1:
        while k != 10:
            for i in range(len(mapp_r)):
                k += 1
                for j in range(19):
                    if mapp_r[i][j] == '0' and mapp[i][j] == '0':
                        window.fill((0, 0, 0))
                        window.blit(block2, (x, y))
                    elif mapp_r[i][j] == '0' and mapp[i][j] == '1':
                        window.fill((0, 0, 0))
                        window.blit(block, (x, y))
                    x += 65
                x = 0
                y += 65
        window.blit(play_down, (xp, yp))


    if fl_error:
        window.blit(error, (935, 33))
    for element in pygame.event.get():
        pos = pygame.mouse.get_pos()

        if 343 <= pos[0] <= 464 and 417 <= pos[1] <= 607 and flag_finish:
            fl_level1 = True
            fl_level2 = False
            fl_level3 = False
            fl_level4 = False
            fl_level5 = False
            fl_level6 = False
        if 432 <= pos[0] <= 477 and 269 <= pos[1] <= 361 and flag_finish:
            fl_level1 = False
            fl_level2 = True
            fl_level3 = False
            fl_level4 = False
            fl_level5 = False
            fl_level6 = False
        if 490 <= pos[0] <= 556 and 276 <= pos[1] <= 477 and flag_finish:
            fl_level1 = False
            fl_level2 = False
            fl_level3 = True
            fl_level4 = False
            fl_level5 = False
            fl_level6 = False
        if 514 <= pos[0] <= 577 and 414 <= pos[1] <= 541 and flag_finish:
            fl_level1 = False
            fl_level2 = False
            fl_level3 = False
            fl_level4 = True
            fl_level5 = False
            fl_level6 = False
        if 581 <= pos[0] <= 682 and 171 <= pos[1] <= 404 and flag_finish:
            fl_level1 = False
            fl_level2 = False
            fl_level3 = False
            fl_level4 = False
            fl_level5 = True
            fl_level6 = False
        if 269 <= pos[0] <= 375 and 141 <= pos[1] <= 377 and flag_finish:
            fl_level1 = False
            fl_level2 = False
            fl_level3 = False
            fl_level4 = False
            fl_level5 = False
            fl_level6 = True

        if element.type == pygame.QUIT:
            flag = False
            pygame.quit()
            exit()

        elif element.type == pygame.MOUSEBUTTONDOWN:
            pos1 = element.pos
            text = ""
            if 957 <= pos1[0] <= 1236  and 206 <= pos1[1] <= 227 and flag_start:
                text = ""
                input_active2 = False
                input_active = True

            if 957 <= pos1[0] <= 1236  and 400 <= pos1[1] <= 427 and flag_start:
                text = ""
                input_active = False
                input_active2 = True

            if 343 <= pos1[0] <= 464 and 417 <= pos1[1] <= 607 and flag_finish:
                fl_level1 = False
                flag_finish = False
                flag_start = False
            if 432 <= pos1[0] <= 477 and 269 <= pos1[1] <= 361 and flag_finish:
                fl_level2 = False
                flag_finish = False
                flag_start = False
            if 490 <= pos1[0] <= 556 and 276 <= pos1[1] <= 477 and flag_finish:
                fl_level3 = False
                flag_finish = False
                flag_start = False
            if 514 <= pos1[0] <= 577 and 414 <= pos1[1] <= 541 and flag_finish:
                fl_level4 = False
                flag_finish = False
                flag_start = False
            if 581 <= pos1[0] <= 682 and 171 <= pos1[1] <= 404 and flag_finish:
                fl_level5 = False
                flag_play1 = True
                flag_finish = False
                flag_start = False
            if 269 <= pos1[0] <= 375 and 141 <= pos1[1] <= 377 and flag_finish:
                fl_level6 = False
                flag_finish = False
                flag_start = False


        elif element.type == pygame.KEYDOWN and input_active:
            if element.key == pygame.K_RETURN:
                fl_error = False
                connection = sqlite3.connect('BD')
                cursor = connection.cursor()

                sqlite_select_query = """SELECT * from players"""
                cursor.execute(sqlite_select_query)
                records = cursor.fetchall()
                if len(records) == 0:
                    sqlite_insert_with_param = """INSERT INTO players
                                                                      (id, level, opat, level_game)
                                                                      VALUES
                                                                      (?, ?, ?, ?);"""
                    data_tuple = (text, 1, 0, 1)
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
                                                  (id, level, opat, level_game)
                                                  VALUES
                                                  (?, ?, ?, ?);"""
                        data_tuple = (text, 1, 0, 1)
                        level = '1'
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

        elif element.type == pygame.KEYDOWN and input_active2:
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
    if input_active:
        text_surf = font.render(text, True, (75, 0, 130))
        window.blit(text_surf, (957, 198))
    if input_active2:
        text_surf = font.render(text, True, (75, 0, 130))
        window.blit(text_surf, (957, 399))
    pygame.display.flip()
