# imagem-ascii

Converte imagens em **arte ASCII** com Python: um desenho feito só com caracteres, que se pode mostrar no terminal ou colar dentro de um código.

> 🚧 **Projeto em construção.** Está a ser desenvolvido fase a fase, enquanto aprendo Python e Git. O percurso completo está no [ROTEIRO.md](ROTEIRO.md).

## Autor

Ivan Botelho — [GitHub](https://github.com/ivanbpires) · [GitLab](https://gitlab.com/ivanbpires)


## Como usar

1. Instala a biblioteca Pillow: `python -m pip install pillow`
2. Coloca as tuas imagens na pasta `imagens/`.
3. Corre o programa e escolhe a imagem pelo número: `python main.py`

## Usar no teu próprio código

from ascii_art import imagem_para_ascii

desenho = imagem_para_ascii("imagens/carinha.png")                    # largura 80
pequeno = imagem_para_ascii("imagens/carinha.png", largura=40)        # mais pequeno
claro = imagem_para_ascii("imagens/carinha.png", inverter=True)       # para fundo claro
blocos = imagem_para_ascii("imagens/carinha.png", caracteres=" ░▒▓█") # outros caracteres
print(desenho)

