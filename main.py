import pygame 
import sys
from game import Game

def main():
    try:
        #Iniciar pygame
        pygame.init()

        #Inicar sonidos
        pygame.mixer.init()

        #crear y correr juego
        game = Game()
        game.run()
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
    finally:
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    main() 