# Troubleshooting: Algoritmos de Treinamento em ML

Este guia define o padrão de diagnóstico e registro de incidentes deste projeto.

## Como usar este documento

1. Identifique a camada/área afetada.
2. Execute a checagem mínima relacionada, se já mapeada abaixo.
3. Se não resolver, abra um novo registro em `troubleshooting/NN_<titulo>.md` usando o template deste arquivo.
4. Após corrigir, atualize `projects_memory.md` e, se necessário, `env.md`.

## Índice de incidentes registrados

| # | Arquivo | Resumo |
|---|---------|--------|
| | | |

## Mapa rápido de falhas

| Camada | Sintomas comuns | Onde olhar |
|--------|-----------------|------------|
| Setup | venv, pip, import | `requirements.txt`, README |
| Execução | `ModuleNotFoundError` | cwd na raiz do repo |
| Experimento | curvas estranhas | `src/config.py` (lr, epochs) |

## Template de registro de incidente

Copie este bloco para cada ocorrência nova em `troubleshooting/NN_<titulo_curto>.md`:

```md
# Incidente NN: <titulo_curto>

| Campo | Valor |
|-------|-------|
| Data | YYYY-MM-DD |
| Serviço/Área afetada | |
| Impacto | <quem/o que deixou de funcionar> |
| Status | investigando / corrigido / monitorando |

## Contexto do problema

<o que estava sendo executado, por quem, com qual objetivo>

## Sintoma relatado

<sintoma observado>

## Investigação

### Hipóteses avaliadas

- [ ]

### Evidências

<comandos executados, outputs relevantes>

## Causa raiz

<explicação técnica objetiva>

## Decisão tomada

<ação escolhida para corrigir>

## Correções aplicadas

- [ ]

## Validação pós-correção

<comandos e resultados que confirmam o fix>

## Prevenção / próximos passos

<o que documentar, monitorar ou automatizar para evitar recorrência>

## Referências

- `env.md`
- `projects_memory.md`
- `diretrizes.md`
```

## Convenções de nomenclatura

- Arquivos de incidente: `NN_<area>_<resumo>.md`
- Numeração sequencial, sem reutilizar números
- Atualizar a tabela "Índice de incidentes" ao criar novo registro
