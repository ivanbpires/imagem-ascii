# imagem-ascii

Converte imagens em **arte ASCII** com Python: um desenho feito só com caracteres, que se pode mostrar no terminal ou colar dentro de um código.

> 🚧 **Projeto em construção.** Está a ser desenvolvido fase a fase, enquanto aprendo Python e Git. O percurso completo está no [ROTEIRO.md](ROTEIRO.md).

## Como usar

1. Instala a biblioteca Pillow: `python -m pip install pillow`
2. Coloca as tuas imagens na pasta `imagens/`.
3. Corre o programa e escolhe a imagem pelo número: `python main.py`
4. Depois de ver o desenho, podes guardá-lo na pasta `saidas/`: num `.txt` ou num `.py` com os `print(r"...")` prontos a colar noutro código.

## Usar no teu próprio código

A conversão é uma função, `imagem_para_ascii`, que devolve o desenho como texto:

```python
from ascii_art import imagem_para_ascii

desenho = imagem_para_ascii("imagens/carinha.png")                    # largura 80
pequeno = imagem_para_ascii("imagens/carinha.png", largura=40)        # mais pequeno
claro = imagem_para_ascii("imagens/carinha.png", inverter=True)       # para fundo claro
blocos = imagem_para_ascii("imagens/carinha.png", caracteres=" ░▒▓█") # outros caracteres
print(desenho)
```

A altura é calculada automaticamente, para a imagem manter a proporção.

Também podes guardar o desenho ou transformá-lo em código Python:

```python
from ascii_art import desenho_para_codigo, guardar_texto, imagem_para_ascii

desenho = imagem_para_ascii("imagens/carinha.png", largura=40)
guardar_texto(desenho, "carinha.txt")
guardar_texto(desenho_para_codigo(desenho), "carinha.py")
```

## Autor

Ivan Botelho — [GitHub](https://github.com/ivanbpires) · [GitLab](https://gitlab.com/ivanbpires)