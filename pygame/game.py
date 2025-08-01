# Pygame — это библиотека Python для разработки игр и мультимедийных приложений.
# Она предоставляет инструменты для работы с графикой, звуком,
# обработкой событий и многого другого.



# Что можно сделать с помощью Pygame?
#   1.  Создание игр: Простых 2D-игр, например, платформеров, головоломок или стрелялок.
#   2.  Работа с графикой: Отрисовка изображений, создание анимации.
#   3.  Звук и музыка: Воспроизведение звуковых эффектов и музыки.
#   4.  Обработка событий: Реакция на действия пользователя, такие как нажатие клавиш или движения мыши.


# игра "угадай цвет "

# import pygame 
# import sys 
# import random

# pygame.init()

# widht, height = 600 , 600 
# screen = pygame.display.set_mode((widht , height))
# pygame.display.set_caption("угадай цвет")


# COLORS = {
#      "RED": (255, 0 ,0),
#      "GREEN": (0, 255, 0),
#      "BLUE": (0, 0, 255),
#      "YELLOW": (255, 255, 0),
#      "CYAN": (0, 255, 255),
#      "MAGENTA": (255, 0, 255),
#      "WHITE": (255, 255, 255),
#      "BLACK": (0, 0, 0),
#      "TEAL": (0, 128, 128 ),
#      "PURLE": (128, 0, 128),
#       "SILVERS":(192, 192, 192),
#       "TEAL":(0, 128, 128),
#        "AQUA":(0, 255, 255),
#        "GRAY":	(128, 128, 128),
#     }

# color_keys = list(COLORS.keys())
# current_color = random.choice(color_keys)  # Случайный начальный цвет

# # Основной игровой цикл
# while True: # бесконечный цикл
#     for event in pygame.event.get(): # Обработка событий
#         if event.type == pygame.QUIT:  # Закрытие окна
#             pygame.quit()  # Выход из Pygame
#             sys.exit()  # Выход из программы

#         if event.type == pygame.KEYDOWN:  # Проверка нажатия клавиши
#             # Изменение цвета фона при нажатии любой клавиши
#             if event.key == pygame.K_r:  # Если нажата 'R'
#                 current_color = "RED"
#             elif event.key == pygame.K_g:  # Если нажата 'G'
#                 current_color = "GREEN"
#             elif event.key == pygame.K_b:  # Если нажата 'B'
#                 current_color = "BLUE"
#             elif event.key == pygame.K_y:  # Если нажата 'Y'
#                 current_color = "YELLOW"
#             elif event.key == pygame.K_c:  # Если нажата 'C'
#                 current_color = "CYAN"
#             elif event.key == pygame.K_m:  # Если нажата 'M'
#                 current_color = "MAGENTA"
#             elif event.key == pygame.K_w:  # Если нажата 'W'
#                 current_color = "WHITE"
#             elif event.key == pygame.K_k:  # Если нажата 'K'
#                 current_color = "BLACK"
#             elif event.key == pygame.K_z:
#                 current_color = "TEAL" 
#             elif event.key == pygame.K_p: 
#                 current_color = "PURPLE"
#             elif event.key == pygame.K_g: 
#                 current_color = "GRAY"
#             elif event.key == pygame.K_s: 
#                 current_color = "SILVER"
#             elif event.key == pygame.K_a: 
#                 current_color = "AQUA"
#             elif event.key == pygame.K_t: 
#                 current_color = "TEAL"
            
            
#     # Заливка экрана текущим цветом
# screen.fill(COLORS[current_color])

#     # Обновление экрана
# pygame.display.flip()           
            
import pygame
import sys
import random
import pyttsx3
import threading

# Инициализация
pygame.init()
pygame.mixer.init()

width, height = 600, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Guess the Color")

# Цвета (только английские названия)
COLORS = {
    "RED": (255, 0, 0),
    "GREEN": (0, 255, 0),
    "BLUE": (0, 0, 255),
    "YELLOW": (255, 255, 0),
    "CYAN": (0, 255, 255),
    "MAGENTA": (255, 0, 255),
    "WHITE": (255, 255, 255),
    "BLACK": (0, 0, 0),
    "TEAL": (0, 128, 128),
    "PURPLE": (128, 0, 128),
    "AQUE": (0, 255, 255),
    "netflix": (128, 128, 128),
    "chuy": (128, 0, 0),
    "krysa": (51, 51, 153)
}


def speak_color(color_name):
    threading.Thread(target=_speak, args=(color_name,), daemon=True).start()

def _speak(color_name):
    engine = pyttsx3.init()
    engine.setProperty('rate', 140)
    engine.say(color_name)
    engine.runAndWait()


color_keys = list(COLORS.keys())
current_color = random.choice(color_keys)
speak_color(current_color)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                current_color = "RED"
            elif event.key == pygame.K_g:
                current_color = "GREEN"
            elif event.key == pygame.K_b:
                current_color = "BLUE"
            elif event.key == pygame.K_y:
                current_color = "YELLOW"
            elif event.key == pygame.K_c:
                current_color = "CYAN"
            elif event.key == pygame.K_m:
                current_color = "MAGENTA"
            elif event.key == pygame.K_w:
                current_color = "WHITE"
            elif event.key == pygame.K_k:
                current_color = "BLACK"
            elif event.key == pygame.K_z:
                current_color = "TEAL"
            elif event.key == pygame.K_p:
                current_color = "PURPLE"
            elif event.key == pygame.K_a:
                current_color = "AQUE"
            elif event.key == pygame.K_n:
                current_color = "netflix"
            elif event.key == pygame.K_c:
                current_color = "chuy"
            elif event.key == pygame.K_k:
                current_color = "krysa"

            speak_color(current_color)

 
    screen.fill(COLORS[current_color])
    pygame.display.flip()