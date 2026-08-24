# Especificação de Experimento e Modelagem: Algoritmos de Treinamento em ML

## Pergunta de estudo

No mesmo modelo (regressão logística) e no mesmo split do Breast Cancer, como Batch GD, Mini-batch SGD, momentum e Adam diferem em convergência da loss e em acurácia de teste?

## Hipóteses

| Hipótese | Como será testada | Status |
|---|---|---|
| Mini-batch e Adam descem a loss mais cedo que Batch GD | Curvas de loss de treino | A validar na execução local |
| Acurácia de teste fica próxima entre os quatro | Ranking em `outputs/metrics.json` | A validar na execução local |

## Dataset

| Fonte | Período coberto | Volume | Qualidade conhecida |
|---|---|---|---|
| sklearn `load_breast_cancer` | Coleção estática | 569 amostras, 30 features | Tabular, balanceamento razoável, sem missing no bundle sklearn |

## Features / variáveis

| Feature | Origem | Tratamento aplicado | Observação |
|---|---|---|---|
| 30 medidas clínicas | sklearn | `StandardScaler` no treino, aplicado no teste | Escala distinta entre colunas |
| Label binário | sklearn | 0/1 float | Maligno vs benigno |

## Modelos testados

| Modelo/Abordagem | Métrica principal | Resultado | Observação |
|---|---|---|---|
| Batch GD | Accuracy (test) + curva de loss | Preenchido após execução | Gradiente no dataset inteiro |
| Mini-batch SGD | Accuracy (test) + curva de loss | Preenchido após execução | Batch 32 |
| Momentum | Accuracy (test) + curva de loss | Preenchido após execução | mu = 0.9 |
| Adam | Accuracy (test) + curva de loss | Preenchido após execução | betas padrão |
| SGDClassifier (sklearn) | Accuracy (test) | Preenchido após execução | Referência, fora do ranking |

## Estratégia de validação

Split estratificado 80/20, seed 42. Sem validação extra porque o objetivo é comparar otimizadores, não selecionar modelo.

## Métricas de avaliação e baseline

| Métrica | Uso |
|---|---|
| Binary cross-entropy de treino | Comparar velocidade de convergência |
| Accuracy de teste | Comparar generalização grosseira |
| Tempo de parede | Custo prático no hardware local |

## Riscos do modelo

Learning rate compartilhado, problema linearmente fácil, ausência de regularização.

## Decisão de produção

Fora de escopo. Critério deste case é pedagógico.
