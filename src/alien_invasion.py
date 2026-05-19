import sys
import pygame

class AlienInvasion:
    """Classe principal para gerenciamento do jogo e seus comportamentos."""

    def __init__(self):
        """Construtor de classe que inicializa o jogo e cria os recursos básicos do jogo."""
        pygame.init()
    
        self.screen = pygame.display.set_mode((1200, 800))
        pygame.display.set_caption("Alien Invasion")
    
    def run_game(self):
        """Criando um laco de repeticao para a tela sempre ficar visivel até que 
        o usuario decida fechar a janela."""
        while True:
            # Observando eventos de teclado e mouse.
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit() # encerra o jogo.
            
            # Tornando visivel a tela desenhada recentemente.
            pygame.display.flip()

if __name__ == '__main__':
    # Fazendo uma instancia da classe.
    alien_invasion = AlienInvasion()
    # Após instanciar um objeto, ele pode realizar a chamada de seus comportamentos.
    # Nesse momento, ele vamos chamar o run_game.
    alien_invasion.run_game() 