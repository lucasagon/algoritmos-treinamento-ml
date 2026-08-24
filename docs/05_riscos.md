# Registro de Riscos: Algoritmos de Treinamento em ML

| ID | Risco | Probabilidade | Impacto | Categoria | Estratégia | Responsável | Status |
|---|---|---|---|---|---|---|---|
| R01 | Learning rate único favorecer um otimizador | alta | médio | Experimento | Documentar a restrição; grid fica como evolução | Lucas | Aceito |
| R02 | Dataset fácil demais, acurácias quase iguais | média | baixo | Dados | Foco nas curvas de loss, não só no placar | Lucas | Aceito |
| R03 | Instabilidade numérica na sigmoid | baixa | médio | Técnico | Clip de logits e probabilidade | Lucas | Mitigado |
| R04 | Confundir sklearn com implementação própria | média | médio | Comunicação | Ranking separado no JSON e no README | Lucas | Mitigado |

## Riscos materializados (issues)

| Data | Risco relacionado | O que aconteceu | Ação tomada |
|---|---|---|---|
| n/a | n/a | Nenhum materializado nesta entrega | n/a |
