# aqui é o nosso conversor, faz parte da FASE 3 do projeto, onde a conversão passou a ser uma função
# a função transforma qualquer imagem em arte ASCII e devolve o desenho, em vez de mostrar direto

from PIL import Image
# PIL é a biblioteca Pillow (instalada com o python -m pip install pillow) comando que usei no terminal e conforme passo a passo do roteiro/readme
# a Image é a parte da biblioteca que abre e mexe em imagens


def imagem_para_ascii(caminho):
    """Abre a imagem do caminho indicado e devolve-a como texto (arte ASCII)."""
    # aqui criamos a função, o caminho é o parametro, ou seja, onde está a imagem que a função vai receber
    # a frase entre as 3 aspas é a docstring, que diz o que a função faz

    caracteres = " .:-=+*#%@"
    # a logica aqui é usar um contraste de escuro a mais claro das imagens
    # onde o espaço vai ser mais escuro e vai ficando mais claro que é o @
    # cada um vai representar um nivel de brilho

    largura = 80
    altura = 44
    # aqui guardamos o tamanho em variaveis, assim se eu quiser a imagem maior mudo só aqui
    # e ela muda no resize e nos dois range ao mesmo tempo

    foto = Image.open(caminho)
    # aqui vai abrir a imagem que a função recebeu no caminho

    foto = foto.convert("L").resize((largura, altura))
    # o convert("L") será o nosso tons de cinza, cada pixel passa a ser um brilho de 0 (preto) a 255 (branco)
    # o resize((largura, altura)) vai encolher para 80 colunas x 44 linhas, cada pixel vai virar um caractere

    texto = ""
    # aqui começa vazio e vai juntar o desenho todo, linha a linha (é o nosso acumulador)

    for y in range(altura):
        # aqui o y será a linha de cima para baixo
        linha = ""
        for x in range(largura):
            # aqui o x será a coluna da esquerda para direita
            brilho = foto.getpixel((x, y))
            # o brilho do pixel nessa posição de 0 a 255
            indice = brilho * len(caracteres) // 256
            # na codigo da linha acima, vamos transformar o 0-255 numa posição da lista: 0 a 9
            # é 256 porque de 0 a 255 são 256 valores
            linha += caracteres[indice]
            # junta o caractere à linha
        texto += linha + "\n"
        # antes aqui era o print(linha), agora em vez de mostrar, junta a linha ao texto
        # o \n é a quebra de linha, para cada linha ficar por baixo da outra

    return texto
    # aqui a função devolve o desenho completo para quem chamou ela


desenho = imagem_para_ascii("imagens/carinha.png")
# aqui chamamos a função com o caminho da imagem
# o desenho fica guardado na variavel, mas ainda não aparece no terminal

print(desenho)
# só aqui o desenho aparece no terminal