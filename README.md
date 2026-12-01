# imagem-ascii

Converte imagens em **arte ASCII** com Python: um desenho feito só com caracteres, que se pode mostrar no terminal ou colar dentro de um código.

> 🚧 **Projeto em construção.** Está a ser desenvolvido fase a fase, enquanto aprendo Python e Git. O percurso completo está no [ROTEIRO.md](ROTEIRO.md).

## Autor

Ivan Botelho — [GitHub](https://github.com/ivanbpires) · [GitLab](https://gitlab.com/ivanbpires)


## Como usar

1. Instala a biblioteca Pillow: `python -m pip install pillow`
2. Coloca a imagem na pasta `imagens/` com o nome `carinha.png`.
3. Corre o programa: `python conversor.py`

## Usar no teu próprio código

A conversão é uma função, `imagem_para_ascii`, que devolve o desenho como texto:

```python
from conversor import imagem_para_ascii

desenho = imagem_para_ascii("imagens/carinha.png")
print(desenho)
```