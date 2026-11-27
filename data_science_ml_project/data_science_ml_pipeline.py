"""End-to-end Data Science and Machine Learning Pipeline.

Demonstrates NumPy, Pandas, Matplotlib, Seaborn, Plotly, and scikit-learn.

Run:
    python3 data_science_ml_pipeline.py

Outputs are written to the ``ml_pipeline_output`` directory.
"""

from pathlib import Path
import sys
import webbrowser

import matplotlib

matplotlib.use("Agg")  # Allows plots to be saved on systems without a display.
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline


OUTPUT_DIR = Path(__file__).resolve().parent / "ml_pipeline_output"


def create_dataset(rows=500, random_state=42):
    """Create a reproducible dataset using NumPy and scikit-learn."""
    features, target = make_classification(
        n_samples=rows,
        n_features=4,
        n_informative=3,
        n_redundant=0,
        n_classes=2,
        weights=[0.55, 0.45],
        class_sep=1.2,
        random_state=random_state,
    )
    data = pd.DataFrame(features, columns=["study_hours", "attendance", "assignment_score", "sleep_hours"])

    # NumPy transformations make the generated columns easier to interpret.
    data["study_hours"] = np.clip(data["study_hours"] * 1.5 + 6, 1, 12).round(2)
    data["attendance"] = np.clip(data["attendance"] * 8 + 75, 40, 100).round(2)
    data["assignment_score"] = np.clip(data["assignment_score"] * 10 + 70, 0, 100).round(2)
    data["sleep_hours"] = np.clip(data["sleep_hours"] + 7, 4, 10).round(2)
    data["passed"] = target
    return data


def analyze_data(data):
    """Perform common Pandas data analysis and save a summary."""
    print("\n--- Pandas Data Analysis ---")
    print(data.head())
    print(f"\nShape: {data.shape}")
    print("\nSummary statistics:")
    print(data.describe().round(2))
    print("\nClass distribution:")
    print(data["passed"].value_counts().sort_index())
    data.describe().to_csv(OUTPUT_DIR / "summary_statistics.csv")


def create_static_plots(data):
    """Create Matplotlib and Seaborn visualizations."""
    sns.set_theme(style="whitegrid")

    plt.figure(figsize=(8, 5))
    plt.scatter(data["study_hours"], data["assignment_score"], c=data["passed"], cmap="coolwarm", alpha=0.7)
    plt.xlabel("Study Hours")
    plt.ylabel("Assignment Score")
    plt.title("Study Hours vs Assignment Score")
    plt.colorbar(label="Passed (0/1)")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "matplotlib_scatter.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.boxplot(data=data, x="passed", y="attendance", hue="passed", palette="Set2", legend=False)
    plt.title("Attendance Distribution by Result")
    plt.xlabel("Passed")
    plt.ylabel("Attendance (%)")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "seaborn_boxplot.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 6))
    sns.heatmap(data.corr(numeric_only=True), annot=True, cmap="vlag", center=0, fmt=".2f")
    plt.title("Feature Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "seaborn_heatmap.png", dpi=150)
    plt.close()


def create_interactive_plot(data):
    """Create a dynamic HTML visualization with Plotly."""
    try:
        import plotly.express as px
    except ImportError:
        print("Plotly is not installed; skipping interactive chart.")
        return
    figure = px.scatter(
        data,
        x="study_hours",
        y="assignment_score",
        size="attendance",
        color=data["passed"].map({0: "Failed", 1: "Passed"}),
        hover_data=["sleep_hours", "attendance"],
        title="Interactive Student Performance Explorer",
        labels={"color": "Result"},
    )
    figure.write_html(OUTPUT_DIR / "interactive_student_plot.html")


def train_model(data):
    """Train and evaluate a scikit-learn classification pipeline."""
    features = ["study_hours", "attendance", "assignment_score", "sleep_hours"]
    x_train, x_test, y_train, y_test = train_test_split(
        data[features], data["passed"], test_size=0.2, random_state=42, stratify=data["passed"]
    )
    model = Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", RandomForestClassifier(n_estimators=150, random_state=42)),
    ])
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    accuracy = accuracy_score(y_test, predictions)
    print("\n--- Scikit-learn Model Evaluation ---")
    print(f"Accuracy: {accuracy:.2%}")
    print(classification_report(y_test, predictions, target_names=["Failed", "Passed"]))

    matrix = confusion_matrix(y_test, predictions)
    plt.figure(figsize=(5, 4))
    sns.heatmap(matrix, annot=True, fmt="d", cmap="Blues", cbar=False)
    plt.title("Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "confusion_matrix.png", dpi=150)
    plt.close()
    return model, accuracy


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)
    data = create_dataset()
    data.to_csv(OUTPUT_DIR / "student_performance.csv", index=False)
    analyze_data(data)
    create_static_plots(data)
    create_interactive_plot(data)
    _, accuracy = train_model(data)
    print(f"\nPipeline complete. Accuracy: {accuracy:.2%}")
    print(f"Results saved in: {OUTPUT_DIR.resolve()}")
    print("\nGenerated visualizations:")
    for filename in (
        "matplotlib_scatter.png",
        "seaborn_boxplot.png",
        "seaborn_heatmap.png",
        "confusion_matrix.png",
        "interactive_student_plot.html",
    ):
        print(f"- {OUTPUT_DIR / filename}")
    if "--show" in sys.argv:
        for filename in (
            "matplotlib_scatter.png",
            "seaborn_boxplot.png",
            "seaborn_heatmap.png",
            "confusion_matrix.png",
            "interactive_student_plot.html",
        ):
            webbrowser.open((OUTPUT_DIR / filename).resolve().as_uri())


if __name__ == "__main__":
    main()
