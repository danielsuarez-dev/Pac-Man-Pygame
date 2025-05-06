from constantes import *
import pygame
import random

class Wall:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE)

    def draw(self, screen):
        """Dibujar la pared en la pantalla"""
        pygame.draw.rect(screen, WALL_COLOR, self.rect)


class Coin:
    def __init__(self, x, y):
        #Posicion Moneda
        self.x = x * TILE_SIZE + TILE_SIZE // 2
        self.y = y * TILE_SIZE + TILE_SIZE // 2

        #Cargar imagen de la moneda
        self.sprite_sheet = load_image("BigCoin.png")

        #Cargar frames animación
        self.frames = []
        for i in range(COIN_FRAMES):
            frame = pygame.Surface((16, 16), pygame.SRCALPHA)
            frame.blit(self.sprite_sheet, (0, 0), (i * 16, 0, 16, 16))
            frame = pygame.transform.scale(frame,(COIN_SIZE, COIN_SIZE))
            self.frames.append(frame)

        #Variables Animación
        self.current_frame = 0
        self.animation_timer = pygame.time.get_ticks()

        #Rectangulo para choques
        self.rect = self.frames[0].get_rect(center=(self.x, self.y))

    def update(self):
        "Actualizar animación moneda"
        current_time = pygame.time.get_ticks()
        if current_time - self.animation_timer > COIN_ANIMATION_SPEED:
            self.current_frame = (self.current_frame + 1) % COIN_FRAMES
            self.animation_timer = current_time

    def draw(Self, screen):
        "Moneda en pantalla"
        screen.blit(Self.frames[Self.current_frame], Self.rect)

