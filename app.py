"""Aplicação principal do Catálogo de Livros por ISBN."""

from flask import Flask, render_template, request, jsonify, redirect, url_for
import database
import api_handler
import genre_mapper

app = Flask(__name__)

# Inicializar banco de dados
database.inicializar_banco()

@app.route("/")
def index():
    """Página inicial."""
    return render_template("index.html")

@app.route("/buscar", methods=["GET", "POST"])
def buscar():
    """Busca um livro por ISBN."""
    if request.method == "POST":
        isbn = request.form.get("isbn", "").strip()
        
        if not isbn:
            return render_template("index.html", erro="Por favor, digite um ISBN")
        
        # Verificar se já está no banco
        livro_bd = database.obter_livro_por_isbn(isbn)
        if livro_bd:
            return redirect(url_for("detalhes_livro", isbn=isbn))
        
        # Buscar na API
        livro_api = api_handler.buscar_livro_por_isbn(isbn)
        
        if not livro_api:
            return render_template("index.html", erro="Livro não encontrado. Verifique o ISBN.")
        
        # Mapear gênero
        generos = genre_mapper.mapear_genero(
            livro_api["descricao"],
            livro_api["categorias"]
        )
        
        # Adicionar ao banco de dados
        sucesso = database.adicionar_livro(
            isbn=isbn,
            titulo=livro_api["titulo"],
            autor=livro_api["autor"],
            autores_completo=livro_api["autores_completo"],
            tradutores=livro_api["tradutores"],
            editora=livro_api["editora"],
            ano_publicacao=livro_api["ano_publicacao"],
            paginas=livro_api["paginas"],
            descricao=livro_api["descricao"],
            genero_universal=generos["genero_universal"],
            genero_categorizado=generos["genero_categorizado"],
            categorias=livro_api["categorias"],
            imagem=livro_api["imagem"]
        )
        
        if sucesso:
            return redirect(url_for("detalhes_livro", isbn=isbn))
        else:
            return redirect(url_for("detalhes_livro", isbn=isbn))
    
    return render_template("index.html")

@app.route("/livro/<isbn>")
def detalhes_livro(isbn):
    """Exibe detalhes de um livro."""
    livro = database.obter_livro_por_isbn(isbn)
    
    if not livro:
        return render_template("index.html", erro="Livro não encontrado.")
    
    # Processar dados para exibição
    livro["autores_completo"] = livro["autores_completo"].split(",") if livro["autores_completo"] else []
    livro["categorias"] = livro["categorias"].split(",") if livro["categorias"] else []
    
    return render_template("livro.html", livro=livro)

@app.route("/catalogo")
def catalogo():
    """Exibe o catálogo de todos os livros."""
    livros = database.obter_todos_livros()
    total = database.contar_livros()
    
    return render_template("catalogo.html", livros=livros, total=total)

@app.route("/deletar/<isbn>", methods=["POST"])
def deletar_livro(isbn):
    """Deleta um livro do catálogo."""
    database.deletar_livro(isbn)
    return redirect(url_for("catalogo"))

@app.route("/api/livro/<isbn>")
def api_livro(isbn):
    """API para obter dados de um livro em JSON."""
    livro = database.obter_livro_por_isbn(isbn)
    
    if not livro:
        return jsonify({"erro": "Livro não encontrado"}), 404
    
    livro["autores_completo"] = livro["autores_completo"].split(",") if livro["autores_completo"] else []
    livro["categorias"] = livro["categorias"].split(",") if livro["categorias"] else []
    
    return jsonify(livro)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
