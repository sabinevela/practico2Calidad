import copy
from abc import ABC, abstractmethod

class Document(ABC):
    def __init__(self, title, content):
        self.title = title
        self.content = content

    def clone(self):
        return copy.deepcopy(self)
    
    def __str__(self):
        return f"Documento: {self.title} Contenido: {self.content}"

class Article(Document):
    def __init__(self, title, content, author):
        super().__init__(title, content)
        self.author = author

    def __str__(self):
        return f"Artículo: {self.title} Autor: {self.author} Contenido: {self.content}"

class Spreadsheet(Document):
    def __init__(self, title, content, rows, columns):
        super().__init__(title, content)
        self.rows = rows
        self.columns = columns

    def __str__(self):
        return f"Hoja de Cálculo: {self.title} Filas: {self.rows} Columnas: {self.columns} Contenido: {self.content}"


article_prototype = Article("Mi Primer Artículo", "Este es el contenido del artículo.", "Juan Pérez")
spreadsheet_prototype = Spreadsheet("Mi Hoja de Cálculo", "Datos iniciales", 10, 5)

article1 = article_prototype.clone()
article1.title = "Artículo Clonado"
article1.author = "Ana Gómez"
article1.content = "Contenido del artículo clonado."

print(article_prototype)
print(article1)
