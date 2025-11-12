
from __future__ import annotations
import logging
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import joblib

from .utils import (
    configure_logging,
    get_raw_data_path,
    get_reports_path,
    get_models_path,
)

logger = logging.getLogger(__name__)


def load_data(filename="Mall_Customers.csv") -> pd.DataFrame:
    data_path = get_raw_data_path() / filename
    df = pd.read_csv(data_path)
    logger.info("Data loaded: %s", df.shape)
    return df


def preprocess_data(df: pd.DataFrame) -> pd.DataFrame:
    
    df = df.rename(columns=lambda x: x.strip())
    features = ["Age", "Annual Income (k$)", "Spending Score (1-100)"]
    X = df[features].copy()

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    logger.info("Scaled features: %s", features)
    return X, X_scaled, scaler


def find_optimal_k(X_scaled):
    """Bruk elbow-metoden for å finne riktig antall klustre"""
    inertia = []
    K = range(1, 11)
    for k in K:
        kmeans = KMeans(n_clusters=k, random_state=42)
        kmeans.fit(X_scaled)
        inertia.append(kmeans.inertia_)

    plt.figure(figsize=(6, 4))
    plt.plot(K, inertia, 'o-')
    plt.title("Elbow Method for Optimal K")
    plt.xlabel("Number of clusters (k)")
    plt.ylabel("Inertia")
    plt.grid(True)

    elbow_plot_path = get_reports_path() / "figures" / "elbow_method.png"
    elbow_plot_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(elbow_plot_path, bbox_inches="tight")
    logger.info("Saved elbow plot to %s", elbow_plot_path)
    plt.close()

    return inertia


def train_kmeans(X_scaled, n_clusters=5):
    """Trener K-Means-modellen"""
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    labels = kmeans.fit_predict(X_scaled)
    logger.info("KMeans trained with %d clusters", n_clusters)
    return kmeans, labels


def visualize_clusters(df: pd.DataFrame, labels):
    """Visualiser klyngene basert på 2D-plot (Income vs Spending Score)"""
    df_viz = df.copy()
    df_viz["Cluster"] = labels

    plt.figure(figsize=(7, 6))
    sns.scatterplot(
        data=df_viz,
        x="Annual Income (k$)",
        y="Spending Score (1-100)",
        hue="Cluster",
        palette="Set2",
        s=70,
    )
    plt.title("Customer Segments (by K-Means)")
    plt.legend(title="Cluster")
    cluster_plot_path = get_reports_path() / "figures" / "cluster_plot.png"
    plt.savefig(cluster_plot_path, bbox_inches="tight")
    plt.close()
    logger.info("Saved cluster visualization to %s", cluster_plot_path)


def save_results(df, labels, model, scaler):
    df_out = df.copy()
    df_out["Cluster"] = labels

    out_csv = get_reports_path() / "clustered_customers.csv"
    df_out.to_csv(out_csv, index=False)
    logger.info("Saved clustered data to %s", out_csv)

    
    joblib.dump(model, get_models_path() / "kmeans_model.joblib")
    joblib.dump(scaler, get_models_path() / "scaler.joblib")
    logger.info("Saved model and scaler to models/")


def main():
    configure_logging()
    logger.info("Starting Customer Segmentation training...")

    df = load_data()
    X, X_scaled, scaler = preprocess_data(df)

    find_optimal_k(X_scaled)

    
    kmeans, labels = train_kmeans(X_scaled, n_clusters=5)

    visualize_clusters(df, labels)
    save_results(df, labels, kmeans, scaler)

    logger.info("Done!")


if __name__ == "__main__":
    main()
