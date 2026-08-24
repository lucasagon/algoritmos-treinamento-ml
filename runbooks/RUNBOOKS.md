# Runbook: Experimento local de otimizadores

> Status: `ativo`
> Última atualização: 2026-08-24, por Lucas
> Tags: `#cli` `#numpy` `#local`

## Objetivo

Treinar os quatro otimizadores e regenerar métricas/figuras sem depender de notebook hospedado.

## Pré-requisitos

- Python 3.10+
- Dependências de `requirements.txt`

## Procedimento

1. Ativar o venv e instalar deps (`pip install -r requirements.txt`).
2. Na raiz do repo, rodar `python -m src.train`.
3. Conferir `outputs/metrics.json` e os PNGs.
4. Opcional: `python -m src.evaluate` para reimprimir o ranking.

## Problemas comuns

| Sintoma | Causa provável | Ação |
|---|---|---|
| `ModuleNotFoundError: src` | Comando rodado fora da raiz | Volte para a pasta do repo |
| matplotlib sem backend | Ambiente headless | O script só salva arquivo, não abre janela |
| Treino lento | Epocas altas demais | Use `--epochs 40` |

## Rollback

Apagar `outputs/` e rerodar `python -m src.train`.
