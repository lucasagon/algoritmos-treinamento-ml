# Requisitos: Algoritmos de Treinamento em ML

## Requisitos Funcionais

| ID | Descrição | Prioridade (MoSCoW) | Origem/Stakeholder | Status |
|---|---|---|---|---|
| RF01 | Treinar regressão logística com quatro otimizadores from scratch | Must | Estudo | Atendido |
| RF02 | Registrar loss por época e acurácia de teste | Must | Estudo | Atendido |
| RF03 | Manter referência sklearn sem misturar no ranking from scratch | Should | Clareza pedagógica | Atendido |
| RF04 | Documentar execução local no README | Must | Entrega GitHub | Atendido |
| RF05 | Permitir reduzir épocas via CLI | Should | Smoke test | Atendido |

## Requisitos Não Funcionais

| ID | Descrição | Categoria | Critério de aceite |
|---|---|---|---|
| RNF01 | Rodar sem Colab | Usabilidade / ambiente | CLI local com `requirements.txt` |
| RNF02 | Não versionar artefatos de treino | Tamanho do repo | `outputs/` no `.gitignore` |
| RNF03 | Tempo de treino viável em CPU | Performance | Dataset Breast Cancer completa em segundos |
| RNF04 | Textos no tom técnico natural do autor | Documentação | README e markdown sem jargão genérico de template |

## Perguntas em aberto

- Nenhuma bloqueante. Evolução eventual: grid de learning rate por algoritmo.
