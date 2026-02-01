import pygame
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import WINDOW_WIDTH, WINDOW_HEIGHT, COLORS


class MenuView:
    """Vue des menus: menu principal, chargement et suppression."""

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.title_font = pygame.font.Font(None, 72)
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 28)

    def draw_main_menu(self, selected_index: int):
        """Dessine le menu principal."""
        self.screen.fill(COLORS['BLACK'])

        # Titre
        title = self.title_font.render("SNAKE", True, COLORS['GREEN'])
        title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 150))
        self.screen.blit(title, title_rect)

        # Options
        options = [
            "Nouvelle Partie",
            "Charger Partie",
            "Supprimer Partie",
            "Options",
            "Quitter"
        ]

        for i, option in enumerate(options):
            color = COLORS['YELLOW'] if i == selected_index else COLORS['WHITE']
            text = self.font.render(option, True, color)
            text_rect = text.get_rect(center=(WINDOW_WIDTH // 2, 300 + i * 60))

            # Indicateur de sélection
            if i == selected_index:
                indicator = self.font.render(">", True, COLORS['YELLOW'])
                self.screen.blit(indicator, (text_rect.left - 30, text_rect.top))

            self.screen.blit(text, text_rect)

        # Instructions
        instructions = self.small_font.render(
            "Utilisez les flèches et ENTREE pour sélectionner",
            True, COLORS['GRAY']
        )
        instructions_rect = instructions.get_rect(
            center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 50)
        )
        self.screen.blit(instructions, instructions_rect)

    def draw_load_menu(self, saves: list, selected_index: int):
        """Dessine le menu de chargement de partie."""
        self.screen.fill(COLORS['BLACK'])

        # Titre
        title = self.font.render("Charger une partie", True, COLORS['WHITE'])
        title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 80))
        self.screen.blit(title, title_rect)

        if not saves:
            no_save = self.font.render("Aucune sauvegarde", True, COLORS['GRAY'])
            no_save_rect = no_save.get_rect(center=(WINDOW_WIDTH // 2, 400))
            self.screen.blit(no_save, no_save_rect)
        else:
            # Liste des sauvegardes
            start_y = 150
            visible_saves = saves[:10]  # Afficher max 10 sauvegardes

            for i, save in enumerate(visible_saves):
                color = COLORS['YELLOW'] if i == selected_index else COLORS['WHITE']

                # Nom de la sauvegarde
                name_text = self.font.render(save['name'], True, color)
                self.screen.blit(name_text, (100, start_y + i * 55))

                # Score et niveau
                info_text = self.small_font.render(
                    f"Score: {save['score']} | Niveau: {save['level']}",
                    True, COLORS['GRAY'] if i != selected_index else COLORS['WHITE']
                )
                self.screen.blit(info_text, (100, start_y + i * 55 + 25))

                # Indicateur de sélection
                if i == selected_index:
                    indicator = self.font.render(">", True, COLORS['YELLOW'])
                    self.screen.blit(indicator, (70, start_y + i * 55))

        # Instructions
        instructions = self.small_font.render(
            "ENTREE: Charger | ECHAP: Retour",
            True, COLORS['GRAY']
        )
        instructions_rect = instructions.get_rect(
            center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 50)
        )
        self.screen.blit(instructions, instructions_rect)

    def draw_delete_menu(self, saves: list, selected_index: int, confirm_mode: bool):
        """Dessine le menu de suppression de partie."""
        self.screen.fill(COLORS['BLACK'])

        # Titre
        title = self.font.render("Supprimer une partie", True, COLORS['RED'])
        title_rect = title.get_rect(center=(WINDOW_WIDTH // 2, 80))
        self.screen.blit(title, title_rect)

        if not saves:
            no_save = self.font.render("Aucune sauvegarde", True, COLORS['GRAY'])
            no_save_rect = no_save.get_rect(center=(WINDOW_WIDTH // 2, 400))
            self.screen.blit(no_save, no_save_rect)
        else:
            # Liste des sauvegardes
            start_y = 150
            visible_saves = saves[:10]

            for i, save in enumerate(visible_saves):
                color = COLORS['RED'] if i == selected_index else COLORS['WHITE']

                # Nom de la sauvegarde
                name_text = self.font.render(save['name'], True, color)
                self.screen.blit(name_text, (100, start_y + i * 55))

                # Score et niveau
                info_text = self.small_font.render(
                    f"Score: {save['score']} | Niveau: {save['level']}",
                    True, COLORS['GRAY'] if i != selected_index else COLORS['WHITE']
                )
                self.screen.blit(info_text, (100, start_y + i * 55 + 25))

                # Indicateur de sélection
                if i == selected_index:
                    indicator = self.font.render(">", True, COLORS['RED'])
                    self.screen.blit(indicator, (70, start_y + i * 55))

        # Confirmation de suppression
        if confirm_mode and saves:
            overlay = pygame.Surface((500, 150))
            overlay.fill(COLORS['DARK_GRAY'])
            pygame.draw.rect(overlay, COLORS['RED'], overlay.get_rect(), 3)

            confirm_text = self.font.render(
                "Supprimer cette sauvegarde?",
                True, COLORS['WHITE']
            )
            overlay.blit(confirm_text, (250 - confirm_text.get_width() // 2, 30))

            yes_no = self.font.render(
                "[O] Oui    [N] Non",
                True, COLORS['YELLOW']
            )
            overlay.blit(yes_no, (250 - yes_no.get_width() // 2, 90))

            self.screen.blit(overlay, (WINDOW_WIDTH // 2 - 250, WINDOW_HEIGHT // 2 - 75))
        else:
            # Instructions normales
            instructions = self.small_font.render(
                "ENTREE: Supprimer | ECHAP: Retour",
                True, COLORS['GRAY']
            )
            instructions_rect = instructions.get_rect(
                center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 50)
            )
            self.screen.blit(instructions, instructions_rect)