class Ghost:
    def __init__(self, x, y, ghost_type):
        #Posicion inicial del fantasma
        self.x = x * TILE_SIZE + TILE_SIZE // 2
        self.y = y * TILE_SIZE + TILE_SIZE // 2

        #Tipo de fantasma y sus caracteristicas
        self.ghost_type = ghost_type
        self.speed = GHOST_SPEEDS[ghost_type]
        self.direction_change_time = GHOST_DIRECTION_TIMES[ghost_type]


        #Cargar imagen fantasma
        self.sprite_sheet = load_image(GHOST_SPRITES[ghost_type])

        #Cargar frames de animación
        self.frames = []
        for i in range(GHOST_ANIMATION_FRAMES):
            frame = pygame.Surface((16, 16), pygame.SRCALPHA)
            frame.blit(self.sprite_sheet,(0, 0), (i * 16, 0, 16, 16))
            frame = pygame.transform.scale(frame, (GHOST_SIZE, GHOST_SIZE))
            self.frames.append(frame)

        #Variables Animación
        self.current_frame = 0
        self.animation_timer = pygame.time.get_ticks()
        self.direction_timer = pygame.time.get_ticks()

        #Variables Movimiento
        self.direction = random.randint(0, 3)
        self.animation_timer = pygame.time.get_ticks()
        self.rect = self.frames[0].get_rect(center=(self.x, self.y))

    def get_next_direction(self):
        "Determinar siguiente dirección de fantasma"
        if self.ghost_type == "red":
            #El fantasma rojo elije una dirección aleatoria
            return random.randint(0, 3)
        elif self.ghost_type == "blue":
            #El fantasma azul elije una dirección aleatoria
            if self.direction in [RIGHT, LEFT]:
                return random.choice([UP, DOWN])
            else:
                return random.choice([RIGHT, LEFT])
        elif self.ghost_type == "orange":
            #El fantasma naranja se mueve en sentido horario
            return (self.direction + 1) % 4
        else: #Verde
            #Fantasma verde se mueve en sentido antihorario
            return (self.direction -1) % 4


    def change_direction(self, walls):
        "Cambiar dirección del fantasma aleatoriamente"
        if self.ghost_type == "red":
            #El rojo prueba direcciones hasta que encuentre una valida
            directions = list(range(4))
            random.shuffle(directions)
            for new_dir in directions:
                if self.can_move_in_direction(new_dir, walls):
                    self.direction = new_dir
                    break
        else:
            #Los demas fantasmas siguen su patron especifico
            new_dir = self.get_next_direction()
            if self.can_move_in_direction(new_dir, walls):
                self.direction = new_dir
            else:
                #Si no pueden moverse en la direccion deseada, eligen una aleatoria
                self.direction = random.randint(0, 3)

        self.direction_timer = pygame.time.get_ticks()

    def can_move_in_direction(self, direction, walls):
        "Comprobar si el fanstasma puede moverse en una dirección"
        dx = dy = 0
        if direction == RIGHT:
            dx = self.speed
        elif direction == LEFT:
            dx = self.speed
        elif direction == UP:
            dy = -self.speed
        elif direction == DOWN:
            dy = self.speed

        test_rect = self.rect.copy()
        test_rect.x += dx
        test_rect.y += dy

        for wall in walls:
            if test_rect.colliderect(wall.rect):
                return False
            return True

    def move(self, walls):
        "Control de fantasmas y no chocar"
        #Cambiar dirección en cierto tiempo
        current_time = pygame.time.get_ticks()
        if current_time - self.direction_timer > self.direction_change_time:
            self.change_direction(walls)

        #Movimiento segun la dirección
        dx = dy = 0
        if self.direction == RIGHT:
            dx = self.speed
        elif self.direction == LEFT:
            dx = -self.speed
        elif self.direction == UP:
            dy = -self.speed
        elif self.direction == DOWN:
            dy = self.speed

        #Choque en nueva posición
        new_rect = self.rect.copy()
        new_rect.x += dx
        new_rect.y += dy

        #Si hay choque cambiar direccion
        can_move = True
        for wall in walls:
            if new_rect.colliderect(wall.rect):
                can_move = False
                self.change_direction(walls)
                break
            
        #Si no hay choque actualizar posicion
        if can_move:
            self.x += dx
            self.y += dy
            self.rect.center = (self.x, self.y)

    def update(self, walls):
        "Actualizar estado de fantasma"
        #Actualizar Animación
        current_time = pygame.time.get_ticks()
        if current_time - self.animation_timer > GHOST_ANIMATION_SPEED:
            self.current_frame = (self.current_frame +1) %GHOST_ANIMATION_FRAMES
            self.animation_timer = current_time

        #Actualizar Movimiento
        self.move(walls)

    def draw(self, screen):
        "Dibujar fantasma en pantalla"
        screen.blit(self.frames[self.current_frame], self.rect)



