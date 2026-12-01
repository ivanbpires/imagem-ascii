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

A conversão é uma função, `imagem_para_ascii`, que devolve o desenho como texto:

```python
from conversor import imagem_para_ascii

desenho = imagem_para_ascii("imagens/carinha.png")
print(desenho)
```

from conversor import imagem_para_ascii

desenho = imagem_para_ascii("imagens/carinha.png")              # largura 80
desenho_pequeno = imagem_para_ascii("imagens/carinha.png", 40)  # largura 40
print(desenho)

from ascii_art import imagem_para_ascii

A altura é calculada automaticamente, para a imagem manter a proporção.

