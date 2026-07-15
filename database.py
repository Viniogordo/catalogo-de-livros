"""Gerenciador de banco de dados SQLite para o catálogo de livros."""

import sqlite3
import os
from datetime import datetime

DB_PATH = "catalogo_livros.db"

def inicializar_banco():
    """
    Cria o banco de dados e as tabelas se não existirem.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS livros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            isbn TEXT UNIQUE NOT NULL,
            titulo TEXT NOT NULL,
            autor TEXT NOT NULL,
            autores_completo TEXT,
            tradutores TEXT,
            editora TEXT,
            ano_publicacao TEXT,
            paginas INTEGER,
            descricao TEXT,
            genero_universal TEXT,
            genero_categorizado TEXT,
            categorias TEXT,
            imagem TEXT,
            data_adicao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    conn.close()

def adicionar_livro(isbn, titulo, autor, autores_completo, tradutores, editora, 
                   ano_publicacao, paginas, descricao, genero_universal, 
                   genero_categorizado, categorias, imagem):
    """
    Adiciona um livro ao banco de dados.
    Retorna True se adicionado com sucesso, False se ISBN já existe.
    """
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO livros (
                isbn, titulo, autor, autores_completo, tradutores, editora,
                ano_publicacao, paginas, descricao, genero_universal,
                genero_categorizado, categorias, imagem
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            isbn, titulo, autor, ",".join(autores_completo) if isinstance(autores_completo, list) else autores_completo,
            tradutores, editora, ano_publicacao, paginas, descricao,
            genero_universal, genero_categorizado,
            ",".join(categorias) if isinstance(categorias, list) else categorias,
            imagem
        ))
        
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        return False

def obter_livro_por_isbn(isbn):
    """
    Obtém um livro do banco de dados pelo ISBN.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT * FROM livros WHERE isbn = ?
    """, (isbn,))
    
    livro = cursor.fetchone()
    conn.close()
    
    return dict(livro) if livro else None

def obter_todos_livros():
    """
    Obtém todos os livros do banco de dados.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT * FROM livros ORDER BY data_adicao DESC
    """)
    
    livros = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return livros

def deletar_livro(isbn):
    """
    Deleta um livro do banco de dados pelo ISBN.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        DELETE FROM livros WHERE isbn = ?
    """, (isbn,))
    
    conn.commit()
    conn.close()

def contar_livros():
    """
    Retorna o número total de livros no catálogo.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM livros")
    count = cursor.fetchone()[0]
    conn.close()
    
    return count
