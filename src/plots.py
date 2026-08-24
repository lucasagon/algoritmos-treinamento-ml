import matplotlib.pyplot as plt

from src.config import ACCURACY_PLOT_PATH, LOSS_PLOT_PATH, OUTPUTS


def save_loss_curves(histories: dict):
    OUTPUTS.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(8, 5))
    for name, values in histories.items():
        plt.plot(values, label=name)
    plt.xlabel("Epoca")
    plt.ylabel("Binary cross-entropy (treino)")
    plt.title("Convergencia por algoritmo de treinamento")
    plt.legend()
    plt.tight_layout()
    plt.savefig(LOSS_PLOT_PATH, dpi=120)
    plt.close()


def save_accuracy_bar(results: list):
    OUTPUTS.mkdir(parents=True, exist_ok=True)
    names = [row["name"] for row in results]
    accs = [row["test_accuracy"] for row in results]
    plt.figure(figsize=(8, 4.5))
    plt.bar(names, accs)
    plt.ylim(0.0, 1.05)
    plt.ylabel("Acuracia de teste")
    plt.title("Acuracia final por otimizador")
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.savefig(ACCURACY_PLOT_PATH, dpi=120)
    plt.close()
