# EPs: Reconhecimento de objetos da casa

Repositório dos Exercícios Programáveis (EPs) da disciplina de Visão Computacional, com a base de imagens criada pelo grupo e os notebooks de cada EP.

**Grupo:** Alessandro Cardinot, Eduardo Woyames, Maria Eduarda Bonan e Wanessa de Souza Fernandes.

## EP1: Base de imagens

O material do EP1 está na pasta [`EP1/`](EP1/). O notebook [`EP1_base_de_imagens.ipynb`](EP1/EP1_base_de_imagens.ipynb) lê a base, apresenta a Tabela Sumária dos Dados (global e por classe) e mostra as imagens no estilo MNIST.

### Planejamento

| Item | Planejado |
|---|---|
| Classes | caneca, chave, escova de dente, relógio e tênis |
| Objetos por classe | 3 (o enunciado pede de 3 a 10) |
| Fundos | Pelo menos 3 diferentes por classe (cada objeto pode ter um fundo próprio, conforme orientação da professora) |
| Iluminações por objeto | 4: {dentro de casa, fora de casa} × {de dia, de noite} |
| Repetições | 3 fotos de cada situação |
| Meta | 180 imagens (36 por classe) |

### Organização dos arquivos

```
EP1/
  EP1_base_de_imagens.ipynb
  dados/{classe}/{classe}_{objeto}_{fundo}_{local}_{periodo}_{repeticao}.jpg
  metadados/metadados.csv     uma linha por imagem (gerado pelo notebook a partir de dados/)
  metadados/classes.csv       descrição das classes
  metadados/objetos.csv       descrição de cada objeto
  metadados/fundos.csv        descrição de cada fundo
  metadados/iluminacoes.csv   descrição de cada iluminação
```

Exemplo: `caneca_o01_f1_dentro_noite_r2.jpg` é a caneca 1, no fundo 1, dentro de casa, à noite, repetição 2.

Todas as imagens têm 960 × 960 pixels. Cada foto foi recortada em um quadrado em volta do objeto e redimensionada; quando o objeto não cabia no quadrado, o fundo foi completado por espelhamento.

### Como incluir novas fotos

Salvar a foto em `EP1/dados/{classe}/` com o nome no padrão, descrever o objeto e o fundo novos em `objetos.csv` e `fundos.csv` e executar o notebook novamente. O notebook atualiza o `metadados.csv` e avisa se algum nome estiver fora do padrão ou se faltar alguma descrição.

### Como executar o notebook

- **Localmente:** abrir `EP1/EP1_base_de_imagens.ipynb` e executar todas as células (requer `numpy`, `pandas`, `matplotlib` e `pillow`).
- **No navegador ([try-jupyter](https://jupyter.org/try-jupyter/)):** enviar o notebook e o arquivo `EP1_dados.zip` (pastas `dados/` e `metadados/`) e executar todas as células.
