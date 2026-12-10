# EPs: Reconhecimento de objetos da casa

Repositório dos Exercícios Programáveis (EPs) da disciplina. Contém a base de imagens criada pelo grupo e os notebooks de cada EP.

## EP1: Base de imagens

Tudo do EP1 está na pasta [`EP1/`](EP1/). O notebook [`EP1_base_de_imagens.ipynb`](EP1/EP1_base_de_imagens.ipynb) lê a base, publica a Tabela Sumária dos Dados (global e por classe) e visualiza as imagens no estilo MNIST.

### Planejamento

| Atributo | Valor |
|---|---|
| Classes | caneca, chave, escova de dente, relógio, tênis |
| Objetos por classe | 3 |
| Fundos | 1 por objeto, 3 diferentes por classe (orientação da professora) |
| Iluminações por objeto | 4 = {dentro de casa, fora de casa} × {de dia, de noite} |
| Repetições por situação | 3 |
| Total planejado | 180 imagens (36 por classe) |

### Estrutura

```
EP1/
  EP1_base_de_imagens.ipynb
  dados/{classe}/{classe}_{objeto}_{fundo}_{local}_{periodo}_{repeticao}.jpg
  metadados/metadados.csv     uma linha por imagem da base (gerado pelo notebook a partir de dados/)
  metadados/classes.csv       descrição das classes
  metadados/objetos.csv       descrição de cada objeto
  metadados/fundos.csv        descrição de cada fundo usado
  metadados/iluminacoes.csv   descrição de cada iluminação
```

Exemplo: `caneca_o01_f1_dentro_noite_r2.jpg` é a caneca 1, fundo 1, dentro de casa, à noite, repetição 2.

Todas as imagens têm 960 × 960 pixels: são recortadas em quadrado em torno do objeto (quando o objeto não cabe, o fundo é completado por espelhamento) e redimensionadas.

Para adicionar fotos, basta salvá-las em `EP1/dados/{classe}/` com o nome no padrão e executar o notebook de novo; ele atualiza o `metadados.csv`. Objetos e fundos novos devem ser descritos em `objetos.csv` e `fundos.csv`; o notebook avisa se faltar a descrição de um fundo ou se algum nome de arquivo estiver fora do padrão.

### Como executar o notebook

- **Jupyter local:** abrir `EP1/EP1_base_de_imagens.ipynb` (requer `numpy`, `pandas`, `matplotlib` e `pillow`).
- **[try-jupyter](https://jupyter.org/try-jupyter/) (navegador):** compactar as pastas `dados/` e `metadados/` em `EP1_dados.zip`, enviar o zip e o notebook pelo botão de upload e executar todas as células.
