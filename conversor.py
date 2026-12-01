# ascii_art.py — a nossa biblioteca (FASE 5)
# aqui fica só a função que converte a imagem, sem menus nem input
# assim qualquer outro programa pode importar e usar a função

from PIL import Image
# PIL é a biblioteca Pillow (instalada com o python -m pip install pillow)
# a Image é a parte da biblioteca que abre e mexe em imagens


def imagem_para_ascii(caminho, largura=80):
    """Abre a imagem do caminho indicado e devolve-a como texto (arte ASCII)."""
    # aqui a função recebe dois parametros: o caminho da imagem e a largura
    # o largura=80 é o valor por omissão: se quem chamar não disser a largura, usa 80

    caracteres = " .:-=+*#%@"
    # do mais escuro (espaço) ao mais claro (@), cada um é um nivel de brilho

    foto = Image.open(caminho)
    # aqui vai abrir a imagem que a função recebeu no caminho

    proporcao = foto.height / foto.width
    # aqui vemos a forma da imagem: altura a dividir pela largura (em pixels)
    # ex.: uma imagem de 400 x 300 dá 300 / 400 = 0.75

    altura = int(largura * proporcao * 0.5)
    # a altura é calculada sozinha, para a imagem não ficar esticada nem esmagada
    # o 0.5 é porque um caractere no terminal é quase o dobro de alto do que de largo
    # o int() tira as casas decimais, porque não existe meia linha

    if altura < 1:
        altura = 1
        # aqui é só uma proteção: uma imagem muito comprida e baixa podia dar altura 0

    foto = foto.convert("L").resize((largura, altura))
    # o convert("L") é o nosso tons de cinza, cada pixel passa a ser um brilho de 0 a 255
    # o resize encolhe para o tamanho calculado, cada pixel vai virar um caractere

    texto = ""
    # aqui começa vazio e vai juntar o desenho todo, linha a linha (o nosso acumulador)

    for y in range(altura):
        # aqui o y será a linha de cima para baixo
        linha = ""
        for x in range(largura):
            # aqui o x será a coluna da esquerda para direita
            brilho = foto.getpixel((x, y))
            # o brilho do pixel nessa posição de 0 a 255
            indice = brilho * len(caracteres) // 256
            # transforma o 0-255 numa posição da lista: 0 a 9
            linha += caracteres[indice]
            # junta o caractere à linha
        texto += linha + "\n"
        # junta a linha ao texto, com a quebra de linha no fim

    return texto
    # aqui a função devolve o desenho completo para quem chamou ela


if __name__ == "__main__":
    # este bloco só corre quando executo este ficheiro diretamente (python ascii_art.py)
    # quando o main.py faz o import, este teste não corre
    print(imagem_para_ascii("imagens/carinha.png", largura=40))