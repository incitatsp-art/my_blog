# Импортируем стандартные модули для работы с JSON и путями к файлам
import json
from pathlib import Path
from datetime import datetime

# Вычисляем точный абсолютный путь к папке, в которой лежит этот скрипт
BASE_DIR = Path(__file__).resolve().parent


# Класс-шаблон, описывающий одну статью (пост) в блоге
class Post:
    # Конструктор: сохраняет номер, заголовок и текст и дату при создании нового поста
    def __init__(self, post_id, title, content, created_at=None):
        self.id = post_id
        self.title = title
        self.content = content
        self.created_at = created_at or datetime.now().strftime("%d.%m.%Y %H:%M")

    # Превращает объект поста в обычный словарь Python для записи в JSON-файл
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content
        }


# Класс-менеджер: отвечает за хранение, поиск, добавление и сохранение всех постов
class BlogManager:
    # Конструктор: склеивает базовую папку проекта и путь к файлу в объект Path
    def __init__(self, filepath="data/posts.json"):
        self.filepath = BASE_DIR / filepath

    # Загружает все посты из файла и превращает их в список объектов Post
    # Если файла нет или он поврежден — безопасно возвращает пустой список
    def get_all_posts(self):
        if not self.filepath.exists():
            return []
        try:
            with open(self.filepath, "r", encoding="utf-8") as file:
                data = json.load(file)
                return [Post(item["id"], item["title"], item["content"],item.get("created_at", "")) for item in data]
        except json.JSONDecodeError:
            return []

    # Ищет один конкретный пост по его номеру (ID); если не находит — возвращает None
    def get_post_by_id(self, post_id):
        posts = self.get_all_posts()
        for post in posts:
            if post.id == post_id:
                return post
        return None

    # Создает новый пост с очередным порядковым номером, добавляет в список и сохраняет
    def add_post(self, title, content):
        posts = self.get_all_posts()
        new_id = max([p.id for p in posts], default=0) + 1
        new_post = Post(new_id, title, content)
        posts.append(new_post)
        self._save_posts(posts)

    # Служебный метод: при необходимости создает папку и перезаписывает JSON-файл
    def _save_posts(self, posts):
        self.filepath.parent.mkdir(parents=True, exist_ok=True)
        with open(self.filepath, "w", encoding="utf-8") as file:
            json.dump([p.to_dict() for p in posts], file, ensure_ascii=False, indent=4)


