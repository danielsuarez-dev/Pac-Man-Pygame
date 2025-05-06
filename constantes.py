import pygame
import os

#Configuración de la ventana
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 530

#Configuración Monedas
COIN_SIZE = 16       #Tamaño modenas
COIN_ANIMATION_SPEED = 200  #Velocidad animación monedas
COIN_FRAMES = 8      #Frames de animacion
POINTS_PER_COIN = 10  #Puntos ganados por moneda

#Configuración Sonidos
MUSIC_VOLUME = 0.5     #Volumen musica de fondo
SOUND_VOLUME = 0.3     #Volumen efectos de sonido

#Configuración del jugador
PLAYER_SIZE = 25          #Tamaño cuadro que representa a pacman
PLAYER_SPEED = 5          #Velocidad de movimiento
ANIMATION_SPEED = 100     #Milisegundos entre frames de animación
ANIMATION_FRAMES = 8      #Total de frames de la imagen

#Configuracion Fantasmas
GHOST_SIZE = 30              #Tamaño cuadro fantasma
GHOST_ANIMATION_FRAMES = 8   #Frames de animacion de fantasma
GHOST_ANIMATION_SPEED = 150  #Velocidad animacion fantsma

#Velocidades fantasmas
GHOST_SPEEDS ={
    "red" : 3,         #El mas rapido, persigue directamente
    "blue" : 2,        # Velocidad media, movimiento irregular
    "orange" : 2,      # Velocidad media, movimiento circular
    "green" : 1,       #El mas lento, movimiento predecible
}

#Tiempo cambio de dirección de los fantasmas
GHOST_DIRECTION_TIMES = {
    "red" : 2000,         #Cambio dirección cada 2 segundos
    "blue" : 3000,        #Cambio dirección cada 3 segundos
    "orange" : 4000,      #Cambio dirección cada 4 segundos
    "green" : 5000,       #Cambio dirección cada 5 segundos
}

#Carga imagenes fantasmas
GHOST_SPRITES = {
    "red" : "redGhost.png",         
    "blue" : "blueGhost.png",        
    "orange" : "orangeGhost.png",      
    "green" : "greenGhost.png",  
}


#Configuracion laberinto
TILE_SIZE = 32              #Tamaño de cada celda del laberinto
WALL_COLOR = (33, 33, 255)  #Color paredes

#Configuracion choques
COLLISION_TOLERANCE = 4  #Pixeles de choque
SLIDE_SPEED = 2          #Velocidad de deslizar entre paredes

#Estados de juego
PLAYING = "playing"
GAME_OVER = "game_over"
INTRO = "intro"
VICTORY = "victory"

#DIRECCIONES
RIGHT = 0
LEFT = 1
UP = 2
DOWN = 3

LEVEL = [
    "1111111111111111111111111",
    "1P00000000111110000G00001",
    "1011011010000010110110101",
    "1011011010111010110110101",
    "10000O0000000000000000001",
    "1011010111111110110100101",
    "1000010000111100010000001",
    "1111011011111011011011111",
    "1111011000000000011011111",
    "1111011011111011011011111",
    "1000000000111000000000001",
    "1011011010111010110110101",
    "10010R001000001000B010001",
    "1101101110111011011011011",
    "1000000000000000000000001",
    "1111111111111111111111111",
    "1111111111111111111111111",
]

#Colores
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0) #Color de pacman
RED = (255, 0, 0)


#Nombre archivos sonidos
SOUND_FILES = {
    "music" : "pacman-music.mp3",
    "waka" : "pacman-waka-waka.mp3"
}

#Función cargar imagen
def load_image(name):
    """Cargar una imagen desde la carpeta assets"""
    return pygame.image.load(os.path.join('assets', 'images', name)).convert_alpha()

#Funcion Cargar sonidos
def load_sound(name):
    "Cargar un sonido desde la carpeta assets/music"
    return pygame.mixer.Sound(os.path.join("assets", "music", name))