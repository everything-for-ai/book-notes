#!/usr/bin/env python3
"""
Book Notes Management
"""

import os
import json
from datetime import datetime


class BookNotes:
    def __init__(self, notes_file: str = "books.json"):
        self.notes_file = notes_file
        self.books = self.load_books()
    
    def load_books(self) -> Dict:
        if os.path.exists(self.notes_file):
            with open(self.notes_file) as f:
                return json.load(f)
        return {}
    
    def save_books(self):
        with open(self.notes_file, 'w') as f:
            json.dump(self.books, f, ensure_ascii=False, indent=2)
    
    def add_book(self, title: str, author: str, notes: str, rating: int = 0):
        book_id = len(self.books) + 1
        self.books[book_id] = {
            "title": title,
            "author": author,
            "notes": notes,
            "rating": rating,
            "added_at": datetime.now().isoformat()
        }
        self.save_books()
        return book_id
    
    def list_books(self) -> str:
        if not self.books:
            return "📚 还没有添加书籍笔记"
        
        lines = ["📚 我的读书笔记"]
        for bid, book in self.books.items():
            stars = "⭐" * book.get("rating", 0)
            lines.append(f"\n{bid}. {book['title']} - {book['author']}")
            lines.append(f"   {stars}")
            lines.append(f"   📝 {book['notes'][:100]}...")
        
        return "\n".join(lines)
    
    def run(self):
        print(self.list_books())
        return self.list_books()


if __name__ == "__main__":
    notes = BookNotes()
    notes.run()
