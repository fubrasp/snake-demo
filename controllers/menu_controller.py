import pygame
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import SNAKE_COLORS, DEFAULT_SNAKE_COLOR
from models.database import Database
from views.menu_view import MenuView
from views.options_view import OptionsView


class MenuController:
    """Contrôleur des menus: navigation entre les écrans."""

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.menu_view = MenuView(screen)
        self.options_view = OptionsView(screen)
        self.database = Database()

        # État du menu
        self.current_menu = 'main'  # main, load, delete, options
        self.selected_index = 0
        self.snake_color = DEFAULT_SNAKE_COLOR

        # Liste des sauvegardes (mise à jour à chaque changement de menu)
        self.saves = []

        # Mode confirmation pour suppression
        self.confirm_delete = False

    def _refresh_saves(self):
        """Met à jour la liste des sauvegardes."""
        self.saves = self.database.get_all_saves()

    def handle_input(self) -> dict:
        """
        Gère les inputs clavier.
        Retourne un dict avec l'action à effectuer:
        - {'action': 'continue'}
        - {'action': 'quit'}
        - {'action': 'new_game', 'color': str}
        - {'action': 'load_game', 'save_data': dict}
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return {'action': 'quit'}

            if event.type == pygame.KEYDOWN:
                if self.current_menu == 'main':
                    return self._handle_main_menu(event)
                elif self.current_menu == 'load':
                    return self._handle_load_menu(event)
                elif self.current_menu == 'delete':
                    return self._handle_delete_menu(event)
                elif self.current_menu == 'options':
                    return self._handle_options_menu(event)

        return {'action': 'continue'}

    def _handle_main_menu(self, event) -> dict:
        """Gère les inputs du menu principal."""
        menu_options = ['new_game', 'load', 'delete', 'options', 'quit']

        if event.key == pygame.K_UP:
            self.selected_index = (self.selected_index - 1) % len(menu_options)
        elif event.key == pygame.K_DOWN:
            self.selected_index = (self.selected_index + 1) % len(menu_options)
        elif event.key == pygame.K_RETURN:
            selected = menu_options[self.selected_index]

            if selected == 'new_game':
                return {'action': 'new_game', 'color': self.snake_color}
            elif selected == 'load':
                self._refresh_saves()
                self.current_menu = 'load'
                self.selected_index = 0
            elif selected == 'delete':
                self._refresh_saves()
                self.current_menu = 'delete'
                self.selected_index = 0
                self.confirm_delete = False
            elif selected == 'options':
                self.current_menu = 'options'
                # Trouver l'index de la couleur actuelle
                color_names = list(SNAKE_COLORS.keys())
                for i, name in enumerate(color_names):
                    if SNAKE_COLORS[name] == self.snake_color:
                        self.selected_index = i
                        break
                else:
                    self.selected_index = 0
            elif selected == 'quit':
                return {'action': 'quit'}

        return {'action': 'continue'}

    def _handle_load_menu(self, event) -> dict:
        """Gère les inputs du menu de chargement."""
        if event.key == pygame.K_ESCAPE:
            self.current_menu = 'main'
            self.selected_index = 1  # Retour sur "Charger Partie"
        elif event.key == pygame.K_UP and self.saves:
            self.selected_index = (self.selected_index - 1) % len(self.saves)
        elif event.key == pygame.K_DOWN and self.saves:
            self.selected_index = (self.selected_index + 1) % len(self.saves)
        elif event.key == pygame.K_RETURN and self.saves:
            save_id = self.saves[self.selected_index]['id']
            save_data = self.database.load_game(save_id)
            if save_data:
                return {'action': 'load_game', 'save_data': save_data}

        return {'action': 'continue'}

    def _handle_delete_menu(self, event) -> dict:
        """Gère les inputs du menu de suppression."""
        if self.confirm_delete:
            # Mode confirmation
            if event.key == pygame.K_o:  # Oui
                if self.saves:
                    save_id = self.saves[self.selected_index]['id']
                    self.database.delete_save(save_id)
                    self._refresh_saves()
                    if self.selected_index >= len(self.saves):
                        self.selected_index = max(0, len(self.saves) - 1)
                self.confirm_delete = False
            elif event.key == pygame.K_n or event.key == pygame.K_ESCAPE:  # Non
                self.confirm_delete = False
        else:
            # Navigation normale
            if event.key == pygame.K_ESCAPE:
                self.current_menu = 'main'
                self.selected_index = 2  # Retour sur "Supprimer Partie"
            elif event.key == pygame.K_UP and self.saves:
                self.selected_index = (self.selected_index - 1) % len(self.saves)
            elif event.key == pygame.K_DOWN and self.saves:
                self.selected_index = (self.selected_index + 1) % len(self.saves)
            elif event.key == pygame.K_RETURN and self.saves:
                self.confirm_delete = True

        return {'action': 'continue'}

    def _handle_options_menu(self, event) -> dict:
        """Gère les inputs du menu options."""
        color_names = list(SNAKE_COLORS.keys())

        if event.key == pygame.K_ESCAPE:
            self.current_menu = 'main'
            self.selected_index = 3  # Retour sur "Options"
        elif event.key == pygame.K_UP:
            self.selected_index = (self.selected_index - 1) % len(color_names)
        elif event.key == pygame.K_DOWN:
            self.selected_index = (self.selected_index + 1) % len(color_names)
        elif event.key == pygame.K_RETURN:
            # Sélectionner la couleur
            self.snake_color = SNAKE_COLORS[color_names[self.selected_index]]

        return {'action': 'continue'}

    def render(self):
        """Effectue le rendu du menu actuel."""
        if self.current_menu == 'main':
            self.menu_view.draw_main_menu(self.selected_index)
        elif self.current_menu == 'load':
            self.menu_view.draw_load_menu(self.saves, self.selected_index)
        elif self.current_menu == 'delete':
            self.menu_view.draw_delete_menu(
                self.saves, self.selected_index, self.confirm_delete
            )
        elif self.current_menu == 'options':
            self.options_view.draw_options_menu(self.selected_index, self.snake_color)

        pygame.display.flip()

    def run_frame(self) -> dict:
        """
        Exécute une frame du menu.
        Retourne un dict avec l'action à effectuer.
        """
        result = self.handle_input()
        self.render()
        return result

    def reset_to_main(self):
        """Remet le menu à l'état initial."""
        self.current_menu = 'main'
        self.selected_index = 0
        self.confirm_delete = False
