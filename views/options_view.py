import pygame
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import WINDOW_WIDTH, WINDOW_HEIGHT, COLORS, SNAKE_COLORS


class OptionsView:
    """Vue des options: sélection de la couleur du snake."""

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.title_font = pygame.font.Font(None, 48)
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 28)

    def _hex_to_rgb(self, hex_color: str) -> tuple:
        """Convertit une couleur hex en RGB."""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

    def draw_options_menu(self, selected_index: int, current_color: str):
        """Dessine le menu des options."""
        self.screen.fill(COLORS['BLACK'])

        # Titre
        title = self.title_font.render("Options", True, COLORS['WHITE'])
        title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 80))
        self.screen.blit(title, title_rect)

        # Sous-titre
        subtitle = self.font.render("Couleur du serpent", True, COLORS['GRAY'])
        subtitle_rect = subtitle.get_rect(center=(WINDOW_WIDTH // 2, 140))
        self.screen.blit(subtitle, subtitle_rect)

        # Couleurs disponibles
        color_names = list(SNAKE_COLORS.keys())
        start_y = 200
        box_size = 40

        for i, color_name in enumerate(color_names):
            hex_color = SNAKE_COLORS[color_name]
            rgb_color = self._hex_to_rgb(hex_color)

            # Position
            y = start_y + i * 70

            # Carré de couleur
            color_rect = pygame.Rect(200, y, box_size, box_size)
            pygame.draw.rect(self.screen, rgb_color, color_rect)

            # Bordure de sélection
            if i == selected_index:
                pygame.draw.rect(self.screen, COLORS['WHITE'], color_rect, 3)
            else:
                pygame.draw.rect(self.screen, COLORS['GRAY'], color_rect, 1)

            # Nom de la couleur
            text_color = COLORS['YELLOW'] if i == selected_index else COLORS['WHITE']
            name_text = self.font.render(color_name, True, text_color)
            self.screen.blit(name_text, (260, y + 5))

            # Indicateur de couleur actuelle
            if hex_color == current_color:
                current_indicator = self.small_font.render("(actuel)", True, COLORS['GREEN'])
                self.screen.blit(current_indicator, (400, y + 8))

            # Indicateur de sélection
            if i == selected_index:
                indicator = self.font.render(">", True, COLORS['YELLOW'])
                self.screen.blit(indicator, (170, y + 5))

        # Aperçu du snake
        preview_y = start_y + len(color_names) * 70 + 30
        preview_text = self.font.render("Aperçu:", True, COLORS['WHITE'])
        self.screen.blit(preview_text, (200, preview_y))

        # Dessiner un mini snake avec la couleur sélectionnée
        selected_hex = SNAKE_COLORS[color_names[selected_index]]
        selected_rgb = self._hex_to_rgb(selected_hex)
        preview_start_x = 320
        for i in range(5):
            segment_rect = pygame.Rect(
                preview_start_x + i * 25, preview_y - 5,
                20, 20
            )
            # Tête plus claire
            if i == 0:
                head_color = tuple(min(c + 50, 255) for c in selected_rgb)
                pygame.draw.rect(self.screen, head_color, segment_rect)
                pygame.draw.rect(self.screen, COLORS['WHITE'], segment_rect, 2)
            else:
                pygame.draw.rect(self.screen, selected_rgb, segment_rect)
                pygame.draw.rect(self.screen, COLORS['DARK_GRAY'], segment_rect, 1)

        # Instructions
        instructions = self.small_font.render(
            "ENTREE: Sélectionner | ECHAP: Retour",
            True, COLORS['GRAY']
        )
        instructions_rect = instructions.get_rect(
            center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 50)
        )
        self.screen.blit(instructions, instructions_rect)
