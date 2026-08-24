import numpy as np


def sigmoid(z):
    z = np.clip(z, -500, 500)
    return 1.0 / (1.0 + np.exp(-z))


def predict_proba(X, weights, bias):
    return sigmoid(X @ weights + bias)


def predict(X, weights, bias, threshold=0.5):
    return (predict_proba(X, weights, bias) >= threshold).astype(int)


def binary_cross_entropy(y_true, y_prob):
    eps = 1e-12
    y_prob = np.clip(y_prob, eps, 1.0 - eps)
    return float(-np.mean(y_true * np.log(y_prob) + (1.0 - y_true) * np.log(1.0 - y_prob)))


def accuracy(y_true, y_pred):
    return float(np.mean(y_true == y_pred))


def gradients(X, y, weights, bias):
    n = X.shape[0]
    residual = predict_proba(X, weights, bias) - y
    dw = (X.T @ residual) / n
    db = float(np.mean(residual))
    return dw, db


def init_params(n_features, seed):
    rng = np.random.default_rng(seed)
    weights = rng.normal(0.0, 0.01, size=n_features)
    bias = 0.0
    return weights, bias
