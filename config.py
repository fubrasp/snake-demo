# Configuration globale du jeu Snake

# Dimensions de la fenêtre
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 800
CELL_SIZE = 20
GRID_WIDTH = WINDOW_WIDTH // CELL_SIZE  # 40 cases
GRID_HEIGHT = WINDOW_HEIGHT // CELL_SIZE  # 40 cases

# Couleurs (RGB)
COLORS = {
    'BLACK': (0, 0, 0),
    'WHITE': (255, 255, 255),
    'GRAY': (128, 128, 128),
    'DARK_GRAY': (64, 64, 64),
    'GREEN': (0, 200, 0),
    'BLUE': (0, 100, 255),
    'RED': (255, 50, 50),
    'YELLOW': (255, 255, 0),
    'PURPLE': (150, 0, 200),
    'ORANGE': (255, 150, 0),
    'FOOD_RED': (255, 0, 0),
}

# Couleurs disponibles pour le snake
SNAKE_COLORS = {
    'Vert': '#00C800',
    'Bleu': '#0064FF',
    'Rouge': '#FF3232',
    'Jaune': '#FFFF00',
    'Violet': '#9600C8',
    'Orange': '#FF9600',
}

# Niveaux: (niveau, vitesse FPS, score requis)
LEVELS = {
    1: {'fps': 8, 'score_required': 0},
    2: {'fps': 10, 'score_required': 50},
    3: {'fps': 12, 'score_required': 100},
    4: {'fps': 14, 'score_required': 150},
    5: {'fps': 16, 'score_required': 200},
    6: {'fps': 18, 'score_required': 300},
    7: {'fps': 20, 'score_required': 400},
    8: {'fps': 22, 'score_required': 500},
    9: {'fps': 24, 'score_required': 650},
    10: {'fps': 26, 'score_required': 800},
}

# Points par nourriture
FOOD_POINTS = 10

# Direction initiale
INITIAL_DIRECTION = 'RIGHT'

# Position initiale du snake (centre de la grille)
INITIAL_SNAKE_POS = (GRID_WIDTH // 2, GRID_HEIGHT // 2)

# Longueur initiale du snake
INITIAL_SNAKE_LENGTH = 3

# Couleur par défaut du snake
DEFAULT_SNAKE_COLOR = '#00C800'

# Base de données
DATABASE_PATH = 'snake_game/database/saves.db'

# Directions
DIRECTIONS = {
    'UP': (0, -1),
    'DOWN': (0, 1),
    'LEFT': (-1, 0),
    'RIGHT': (1, 0),
}

# Directions opposées (pour empêcher le demi-tour)
OPPOSITE_DIRECTIONS = {
    'UP': 'DOWN',
    'DOWN': 'UP',
    'LEFT': 'RIGHT',
    'RIGHT': 'LEFT',
}
