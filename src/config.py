from pathlib import Path

SEED = 42
ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = ROOT / "outputs"

TEST_SIZE = 0.2
EPOCHS = 250
BATCH_SIZE = 32
LEARNING_RATE = 0.08
MOMENTUM = 0.9
ADAM_BETA1 = 0.9
ADAM_BETA2 = 0.999
ADAM_EPS = 1e-8

METRICS_PATH = OUTPUTS / "metrics.json"
LOSS_PLOT_PATH = OUTPUTS / "curvas_loss.png"
ACCURACY_PLOT_PATH = OUTPUTS / "comparacao_acuracia.png"
