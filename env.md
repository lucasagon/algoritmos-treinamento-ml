# Algoritmos de Treinamento em ML: Descritivo de Ambiente

## Identificação

| Campo | Valor |
|---|---|
| Hostname | Máquina local do autor (Windows) |
| Alias SSH | N/A (sem servidor dedicado) |
| SO | Windows 10/11 (`win32 10.0.26200`) |
| Kernel | N/A |
| Virtualização | N/A |
| IP público | N/A |
| IP Tailscale / VPN | N/A |
| Última atualização | 2026-08-24 |

## Hardware

| Recurso | Detalhe |
|---|---|
| CPU | Ambiente desktop local do autor |
| RAM | Suficiente para Breast Cancer (~569 amostras) |
| Swap | Conforme SO |
| Disco principal | Projeto em `D:\_Projects\estudo\algoritmos-treinamento-ml` |

## Stack de execução do experimento

| Item | Valor |
|---|---|
| Linguagem | Python 3.10+ (3.12.10 no ambiente do autor) |
| Bibliotecas | numpy, scikit-learn, matplotlib |
| Interface | CLI (`python -m src.train`) |
| Dependências | `requirements.txt` na raiz |
| Dataset | `sklearn.datasets.load_breast_cancer` |
| Artefatos gerados | `outputs/metrics.json`, `outputs/*.png` |

## Acessos

Não há SSH, VPN, reverse proxy, banco ou containers neste projeto. É um case de CLI local.

## Repositório

| Campo | Valor |
|---|---|
| REPO_GIT | Público no GitHub, conta `lucasagon` |
| Branch | `main` |

## CI/CD

- Não configurado nesta entrega.
- Publicação via push manual para GitHub público.

## Observações Gerais

- `projects_memory.md` e `prompts_location.md` ficam fora do Git (`.gitignore`), conforme diretrizes.
- GPU não é necessária.
