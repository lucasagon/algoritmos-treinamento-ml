# Termo de Abertura: Algoritmos de Treinamento em ML

> Tipo de projeto: Ciência de Dados

## Identificação

| Campo | Valor |
|---|---|
| Cliente / Área solicitante | Estudo pessoal de Machine Learning |
| Patrocinador (sponsor) | Lucas (responsável pela entrega) |
| Gestor de projeto | Lucas |
| Data de início | 2026-08-24 |
| Data prevista de encerramento | 2026-08-24 |

## Contexto e Problema

Cursos de ML listam GD, SGD, momentum e Adam, mas raramente deixam o mesmo modelo correr nos quatro. Sem isso, a conversa sobre "qual otimizador é melhor" mistura arquitetura, dados e implementação.

## Objetivo do Projeto

Entregar um repositório público com pipeline Python que compara quatro algoritmos de treinamento numa regressão logística from scratch, com métricas, figuras e documentação suficiente para reproduzir localmente.

## Justificativa / Valor Esperado

Consolidar na prática a diferença de convergência entre atualização em lote e atualização estocástica, sem depender de notebook hospedado.

## Escopo

### Incluído

- Implementação numpy de Batch GD, Mini-batch SGD, momentum e Adam
- Dataset Breast Cancer (sklearn)
- CLI de treino e avaliação
- README, requirements e documentação de gestão enxuta

### Fora de escopo (não incluído)

- Redes neurais profundas
- Busca de hiperparâmetros por algoritmo
- Deploy, API ou monitoramento em produção

## Premissas

- Python local com numpy/scikit-learn instaláveis
- Dataset disponível via sklearn, sem arquivo externo

## Restrições

- Entrega voltada a aprendizado, não a produto
- CPU doméstica
- Sem Colab

## Critérios de Sucesso

| Critério | Como medir | Meta |
|---|---|---|
| Pipeline executável | `python -m src.train` completa sem erro | Sem bloqueio de setup |
| Comparação visível | Quatro curvas de loss e ranking de acurácia | Artefatos em `outputs/` |
| Documentação útil | README + docs de escopo/decisões | Outra pessoa consegue reproduzir |
| Publicabilidade | Repo sem segredos e sem artefatos pesados | Pronto para GitHub público |

## Aprovação

| Nome | Papel | Data | De acordo |
|---|---|---|---|
| Lucas | Responsável pela entrega | 2026-08-24 | Sim |
