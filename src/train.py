from __future__ import annotations

import argparse
import json
import time

import numpy as np
from sklearn.linear_model import SGDClassifier

from src.config import (
    ADAM_BETA1,
    ADAM_BETA2,
    ADAM_EPS,
    BATCH_SIZE,
    EPOCHS,
    LEARNING_RATE,
    METRICS_PATH,
    MOMENTUM,
    OUTPUTS,
    SEED,
)
from src.data import load_splits
from src.model import accuracy, binary_cross_entropy, gradients, init_params, predict
from src.plots import save_accuracy_bar, save_loss_curves


def _minibatches(X, y, batch_size, rng):
    n = X.shape[0]
    indices = rng.permutation(n)
    for start in range(0, n, batch_size):
        batch_idx = indices[start : start + batch_size]
        yield X[batch_idx], y[batch_idx]


def train_batch_gd(X, y, epochs, lr, seed):
    weights, bias = init_params(X.shape[1], seed)
    history = []
    t0 = time.perf_counter()
    for epoch in range(epochs):
        dw, db = gradients(X, y, weights, bias)
        weights -= lr * dw
        bias -= lr * db
        history.append(binary_cross_entropy(y, _proba(X, weights, bias)))
    elapsed = time.perf_counter() - t0
    return weights, bias, history, elapsed


def train_minibatch_sgd(X, y, epochs, lr, batch_size, seed):
    weights, bias = init_params(X.shape[1], seed)
    rng = np.random.default_rng(seed)
    history = []
    t0 = time.perf_counter()
    for epoch in range(epochs):
        for xb, yb in _minibatches(X, y, batch_size, rng):
            dw, db = gradients(xb, yb, weights, bias)
            weights -= lr * dw
            bias -= lr * db
        history.append(binary_cross_entropy(y, _proba(X, weights, bias)))
    elapsed = time.perf_counter() - t0
    return weights, bias, history, elapsed


def train_momentum(X, y, epochs, lr, momentum, batch_size, seed):
    weights, bias = init_params(X.shape[1], seed)
    vw = np.zeros_like(weights)
    vb = 0.0
    rng = np.random.default_rng(seed)
    history = []
    t0 = time.perf_counter()
    for epoch in range(epochs):
        for xb, yb in _minibatches(X, y, batch_size, rng):
            dw, db = gradients(xb, yb, weights, bias)
            vw = momentum * vw + dw
            vb = momentum * vb + db
            weights -= lr * vw
            bias -= lr * vb
        history.append(binary_cross_entropy(y, _proba(X, weights, bias)))
    elapsed = time.perf_counter() - t0
    return weights, bias, history, elapsed


def train_adam(X, y, epochs, lr, batch_size, seed):
    weights, bias = init_params(X.shape[1], seed)
    mw = np.zeros_like(weights)
    vw = np.zeros_like(weights)
    mb = 0.0
    vb = 0.0
    step = 0
    rng = np.random.default_rng(seed)
    history = []
    t0 = time.perf_counter()
    for epoch in range(epochs):
        for xb, yb in _minibatches(X, y, batch_size, rng):
            step += 1
            dw, db = gradients(xb, yb, weights, bias)
            mw = ADAM_BETA1 * mw + (1.0 - ADAM_BETA1) * dw
            mb = ADAM_BETA1 * mb + (1.0 - ADAM_BETA1) * db
            vw = ADAM_BETA2 * vw + (1.0 - ADAM_BETA2) * (dw ** 2)
            vb = ADAM_BETA2 * vb + (1.0 - ADAM_BETA2) * (db ** 2)
            mw_hat = mw / (1.0 - ADAM_BETA1 ** step)
            mb_hat = mb / (1.0 - ADAM_BETA1 ** step)
            vw_hat = vw / (1.0 - ADAM_BETA2 ** step)
            vb_hat = vb / (1.0 - ADAM_BETA2 ** step)
            weights -= lr * mw_hat / (np.sqrt(vw_hat) + ADAM_EPS)
            bias -= lr * mb_hat / (np.sqrt(vb_hat) + ADAM_EPS)
        history.append(binary_cross_entropy(y, _proba(X, weights, bias)))
    elapsed = time.perf_counter() - t0
    return weights, bias, history, elapsed


