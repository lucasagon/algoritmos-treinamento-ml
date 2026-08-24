from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from src.config import SEED, TEST_SIZE


def load_splits():
    """Carrega Breast Cancer, padroniza features e separa treino/teste."""
    bundle = load_breast_cancer()
    X = bundle.data.astype("float64")
    y = bundle.target.astype("float64")
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=TEST_SIZE,
        random_state=SEED,
        stratify=y,
    )
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)
    return {
        "X_train": X_train,
        "X_test": X_test,
        "y_train": y_train,
        "y_test": y_test,
        "feature_names": list(bundle.feature_names),
        "n_features": X_train.shape[1],
        "n_train": X_train.shape[0],
        "n_test": X_test.shape[0],
    }
