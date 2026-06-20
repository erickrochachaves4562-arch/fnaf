"""
FNAF 1 - Five Nights at Freddy's
Jogo de sobrevivência estilo FNAF 1 criado em Python com Pygame
"""

from game import FNAFGame


def main():
    """Função principal para executar o jogo"""
    game = FNAFGame(screen_width=1280, screen_height=720)
    game.run()


if __name__ == "__main__":
    main()
