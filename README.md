# Algoritmos de Treinamento em Machine Learning

Comparar otimizadores só no slide é fácil. Na prática, o mesmo modelo muda de comportamento quando o gradiente é aplicado em lote cheio, em mini-batch, com momentum ou com Adam. Este repositório isola essa variável: regressão logística implementada à mão, dataset Breast Cancer do scikit-learn, e quatro algoritmos de atualização de pesos.

A escolha de um classificador linear foi deliberada. Se a arquitetura também mudasse, ficaria difícil saber se a curva de loss veio do otimizador ou da capacidade do modelo. O trade-off é óbvio: o experimento não fala sobre redes profundas, só sobre como o treino caminha no espaço de parâmetros.

Sklearn entra só como referência (`SGDClassifier`). Ele não compete no gráfico from scratch.

## O que foi feito

- Regressão logística com binary cross-entropy e gradiente analítico.
- Batch GD, Mini-batch SGD, SGD com momentum e Adam, todos no mesmo split e na mesma seed.
- Curvas de loss de treino e acurácia de teste em `outputs/`.
- Execução local via `python -m src.train`.

Nesse contexto, o Breast Cancer cabe em memória e não exige download. Pensando nisso, o pipeline fecha em CPU sem drama de dataset.

## Estrutura

```text
.
├── src/
│   ├── data.py        # carga, split e StandardScaler
│   ├── model.py       # sigmoid, loss, gradiente
│   ├── train.py       # quatro otimizadores + referencia sklearn
│   ├── evaluate.py    # le metricas e reimprime o ranking
│   └── plots.py
├── docs/
├── requirements.txt
└── README.md
```

## Como rodar localmente

Python 3.10+ é suficiente. GPU não entra nesta conta.

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/macOS
# source .venv/bin/activate

pip install -r requirements.txt
python -m src.train
python -m src.evaluate
```

Para um smoke test mais curto:

```bash
python -m src.train --epochs 40
```

As figuras e o JSON de métricas vão para `outputs/` (pasta ignorada pelo Git).

## Resultados esperados

Adam e momentum costumam descer a loss mais cedo que o batch GD neste dataset. A acurácia de teste dos quatro tende a ficar próxima porque o problema é linearmente bem comportado. O número exato varia com seed, learning rate e hardware, por isso o README não congela um placar. Rode e leia `outputs/metrics.json`.

## Limitações

- Um único modelo (regressão logística) e um único dataset tabular.
- Learning rate compartilhado; não houve busca de hiperparâmetro por algoritmo.
- Sem regularização L2 nem early stopping.
- A referência sklearn usa outra implementação numérica. Serve para sanity check, não para declaração de vencedor.

## Referências

- Bottou, L. Stochastic Gradient Descent Tricks (2012).
- Kingma, D. e Ba, J. Adam: A Method for Stochastic Optimization (2014).
- Dataset: [Breast Cancer Wisconsin](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_breast_cancer.html)
