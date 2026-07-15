"""Mapeador de gêneros para categorização de livros."""

GENEROS_DISPONIVEIS = [
    "Acadêmico",
    "Arquitetura e Design",
    "Arte, Cinema e Fotografia",
    "Artesanato, Casa e Estilo de Vida",
    "Autoajuda",
    "Biografia e Histórias Reais",
    "Histórias em Quadrinhos, Mangás e Graphic Novels",
    "Família e Criação",
    "Esporte",
    "Direito, Política e Ciências Sociais",
    "Enciclopédia, Dicionário e Linguística",
    "Escolar",
    "Esoterismo",
    "Filosofia e Psicologia",
    "Gastronomia",
    "História",
    "Humor e Entretenimento",
    "Infantil",
    "Informática e Tecnologia",
    "Engenharia",
    "Juvenil",
    "Literatura e Ficção",
    "Moda e Design",
    "Música",
    "Negócios, Finanças e Economia",
    "Religião e Espiritualidade",
    "Saúde e Bem-Estar",
    "Viagem e Turismo"
]

MAPEAMENTO_GENEROS = {
    # Termos relacionados a cada gênero
    "Acadêmico": ["academic", "research", "study", "thesis", "scholarly"],
    "Arquitetura e Design": ["architecture", "design", "interior", "building"],
    "Arte, Cinema e Fotografia": ["art", "cinema", "photography", "film", "visual"],
    "Artesanato, Casa e Estilo de Vida": ["craft", "diy", "home", "lifestyle", "decoration"],
    "Autoajuda": ["self-help", "personal development", "motivation", "wellness"],
    "Biografia e Histórias Reais": ["biography", "memoir", "autobiography", "true story"],
    "Histórias em Quadrinhos, Mangás e Graphic Novels": ["comic", "manga", "graphic novel", "cartoon"],
    "Família e Criação": ["parenting", "family", "children", "child care", "education"],
    "Esporte": ["sports", "football", "basketball", "tennis", "fitness"],
    "Direito, Política e Ciências Sociais": ["law", "politics", "social", "government"],
    "Enciclopédia, Dicionário e Linguística": ["dictionary", "encyclopedia", "language", "linguistics"],
    "Escolar": ["school", "educational", "textbook", "learning"],
    "Esoterismo": ["esoteric", "occult", "mystical", "supernatural"],
    "Filosofia e Psicologia": ["philosophy", "psychology", "mind", "consciousness"],
    "Gastronomia": ["cooking", "recipe", "food", "cuisine", "chef"],
    "História": ["history", "historical", "ancient", "medieval", "war"],
    "Humor e Entretenimento": ["humor", "comedy", "funny", "joke", "entertaining"],
    "Infantil": ["children", "kids", "juvenile", "baby", "picture book"],
    "Informática e Tecnologia": ["computer", "technology", "software", "programming", "digital"],
    "Engenharia": ["engineering", "mechanical", "electrical", "civil", "technical"],
    "Juvenil": ["young adult", "teen", "adolescent", "youth"],
    "Literatura e Ficção": ["fiction", "novel", "literature", "story", "narrative"],
    "Moda e Design": ["fashion", "style", "clothes", "design", "beauty"],
    "Música": ["music", "song", "band", "artist", "audio"],
    "Negócios, Finanças e Economia": ["business", "finance", "economy", "investment", "management"],
    "Religião e Espiritualidade": ["religion", "spiritual", "faith", "sacred", "theology"],
    "Saúde e Bem-Estar": ["health", "medical", "wellness", "medicine", "diet"],
    "Viagem e Turismo": ["travel", "tourism", "adventure", "journey", "destination"]
}

def mapear_genero(descricao, categorias):
    """
    Mapeia um livro para o gênero correto baseado em descrição e categorias.
    Retorna um dicionário com o gênero universal e categorizado.
    """
    texto = (descricao + " " + " ".join(categorias)).lower()
    
    pontuacao = {genero: 0 for genero in GENEROS_DISPONIVEIS}
    
    for genero, palavras_chave in MAPEAMENTO_GENEROS.items():
        for palavra in palavras_chave:
            if palavra in texto:
                pontuacao[genero] += 1
    
    melhor_genero = max(pontuacao, key=pontuacao.get) if max(pontuacao.values()) > 0 else "Literatura e Ficção"
    
    # Gênero universal (baseado na categoria Google Books se disponível)
    genero_universal = extrair_genero_universal(categorias)
    
    return {
        "genero_universal": genero_universal,
        "genero_categorizado": melhor_genero
    }

def extrair_genero_universal(categorias):
    """
    Extrai um gênero universal da lista de categorias do Google Books.
    """
    if not categorias:
        return "Geral"
    
    # Pega a primeira categoria como gênero universal
    categoria = categorias[0].split("/")[0].strip()
    return categoria if categoria else "Geral"
