import sqlite3
import json
import os
from datetime import datetime
from typing import List, Optional, Dict, Any
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import DATABASE_PATH


class Database:
    """Gestion SQLite pour les sauvegardes de parties."""

    def __init__(self):
        self.db_path = DATABASE_PATH
        self._ensure_db_directory()
        self._create_table()

    def _ensure_db_directory(self):
        """Crée le répertoire de la base de données si nécessaire."""
        db_dir = os.path.dirname(self.db_path)
        if db_dir and not os.path.exists(db_dir):
            os.makedirs(db_dir)

    def _get_connection(self) -> sqlite3.Connection:
        """Retourne une connexion à la base de données."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _create_table(self):
        """Crée la table saves si elle n'existe pas."""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS saves (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                snake_body TEXT NOT NULL,
                snake_direction TEXT NOT NULL,
                food_position TEXT NOT NULL,
                score INTEGER NOT NULL,
                level INTEGER NOT NULL,
                snake_color TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        conn.close()

    def save_game(self, name: str, snake_data: dict, food_data: dict,
                  game_state_data: dict) -> int:
        """Sauvegarde une partie et retourne l'ID."""
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO saves (name, snake_body, snake_direction, food_position,
                             score, level, snake_color, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            name,
            json.dumps(snake_data['body']),
            snake_data['direction'],
            json.dumps(food_data['position']),
            game_state_data['score'],
            game_state_data['level'],
            snake_data['color'],
            datetime.now().isoformat(),
            datetime.now().isoformat()
        ))

        save_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return save_id

    def load_game(self, save_id: int) -> Optional[Dict[str, Any]]:
        """Charge une partie par son ID."""
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM saves WHERE id = ?', (save_id,))
        row = cursor.fetchone()
        conn.close()

        if row is None:
            return None

        return {
            'id': row['id'],
            'name': row['name'],
            'snake': {
                'body': json.loads(row['snake_body']),
                'direction': row['snake_direction'],
                'color': row['snake_color'],
            },
            'food': {
                'position': json.loads(row['food_position']),
            },
            'game_state': {
                'score': row['score'],
                'level': row['level'],
            },
            'created_at': row['created_at'],
            'updated_at': row['updated_at'],
        }

    def get_all_saves(self) -> List[Dict[str, Any]]:
        """Retourne la liste de toutes les sauvegardes."""
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            SELECT id, name, score, level, created_at
            FROM saves
            ORDER BY created_at DESC
        ''')
        rows = cursor.fetchall()
        conn.close()

        return [
            {
                'id': row['id'],
                'name': row['name'],
                'score': row['score'],
                'level': row['level'],
                'created_at': row['created_at'],
            }
            for row in rows
        ]

    def delete_save(self, save_id: int) -> bool:
        """Supprime une sauvegarde par son ID."""
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute('DELETE FROM saves WHERE id = ?', (save_id,))
        deleted = cursor.rowcount > 0

        conn.commit()
        conn.close()
        return deleted

    def update_save(self, save_id: int, snake_data: dict, food_data: dict,
                   game_state_data: dict) -> bool:
        """Met à jour une sauvegarde existante."""
        conn = self._get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            UPDATE saves
            SET snake_body = ?, snake_direction = ?, food_position = ?,
                score = ?, level = ?, snake_color = ?, updated_at = ?
            WHERE id = ?
        ''', (
            json.dumps(snake_data['body']),
            snake_data['direction'],
            json.dumps(food_data['position']),
            game_state_data['score'],
            game_state_data['level'],
            snake_data['color'],
            datetime.now().isoformat(),
            save_id
        ))

        updated = cursor.rowcount > 0
        conn.commit()
        conn.close()
        return updated