class Player:

    def __init__(self, x, y):
        #Posicion inicial del jugador (centro de la pantalla)
        self.x = x * TILE_SIZE + TILE_SIZE // 2
        self.y = y * TILE_SIZE + TILE_SIZE // 2

        #Cargar imagen pacman
        self.sprite_sheet = load_image('PacMan.png')

        #Cargar todos los frames de pacman
        self.animation_frames = []
        for i in range(ANIMATION_FRAMES):

            #Creación superficie del frame
            frame = pygame.Surface((16, 16), pygame.SRCALPHA)

            #Copiar fream de la imagen
            frame.blit(self.sprite_sheet, (i * -16, 0))  

            #Escalar frame al tamaño de pacman
            frame = pygame.transform.scale(frame,(PLAYER_SIZE, PLAYER_SIZE))
            self.animation_frames.append(frame)

        #Variables de animación
        self.current_frame = 0
        self.animation_timer = pygame.time.get_ticks()
        self.is_moving = False
        self.was_moving = False

        #Imagen actual pacman
        self.original_image = self.animation_frames[0]
        self.image = self.original_image

        #Crear rectangulo para colisiones y posicionamiento
        self.rect = self.image.get_rect(center=(self.x, self.y))

        #Direccion actual
        self.direction = RIGHT

        #Deltas
        self.dx = 0
        self.dy = 0


    def update_animation(self):
        """Actualizar frame de animación"""
        if not self.is_moving:
            self.current_frame = 0
            return
        
        current_time = pygame.time.get_ticks()
        if current_time - self.animation_timer > ANIMATION_SPEED:
            self.current_frame = (self.current_frame + 1) % ANIMATION_FRAMES
            self.animation_timer = current_time



    def update_image(self):
        """Actualizar imagen segun dirección y frame actual"""
        #Y obtenemos frame actual
        self.original_image = self.animation_frames[self.current_frame]

        #Actualizar dirección en base al movimiento horizontal
        if self.dx > 0:
            self.direction = RIGHT #Derecha
            self.image = self.original_image
        elif self.dx < 0:
            self.direction = LEFT #Izquierda
            self.image = pygame.transform.flip(self.original_image, True, False)

        elif self.dy < 0:
            self.direction = UP #Arriba
            self.image = pygame.transform.rotate(self.original_image, 90)

        elif self.dy > 0:
            self.direction = DOWN #Abajo
            self.image = pygame.transform.rotate(self.original_image, -90)



    def move(self, walls):
        """Mover el jugador según la entrada del usuario"""
        #Intentar movimiento en X
        if self.dx != 0:
           #Comprobar choque en X
            if not self.check_collision(walls, self.dx,0):
                self.x += self.dx
            else:
                #Intentar deslizarse verticalmente si hay colision
                if self.check_collision(walls, self.dx, -SLIDE_SPEED):
                    if not self.check_collision(walls, self.dx, SLIDE_SPEED):
                       self.y += SLIDE_SPEED
                else:
                    self.y -= SLIDE_SPEED
    


        #Intentar movimiento en Y
        if self.dy != 0:
            #Comprobar choque en y
            if not self.check_collision(walls, 0, self.dy):
               self.y += self.dy
            else:
                #Intentar deslizarse verticalmente si hay colision
                if self.check_collision(walls, -SLIDE_SPEED, self.dy):
                    if not self.check_collision(walls, SLIDE_SPEED, self.dy):
                       self.x += SLIDE_SPEED
                else:
                    self.x -= SLIDE_SPEED

        #Actualizar el rectangulo en la nueva dirección
        self.rect.center = (self.x, self.y)



         #Mantener jugador dentro de pantalla
        if self.x > SCREEN_WIDTH - PLAYER_SIZE:
            self.x = 0 
        elif self.x < 0:
            self.x = SCREEN_WIDTH - PLAYER_SIZE

        if self.y > SCREEN_HEIGHT - PLAYER_SIZE:
            self.y = 0
        elif self.y < 0:
            self.y = SCREEN_HEIGHT - PLAYER_SIZE

    def handle_input(self):
        """Control de entrada del usuario y al actualizar velocidad"""
        keys = pygame.key.get_pressed()

        #Reiniciar Velocidad
        self.dx = 0
        self.dy = 0

        #Actualizar velocidad y direccion basado en las teclas presionadas
        if keys[pygame.K_RIGHT]:
            self.dx = PLAYER_SPEED
            self.direction = RIGHT
        elif keys[pygame.K_LEFT]:
            self.dx = -PLAYER_SPEED
            self.direction = LEFT
        elif keys[pygame.K_UP]:
            self.dy = -PLAYER_SPEED
            self.direction = UP
        elif keys[pygame.K_DOWN]:
            self.dy = PLAYER_SPEED
            self.direction = DOWN

        #Actualizar estado movimiento
        self.is_moving = self.dx != 0 or self.dy != 0

    def check_collision(self, walls, dx=0, dy=0):
        "Comprobar si hay colisión en una posición"
        #Rectangulo de prueba a futuro
        future_rect = self.rect.copy()
        future_rect.x += dx
        future_rect.y += dy

        #Comprobar choque de paredes
        for wall in walls:
            if future_rect.colliderect(wall.rect):
                return True
        return False

    def update(self, walls):
        self.was_moving = self.is_moving
        self.handle_input()
        self.update_animation()
        self.update_image()
        self.move(walls)


    def draw(self, screen):
        """Dibujar el jugador en pantalla"""
        screen.blit(self.image, self.rect)
