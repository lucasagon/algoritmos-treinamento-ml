import json

from src.config import METRICS_PATH
from src.plots import save_accuracy_bar, save_loss_curves


def main():
    if not METRICS_PATH.exists():
        raise SystemExit(
            f"Nao achei {METRICS_PATH}. Rode primeiro: python -m src.train"
        )
    payload = json.loads(METRICS_PATH.read_text(encoding="utf-8"))
    save_loss_curves(payload["histories"])
    save_accuracy_bar(payload["from_scratch"])

    print("Comparacao from scratch (acuracia de teste e tempo):")
    ranking = sorted(payload["from_scratch"], key=lambda r: r["test_accuracy"], reverse=True)
    for row in ranking:
        print(
            f"{row['name']}: acc={row['test_accuracy']:.4f} "
            f"loss_final={row['final_train_loss']:.4f} "
            f"tempo={row['elapsed_seconds']}s"
        )
    ref = payload["sklearn_reference"]
    print(
        f"Referencia sklearn_sgd: acc={ref['test_accuracy']:.4f} "
        f"tempo={ref['elapsed_seconds']}s"
    )
    print("Figuras regeneradas em outputs/.")


if __name__ == "__main__":
    main()
