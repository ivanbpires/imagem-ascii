# aqui é o nosso conversor, faz parte da FASE 2 do projeto, onde transforma qualquer imagem em arte ASCII

from PIL import Image
# PIL é a biblioteca Pillow (instalada com o python -m pip install pillow) comando que usei no terminal e conforme passo a passo do roteiro/readme
# a Image é a parte da biblioteca que abre e mexe em imagens

caracteres = " .:-=+*#%@"
# a logica aqui é usar um contraste de escuro a mais claro das imagens
# onde o espaço vai ser mais escurot e vai ficando mais claro que é o @
# cada um vai representar um nivel de brilho
# 

foto = Image.open("imagens/carinha.png")
#aqui vai abrir a imagem que está dentro da pasta

foto = foto.convert("L").resize((80, 44))
# o convert("L") será o nosso tons de cinza, cada pixel passa a ser um brilho de 0 (preto) a 255 (branco) 
# o resize((80, 44)) vai encolher para 80 colunas x 44 linhas, cada pixel vai virar um caractere

for y in range(44):
    # aqui o y será a linha de cima para baixo
    linha = ""
    for x in range (80):
        #aqui o x será a coluna da esquerda para direita
        brilho = foto.getpixel((x, y))
        # o brilho do pixel nessa posição de 0 a 255
        indice = brilho * len(caracteres) // 265
        #na codigo da linha acima, vamos transformar o 0-255 numa posição da lista: 0 a 9
        linha += caracteres[indice]
        # junta o caractere à linha
    print(linha)