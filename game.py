import pygame
from constantes import *
from sprites import *

class Game:
    def __init__(self):
        #Crear Ventana
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Pacman")

        #Controlar Velocidad del juego
        self.clock = pygame.time.Clock()

        #Variable control de bucle del juego
        self.running = True
        self.game_state = INTRO

        #Cargar sonidos
        self.music = load_sound(SOUND_FILES["music"])
        self.waka_sound = load_sound(SOUND_FILES["waka"])

        #Ajustar Volumen
        self.set_music_volume(MUSIC_VOLUME)
        self.waka_sound.set_volume(SOUND_VOLUME)

    def set_music_volume(self, volume):
        if self.music:
            self.music.set_volume(volume)

        #Crear paredes, monedas y  el jugador
        self.walls = []
        self.coins = []
        self.player = None
        self.ghosts = []
        self.score = 0
        self.create_level()

        #Inicar musica de fondo
        self.music.play(-1)

       #Puntos en la pantalla
        self.font = pygame.font.Font(None, 36)
        
        #Fuente texto
        self.font = pygame.font.Font(None, 36)
        self.font_big = pygame.font.Font(None, 45)


    def show_intro_screen(self):
        "Ventana De inicio"
        title_text = self.font_big.render("PAC-MAN Y LAS AVENTURAS FANTASMALES", True, (YELLOW))
        start_text = self.font.render("Presiona espacio para comenzar", True, WHITE)
        controls_text = self.font.render("Usa las flechas de tú ordenador para Moverte", True, WHITE)

        title_rect = title_text.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/3))
        start_rect = start_text.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2))
        controls_rect = controls_text.get_rect(center=(SCREEN_WIDTH/2, 2*SCREEN_HEIGHT/3))

        self.screen.fill(BLACK)
        self.screen.blit(title_text, title_rect)
        self.screen.blit(start_text, start_rect)
        self.screen.blit(controls_text, controls_rect)


    def show_game_over_screen(self):
        "Ventana de Fin del juego"
        game_over_text = self.font_big.render("JUEGO TERMINADO...", True, RED)
        score_text = self.font_big.render(f"Puntaje Obtenido: {self.score}", True, WHITE)
        restart_text = self.font.render("Presiona ESPACIO para Jugar de Nuevo", True, WHITE)

        game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/3))
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2))
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH/2, 2*SCREEN_HEIGHT/3))

        self.screen.fill(BLACK)
        self.screen.blit(game_over_text, game_over_rect)
        self.screen.blit(score_text, score_rect)
        self.screen.blit(restart_text, restart_rect)

    
    def show_victory_screen(self):
        "Pantalla de Victoria"
        victory_text = self.font_big.render("¡VICTORIA!", True, YELLOW)
        score_text = self.font_big.render(f"Puntaje Obtenido: {self.score}", True, WHITE)
        restart_text = self.font.render("Presiona ESPACIO para jugar de nuevo", True, WHITE)

        victory_rect = victory_text.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/3))
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2))
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH/2, 2*SCREEN_HEIGHT/3))

        self.screen.fill(BLACK)
        self.screen.blit(victory_text, victory_rect)
        self.screen.blit(score_text, score_rect)
        self.screen.blit(restart_text, restart_rect)



    def create_level(self):
        """Crear nivel a base del diseño de LEVEL"""
        for row_index, row in enumerate(LEVEL):
            for col_index, cell in enumerate(row):
                if cell == "1":
                    self.walls.append(Wall(col_index, row_index))
                elif cell == "0":
                    self.coins.append(Coin(col_index, row_index))
                elif cell == "P":
                    self.player = Player(col_index, row_index)
                elif cell == "R":
                    self.ghosts.append(Ghost(col_index, row_index, "red"))
                elif cell == "B":
                    self.ghosts.append(Ghost(col_index, row_index, "blue"))
                elif cell == "O":
                    self.ghosts.append(Ghost(col_index, row_index, "orange"))
                elif cell == "G":
                    self.ghosts.append(Ghost(col_index, row_index, "green"))

    def handle_events(self):
        """Manejar eventos de pygame"""
        for event in pygame.event.get():
            #si el usuario cierra la ventana
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if self.game_state == "intro":
                        self.game_state = "playing"
                    elif self.game_state in ["game_over", "victory"]:
                        self.create_level()
                        self.game_state = "playing"
                        self.waka_sound.stop()


    def update(self):
        """Actualizar el estado del juego"""
        if self.game_state in ["game_over", "victory"]:
            self.waka_sound.stop()
        if self.game_state == PLAYING:
            self.player.update(self.walls)
            self.music.stop()

            #Manejar sonido de movimiento
            if self.player.is_moving and not self.player.was_moving:
                self.waka_sound.play(-1) #Reproducir tipo loop
            elif not self.player.is_moving and self.player.was_moving:
                self.waka_sound.stop()

            for ghost in self.ghosts:
                ghost.move(self.walls)

            #Actualizar fantasmas
            for ghost in self.ghosts:
                if self.player.rect.colliderect(ghost.rect):
                    self.game_state = GAME_OVER
                    self.coins = []
                    self.ghosts = []
        

        #Actualizar monedas y choques
        for coin in self.coins[:]:   
            coin.update()
            if self.player.rect.colliderect(coin.rect):
                self.coins.remove(coin)
                self.score += POINTS_PER_COIN
                if len(self.coins) == 0:
                    self.game_state = "victory"


    def draw(self):
        """Dibujar en la pantalla"""
        #Ventana color negro
        self.screen.fill(BLACK)
        if self.game_state == INTRO:
            self.show_intro_screen()
        elif self.game_state == GAME_OVER:
            self.show_game_over_screen()
        elif self.game_state == VICTORY:
            self.show_victory_screen()
        elif self.game_state == PLAYING:
        
        #Dibujar Paredes
         for wall in self.walls:
                wall.draw(self.screen)

            #Dibujar Monedas
        for coin in self.coins:
            coin.draw(self.screen)

            #Dibujar fantasma y jugador 
        self.player.draw(self.screen)

        for ghost in self.ghosts:
            ghost.draw(self.screen)
                

        #Dibujar puntaje:
        score_text = self.font.render(f"Puntaje: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))

        #Actualizar Ventana
        pygame.display.flip()

    def run(self):
            """Bucle principal del juego"""
            while self.running:
                self.handle_events()   #Procesar eventos
                self.update()          #Actualizar estado
                self.draw()            #Dibujar
                self.clock.tick(60)    #FPS