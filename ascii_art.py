# ascii_art.py — a nossa biblioteca (FASE 6)
# aqui fica só a função que converte a imagem, sem menus nem input
# assim qualquer outro programa pode importar e usar a função

from PIL import Image
# PIL é a biblioteca Pillow (instalada com o python -m pip install pillow)
# a Image é a parte da biblioteca que abre e mexe em imagens

CARACTERES_PADRAO = " .:-=+*#%@"
# do mais escuro (espaço) ao mais claro (@), cada um é um nivel de brilho
# fica em MAIÚSCULAS porque é um valor fixo (uma constante)


def imagem_para_ascii(caminho, largura=80, inverter=False, caracteres=CARACTERES_PADRAO):
    """Abre a imagem do caminho indicado e devolve-a como texto (arte ASCII).

    largura    -> quantos caracteres por linha (pelo menos 1)
    inverter   -> True para terminais de fundo claro (troca o claro pelo escuro)
    caracteres -> os caracteres a usar, do mais escuro ao mais claro
    """
    # aqui a função recebe quatro parametros, e só o caminho é obrigatório
    # os outros três têm valor por omissão: se quem chamar não disser nada, usa esses

    if largura < 1:
        raise ValueError("A largura tem de ser pelo menos 1.")
        # raise levanta um erro de propósito: a função recusa uma largura sem sentido
        # quem chamar a função é que trata o erro com try/except

    if len(caracteres) < 2:
        raise ValueError("São precisos pelo menos 2 caracteres.")
        # com menos de 2 caracteres não dá para fazer contraste

    if inverter:
        caracteres = caracteres[::-1]
        # [::-1] é a fatia ao contrário: " .:-=+*#%@" passa a "@%#*+=-:. "
        # assim o claro fica escuro e o escuro fica claro

    foto = Image.open(caminho)
    # aqui vai abrir a imagem que a função recebeu no caminho
    # se o ficheiro não existir, o Python levanta FileNotFoundError
    # se não for uma imagem válida, levanta UnidentifiedImageError

    proporcao = foto.height / foto.width
    # aqui vemos a forma da imagem: altura a dividir pela largura (em pixels)

    altura = int(largura * proporcao * 0.5)
    # a altura é calculada sozinha, o 0.5 é porque um caractere é quase o dobro de alto do que de largo

    if altura < 1:
        altura = 1
        # proteção: uma imagem muito comprida e baixa podia dar altura 0

    foto = foto.convert("L").resize((largura, altura))
    # tons de cinza (0 a 255) e encolhida: cada pixel vai virar um caractere

    texto = ""
    # aqui começa vazio e vai juntar o desenho todo, linha a linha (o nosso acumulador)

    for y in range(altura):
        # aqui o y será a linha de cima para baixo
        linha = ""
        for x in range(largura):
            # aqui o x será a coluna da esquerda para direita
            brilho = foto.getpixel((x, y))
            indice = brilho * len(caracteres) // 256
            # transforma o 0-255 numa posição da lista de caracteres
            linha += caracteres[indice]
        texto += linha + "\n"
        # junta a linha ao texto, com a quebra de linha no fim

    return texto
    # aqui a função devolve o desenho completo para quem chamou ela


if __name__ == "__main__":
    # este bloco só corre quando executo este ficheiro diretamente (python ascii_art.py)
    print(imagem_para_ascii("imagens/carinha.png", largura=40))
    print(imagem_para_ascii("imagens/carinha.png", largura=40, inverter=True))