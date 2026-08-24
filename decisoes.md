# Log de Decisões: Algoritmos de Treinamento em ML

Registrar aqui toda decisão relevante de escopo, arquitetura ou processo.

| # | Data | Decisão | Contexto/Motivo | Decidido por | Impacto |
|---|---|---|---|---|---|
| 1 | 2026-08-24 | Isolar o otimizador usando regressão logística | Arquitetura fixa evita confundir capacidade do modelo com algoritmo de treino | Lucas | Experimento pedagógico, sem redes profundas |
| 2 | 2026-08-24 | Usar Breast Cancer do sklearn | Dataset pequeno, local, sem download e com split estratificado simples | Lucas | Repo leve e reproduzível em CPU |
| 3 | 2026-08-24 | Implementar GD, mini-batch, momentum e Adam à mão | Objetivo do estudo é o algoritmo de atualização, não a API de um framework | Lucas | Código em numpy; sklearn só como referência |
| 4 | 2026-08-24 | Learning rate único para os quatro | Comparação controlada; busca por algoritmo ficaria como evolução | Lucas | Pode favorecer Adam/momentum neste recorte |
| 5 | 2026-08-24 | Não versionar `outputs/` | Artefato gerado localmente, irrelevante no Git | Lucas | README pede rodar o treino para ver figuras |
