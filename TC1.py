"""
Exemplificar, seguindo as definições de frase, documento, corpus e corpora, cada um desses ele mentos considerando os seguintes contextos: 
(a) Revisões de produtos em sites de e-commerce, tais como mercado livre e amazon. (b) Solicitações enviadas à uma equipe de helpdesk.
 (c) Livros técnicos (d) Livros não técnicos (e.g. romances) (e) Logs de interações com um chatbot.
"""


exemplos = {
    "a) Revisões de produtos em sites de e-commerce": {
        "frase": "O produto chegou rápido e bem embalado.",
        "documento": [
            "O produto chegou rápido e bem embalado.",
            "A qualidade é excelente pelo preço."
        ],
        "corpus": [
            ["O produto chegou rápido e bem embalado.", "A qualidade é excelente pelo preço."],
            ["Não gostei do material, achei frágil.", "A entrega atrasou em 3 dias."]
        ]
    },
    "b) Solicitações enviadas à equipe de helpdesk": {
        "frase": "Não consigo acessar meu e-mail corporativo.",
        "documento": [
            "Não consigo acessar meu e-mail corporativo.",
            "Já reiniciei o computador e o problema continua."
        ],
        "corpus": [
            ["Não consigo acessar meu e-mail corporativo.", "Já reiniciei o computador e o problema continua."],
            ["Minha impressora não está conectando à rede.", "Preciso de suporte urgente."]
        ]
    },
    "c) Livros técnicos": {
        "frase": "A linguagem Python é interpretada e de tipagem dinâmica.",
        "documento": [
            "Capítulo 1: Introdução à Python.",
            "A linguagem Python é interpretada e de tipagem dinâmica."
        ],
        "corpus": [
            ["Capítulo 1: Introdução à Python.", "A linguagem Python é interpretada e de tipagem dinâmica."],
            ["Capítulo 2: Estruturas de Dados.", "Listas, tuplas e dicionários são tipos fundamentais."]
        ]
    },
    "d) Livros não técnicos (romances)": {
        "frase": "Ela olhou pela janela e viu a chuva cair.",
        "documento": [
            "Capítulo 1: O Encontro.",
            "Ela olhou pela janela e viu a chuva cair."
        ],
        "corpus": [
            ["Capítulo 1: O Encontro.", "Ela olhou pela janela e viu a chuva cair."],
            ["Capítulo 2: A Partida.", "O trem apitou ao longe, levando seus sonhos."]
        ]
    },
    "e) Logs de interações com um chatbot": {
        "frase": "Usuário: Olá, preciso de ajuda com meu pedido.",
        "documento": [
            "Usuário: Olá, preciso de ajuda com meu pedido.",
            "Chatbot: Claro! Pode me informar o número do pedido?"
        ],
        "corpus": [
            ["Usuário: Olá, preciso de ajuda com meu pedido.", "Chatbot: Claro! Pode me informar o número do pedido?"],
            ["Usuário: Quero saber o status da entrega.", "Chatbot: Sua entrega está prevista para amanhã."]
        ]
    }
}


#Frase: a menor unidade (ex.: uma sentença).
#Documento: um conjunto de frases relacionadas (ex.: um artigo, uma revisão).
#corpus: um conjunto de documentos (ex.: todas as revisões de um site).
#Corpora: múltiplos corpora (ex.: revisões, solicitações, livros técnicos, livros não técnicos, logs de chatbot).