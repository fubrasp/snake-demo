import pygame
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import (
    WINDOW_WIDTH, WINDOW_HEIGHT, CELL_SIZE, COLORS,
    GRID_WIDTH, GRID_HEIGHT
)


class GameView:
    """Vue du jeu: rendu de la grille, snake, nourriture et HUD."""

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 28)

    def _hex_to_rgb(self, hex_color: str) -> tuple:
        """Convertit une couleur hex en RGB."""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

    def draw_grid(self):
        """Dessine la grille de fond."""
        self.screen.fill(COLORS['BLACK'])
        for x in range(0, WINDOW_WIDTH, CELL_SIZE):
            pygame.draw.line(self.screen, COLORS['DARK_GRAY'],
                           (x, 0), (x, WINDOW_HEIGHT))
        for y in range(0, WINDOW_HEIGHT, CELL_SIZE):
            pygame.draw.line(self.screen, COLORS['DARK_GRAY'],
                           (0, y), (WINDOW_WIDTH, y))

    def draw_snake(self, snake):
        """Dessine le snake."""
        color = self._hex_to_rgb(snake.color)
        for i, segment in enumerate(snake.body):
            x, y = segment
            rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE,
                             CELL_SIZE, CELL_SIZE)
            # Tête plus claire
            if i == 0:
                head_color = tuple(min(c + 50, 255) for c in color)
                pygame.draw.rect(self.screen, head_color, rect)
                pygame.draw.rect(self.screen, COLORS['WHITE'], rect, 2)
            else:
                pygame.draw.rect(self.screen, color, rect)
                pygame.draw.rect(self.screen, COLORS['DARK_GRAY'], rect, 1)

    def draw_food(self, food):
        """Dessine la nourriture."""
        x, y = food.position
        center = (x * CELL_SIZE + CELL_SIZE // 2,
                 y * CELL_SIZE + CELL_SIZE // 2)
        pygame.draw.circle(self.screen, COLORS['FOOD_RED'],
                          center, CELL_SIZE // 2 - 2)
        pygame.draw.circle(self.screen, COLORS['WHITE'],
                          center, CELL_SIZE // 2 - 2, 2)

    def draw_hud(self, score: int, level: int):
        """Dessine le HUD (score et niveau)."""
        # Fond semi-transparent pour le HUD
        hud_surface = pygame.Surface((WINDOW_WIDTH, 40))
        hud_surface.set_alpha(180)
        hud_surface.fill(COLORS['BLACK'])
        self.screen.blit(hud_surface, (0, 0))

        # Score
        score_text = self.font.render(f"Score: {score}", True, COLORS['WHITE'])
        self.screen.blit(score_text, (10, 8))

        # Niveau
        level_text = self.font.render(f"Niveau: {level}", True, COLORS['WHITE'])
        level_rect = level_text.get_rect(right=WINDOW_WIDTH - 10, top=8)
        self.screen.blit(level_text, level_rect)

    def draw_pause_menu(self):
        """Dessine le menu pause."""
        # Overlay semi-transparent
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(COLORS['BLACK'])
        self.screen.blit(overlay, (0, 0))

        # Titre
        title = self.font.render("PAUSE", True, COLORS['WHITE'])
        title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 200))
        self.screen.blit(title, title_rect)

        # Options
        options = ["[R] Reprendre", "[S] Sauvegarder", "[M] Menu principal"]
        for i, option in enumerate(options):
            text = self.small_font.render(option, True, COLORS['WHITE'])
            text_rect = text.get_rect(center=(WINDOW_WIDTH // 2, 300 + i * 50))
            self.screen.blit(text, text_rect)

    def draw_game_over(self, score: int, level: int):
        """Dessine l'écran de game over."""
        # Overlay semi-transparent
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(COLORS['BLACK'])
        self.screen.blit(overlay, (0, 0))

        # Titre
        title = self.font.render("GAME OVER", True, COLORS['RED'])
        title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 250))
        self.screen.blit(title, title_rect)

        # Score final
        score_text = self.font.render(f"Score final: {score}", True, COLORS['WHITE'])
        score_rect = score_text.get_rect(center=(WINDOW_WIDTH // 2, 320))
        self.screen.blit(score_text, score_rect)

        # Niveau atteint
        level_text = self.font.render(f"Niveau atteint: {level}", True, COLORS['WHITE'])
        level_rect = level_text.get_rect(center=(WINDOW_WIDTH // 2, 370))
        self.screen.blit(level_text, level_rect)

        # Instructions
        instruction = self.small_font.render(
            "Appuyez sur ENTREE pour revenir au menu",
            True, COLORS['GRAY']
        )
        instruction_rect = instruction.get_rect(center=(WINDOW_WIDTH // 2, 450))
        self.screen.blit(instruction, instruction_rect)

    def draw_save_confirmation(self, save_name: str):
        """Affiche une confirmation de sauvegarde."""
        # Overlay
        overlay = pygame.Surface((400, 100))
        overlay.fill(COLORS['DARK_GRAY'])
        pygame.draw.rect(overlay, COLORS['WHITE'], overlay.get_rect(), 2)

        # Texte
        text = self.small_font.render("Partie sauvegardée!", True, COLORS['GREEN'])
        name_text = self.small_font.render(save_name, True, COLORS['WHITE'])

        overlay.blit(text, (200 - text.get_width() // 2, 20))
        overlay.blit(name_text, (200 - name_text.get_width() // 2, 55))

        self.screen.blit(overlay, (WINDOW_WIDTH // 2 - 200, WINDOW_HEIGHT // 2 - 50))

    def render(self, snake, food, game_state):
        """Rendu complet d'une frame de jeu."""
        self.draw_grid()
        self.draw_snake(snake)
        self.draw_food(food)
        self.draw_hud(game_state.score, game_state.level)
