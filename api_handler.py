"""Handler para integração com Google Books API."""

import requests
from urllib.parse import urljoin

BASE_URL = "https://www.googleapis.com/books/v1/volumes"

def validar_isbn(isbn):
    """
    Valida um ISBN (10 ou 13 dígitos).
    """
    isbn_limpo = isbn.replace("-", "").replace(" ", "")
    return isbn_limpo.isdigit() and len(isbn_limpo) in [10, 13]

def buscar_livro_por_isbn(isbn):
    """
    Busca informações de um livro na Google Books API pelo ISBN.
    Retorna um dicionário com as informações do livro ou None se não encontrado.
    """
    if not validar_isbn(isbn):
        return None
    
    try:
        url = f"{BASE_URL}?q=isbn:{isbn}"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        dados = response.json()
        
        if "items" not in dados or len(dados["items"]) == 0:
            return None
        
        livro_api = dados["items"][0]
        return processar_dados_livro(livro_api)
        
    except requests.RequestException:
        return None

def processar_dados_livro(livro_api):
    """
    Processa os dados recebidos da API do Google Books e estrutura
    as informações no formato esperado pelo sistema.
    """
    info = livro_api.get("volumeInfo", {})
    
    # Extrair informações básicas
    titulo = info.get("title", "Desconhecido")
    autores = info.get("authors", [])
    editora = info.get("publisher", "Desconhecida")
    ano_publicacao = info.get("publishedDate", "Desconhecido")[:4]  # Pega apenas o ano
    paginas = info.get("pageCount", "Desconhecido")
    descricao = info.get("description", "")
    categorias = info.get("categories", [])
    imagem = info.get("imageLinks", {}).get("thumbnail", "")
    
    # Processar autor(es)
    if len(autores) == 0:
        autor = "Desconhecido"
    elif len(autores) == 1:
        autor = autores[0]
    else:
        # Pega o primeiro como principal ou coloca "Diversos"
        autor = autores[0]
    
    # Tradutores (nem sempre disponível na API)
    tradutores = extrair_tradutores(info)
    
    return {
        "titulo": titulo,
        "autor": autor,
        "autores_completo": autores,
        "tradutores": tradutores,
        "editora": editora,
        "ano_publicacao": ano_publicacao,
        "paginas": paginas,
        "descricao": descricao,
        "categorias": categorias,
        "imagem": imagem
    }

def extrair_tradutores(info):
    """
    Tenta extrair informações de tradutores da descrição ou metadados.
    Nota: Google Books API não fornece isso diretamente.
    """
    # Função auxiliar - pode ser expandida para parsing de descrição
    return "Não disponível"
