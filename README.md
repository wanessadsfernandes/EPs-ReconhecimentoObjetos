# EPs: Reconhecimento de objetos da casa

Repositório dos Exercícios Programáveis (EPs) da disciplina. Contém a base de imagens criada pelo grupo e os notebooks de cada EP.

## EP1: Base de imagens

Notebook: [`EP1_base_de_imagens.ipynb`](EP1_base_de_imagens.ipynb). Lê a base, publica a Tabela Sumária dos Dados (global e por classe) e visualiza as imagens com funções no estilo MNIST.

### Planejamento

| Atributo | Valor |
|---|---|
| Classes | caneca, chave, escova de dente, relógio, tênis |
| Objetos por classe | 3 |
| Fundos por objeto | 3 |
| Iluminações por objeto | 4 = {dentro de casa, fora de casa} × {de dia, de noite} |
| Repetições por situação | 3 |
| Total planejado | 540 imagens (108 por classe) |

### Estrutura

```
dados/{classe}/{classe}_{objeto}_{fundo}_{local}_{periodo}_{repeticao}.jpg
metadados/metadados.csv     uma linha por imagem planejada (status coletada/pendente, resolução, bytes)
metadados/classes.csv       descrição das classes
metadados/objetos.csv       descrição de cada objeto
metadados/fundos.csv        descrição de cada fundo
metadados/iluminacoes.csv   descrição de cada iluminação
scripts/gerar_metadados.py  regenera metadados.csv a partir de dados/
```

Exemplo: `caneca_o01_f1_dentro_noite_r2.jpg` é a caneca 1, fundo 1, dentro de casa, à noite, repetição 2.

### Como adicionar imagens

1. Salve a foto em `dados/{classe}/` com o nome no padrão acima.
2. Se for um objeto ou fundo novo, descreva-o em `metadados/objetos.csv` ou `metadados/fundos.csv`.
3. Rode `python scripts/gerar_metadados.py` e execute o notebook de novo.

### Como executar o notebook

- **Jupyter local:** abrir `EP1_base_de_imagens.ipynb` na raiz do repositório (requer `numpy`, `pandas`, `matplotlib` e `pillow`).
- **[try-jupyter](https://jupyter.org/try-jupyter/) (navegador):** compactar as pastas `dados/` e `metadados/` em `EP1_dados.zip`, enviar o zip e o notebook pelo botão de upload e executar todas as células.