def _proba(X, weights, bias):
    from src.model import predict_proba

    return predict_proba(X, weights, bias)


def train_sklearn_sgd(X_train, y_train, X_test, y_test, epochs):
    t0 = time.perf_counter()
    clf = SGDClassifier(
        loss="log_loss",
        learning_rate="constant",
        eta0=LEARNING_RATE,
        max_iter=epochs,
        random_state=SEED,
        tol=None,
    )
    clf.fit(X_train, y_train)
    elapsed = time.perf_counter() - t0
    y_pred = clf.predict(X_test)
    return {
        "name": "sklearn_sgd",
        "test_accuracy": accuracy(y_test.astype(int), y_pred.astype(int)),
        "elapsed_seconds": round(elapsed, 4),
        "note": "Referencia de biblioteca, nao entra na comparacao from scratch.",
    }


def _result(name, weights, bias, history, elapsed, X_test, y_test):
    y_pred = predict(X_test, weights, bias)
    return {
        "name": name,
        "test_accuracy": accuracy(y_test.astype(int), y_pred),
        "final_train_loss": history[-1] if history else None,
        "elapsed_seconds": round(elapsed, 4),
        "epochs": len(history),
        "history": history,
    }


def run(epochs: int):
    OUTPUTS.mkdir(parents=True, exist_ok=True)
    data = load_splits()
    X_train, y_train = data["X_train"], data["y_train"]
    X_test, y_test = data["X_test"], data["y_test"]

    runs = []
    w, b, hist, elapsed = train_batch_gd(X_train, y_train, epochs, LEARNING_RATE, SEED)
    runs.append(_result("batch_gd", w, b, hist, elapsed, X_test, y_test))

    w, b, hist, elapsed = train_minibatch_sgd(
        X_train, y_train, epochs, LEARNING_RATE, BATCH_SIZE, SEED
    )
    runs.append(_result("minibatch_sgd", w, b, hist, elapsed, X_test, y_test))

    w, b, hist, elapsed = train_momentum(
        X_train, y_train, epochs, LEARNING_RATE, MOMENTUM, BATCH_SIZE, SEED
    )
    runs.append(_result("momentum", w, b, hist, elapsed, X_test, y_test))

    w, b, hist, elapsed = train_adam(
        X_train, y_train, epochs, LEARNING_RATE, BATCH_SIZE, SEED
    )
    runs.append(_result("adam", w, b, hist, elapsed, X_test, y_test))

    sklearn_ref = train_sklearn_sgd(X_train, y_train, X_test, y_test, epochs)

    payload = {
        "dataset": "sklearn.datasets.load_breast_cancer",
        "n_train": data["n_train"],
        "n_test": data["n_test"],
        "n_features": data["n_features"],
        "seed": SEED,
        "learning_rate": LEARNING_RATE,
        "batch_size": BATCH_SIZE,
        "from_scratch": [{k: v for k, v in run.items() if k != "history"} for run in runs],
        "sklearn_reference": sklearn_ref,
        "histories": {run["name"]: run["history"] for run in runs},
    }
    METRICS_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    save_loss_curves(payload["histories"])
    save_accuracy_bar(payload["from_scratch"])
    print(json.dumps({k: payload[k] for k in payload if k != "histories"}, indent=2))
    print(f"Metricas em {METRICS_PATH}")
    return payload


def main():
    parser = argparse.ArgumentParser(description="Compara algoritmos de treinamento.")
    parser.add_argument("--epochs", type=int, default=EPOCHS)
    args = parser.parse_args()
    run(args.epochs)


if __name__ == "__main__":
    main()
