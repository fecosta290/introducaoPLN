"""
Desenvolva um programa que efetue uma análise estatística dos dados de um documento de texto. 
A entrada do seu programa deve ser um documento em formato.txt, 
a saída deve ser um gráfico de pizza que mostre os percentuais de palavras 
de acordo com suas classes gramaticais (i.e., artigos, substantivos, etc.). 
Faça a geração desses gráficos considerando pelo menos duas categorias distintas de documentos
(e.g., obra literária infantil, texto técnico, notícia jornalística, etc.)
"""

import spacy
import matplotlib.pyplot as plt
from collections import Counter

# Carregar modelo da língua portuguesa
# Rode no terminal antes de executar a 1ª vez: python -m spacy download pt_core_news_sm
nlp = spacy.load("pt_core_news_sm")

# Dicionário de mapeamento POS -> Nome completo
mapa_classes = {
    "NOUN": "Substantivo",
    "PROPN": "Substantivo próprio",
    "VERB": "Verbo",
    "AUX": "Verbo auxiliar",
    "ADJ": "Adjetivo",
    "ADV": "Advérbio",
    "PRON": "Pronome",
    "DET": "Artigo/Determinante",
    "ADP": "Preposição",
    "CCONJ": "Conjunção coordenativa",
    "SCONJ": "Conjunção subordinativa",
    "NUM": "Numeral",
    "INTJ": "Interjeição",
    "PUNCT": "Pontuação",
    "SYM": "Símbolo",
    "X": "Outro"
}

def analisar_documento(caminho_txt, titulo_grafico):
    # Ler o arquivo
    with open(caminho_txt, "r", encoding="utf-8") as f:
        texto = f.read()

    # Processar com Spacy
    doc = nlp(texto)

    # Contar classes gramaticais (POS tags)
    classes = [token.pos_ for token in doc if token.is_alpha]
    contagem = Counter(classes)

    # Converter para porcentagem
    total = sum(contagem.values())
    porcentagens = {mapa_classes.get(k, k): (v / total) * 100 for k, v in contagem.items()}

    # Exibir estatísticas
    print(f"\n📊 Estatísticas de '{titulo_grafico}':")
    for classe, perc in porcentagens.items():
        print(f"{classe}: {perc:.2f}%")

    # Gráfico de pizza
    plt.figure(figsize=(7, 7))
    plt.pie(
        porcentagens.values(),
        labels=porcentagens.keys(),
        autopct="%1.1f%%",
        startangle=140
    )
    plt.title(f"Distribuição gramatical - {titulo_grafico}")
    plt.show()


# Exemplos: dois documentos distintos
analisar_documento("literario.txt", "Obra Literária Infantil")
analisar_documento("tecnico.txt", "Texto Técnico")
