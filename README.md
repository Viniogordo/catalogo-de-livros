# 📚 Catálogo de Livros por ISBN

Um sistema simples para catalogar livros através do ISBN com integração à **Google Books API**.

## ✨ Funcionalidades

- 🔍 Busca de livros por ISBN
- 📖 Exibição de informações completas:
  - Título
  - Autor(es)
  - Tradutor(es)
  - Editora
  - Ano de publicação
  - Quantidade de páginas
  - Gênero (Universal + Categorizado em 28 opções)
- 💾 Armazenamento em banco de dados SQLite
- 🎨 Interface web simples e intuitiva

## 🚀 Como usar

### 1. Instalação

```bash
git clone https://github.com/Viniogordo/catalogo-de-livros.git
cd catalogo-de-livros
pip install -r requirements.txt
```

### 2. Executar

```bash
python app.py
```

Acesse: `http://localhost:5000`

### 3. Buscar um livro

Digite um ISBN (10 ou 13 dígitos) e clique em "Buscar"

## 📋 Gêneros Disponíveis

1. Acadêmico
2. Arquitetura e Design
3. Arte, Cinema e Fotografia
4. Artesanato, Casa e Estilo de Vida
5. Autoajuda
6. Biografia e Histórias Reais
7. Histórias em Quadrinhos, Mangás e Graphic Novels
8. Família e Criação
9. Esporte
10. Direito, Política e Ciências Sociais
11. Enciclopédia, Dicionário e Linguística
12. Escolar
13. Esoterismo
14. Filosofia e Psicologia
15. Gastronomia
16. História
17. Humor e Entretenimento
18. Infantil
19. Informática e Tecnologia
20. Engenharia
21. Juvenil
22. Literatura e Ficção
23. Moda e Design
24. Música
25. Negócios, Finanças e Economia
26. Religião e Espiritualidade
27. Saúde e Bem-Estar
28. Viagem e Turismo

## 🛠️ Tecnologias

- Python 3.8+
- Flask
- SQLite
- Google Books API
- HTML/CSS

## 📝 Estrutura do Projeto

```
catalogo-de-livros/
├── app.py              # Aplicação principal
├── database.py         # Gerenciador de banco de dados
├── api_handler.py      # Integração com Google Books API
├── genre_mapper.py     # Mapeamento de gêneros
├── requirements.txt    # Dependências
├── templates/
│   ├── index.html      # Página principal
│   ├── livro.html      # Página de detalhes do livro
│   └── catalogo.html   # Catálogo de livros
└── static/
    └── style.css       # Estilos CSS
```
