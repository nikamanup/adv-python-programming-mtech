# Data Science and Machine Learning Pipeline Report

## Objective

**Comprehensive Project: Data Science and Machine Learning Pipeline**

Create a Data Science and Machine Learning Pipeline using Python that demonstrates the following concepts:

- Usage of NumPy for numerical data manipulation.
- Usage of Pandas for data analysis.
- Matplotlib for Python plotting.
- Seaborn for statistical plots.
- Interactive dynamic visualizations.
- Scikit-learn for machine learning.

## Problem Statement

Raw student-performance data is difficult to understand without structured analysis and visualization. Educators and analysts need to identify patterns in study hours, attendance, assignments, and sleep, and estimate whether a student is likely to pass. The proposed solution is a reproducible Python pipeline that prepares data, explores relationships, creates visualizations, trains a classification model, and evaluates its predictions.

## Project File

data_science_ml_pipeline.py

## Libraries Used

| Library | Purpose |
|---|---|
| NumPy | Numerical transformations and array operations |
| Pandas | DataFrames, statistics, filtering, and CSV export |
| Matplotlib | Static plots and confusion matrix |
| Seaborn | Box plots, heatmaps, and statistical graphics |
| Plotly | Interactive HTML visualization |
| Scikit-learn | Preprocessing, model training, and evaluation |

## Pipeline Steps

1. Generate a reproducible synthetic student-performance dataset.
2. Transform values using NumPy.
3. Analyze the data with Pandas.
4. Create Matplotlib and Seaborn plots.
5. Generate an interactive Plotly chart.
6. Split data into training and testing sets.
7. Scale features using StandardScaler.
8. Train a RandomForestClassifier.
9. Evaluate accuracy, classification results, and the confusion matrix.

## High-Level Design Diagram

```mermaid
flowchart LR
    DG[Data Generation] --> NP[NumPy Transformation]
    NP --> PD[Pandas DataFrame]
    PD --> V[Matplotlib, Seaborn, Plotly]
    PD --> S[Train/Test Split]
    S --> SC[StandardScaler]
    SC --> RF[Random Forest Classifier]
    RF --> EV[Accuracy and Evaluation]
    EV --> CM[Confusion Matrix]
```

## Data Lifecycle Diagram

```mermaid
flowchart TD
    Input[Generated student data] --> Clean[NumPy transformation]
    Clean --> Explore[Pandas analysis]
    Explore --> Visualize[Static and interactive plots]
    Explore --> Split[Train/test split]
    Split --> Train[Scale and train model]
    Train --> Predict[Make predictions]
    Predict --> Evaluate[Accuracy, report, confusion matrix]
    Evaluate --> Output[CSV, PNG, and HTML outputs]
```

## Model Evaluation Flow

```mermaid
sequenceDiagram
    Pipeline->>Dataset: Load features and target
    Pipeline->>Splitter: Create train and test sets
    Splitter-->>Pipeline: Return datasets
    Pipeline->>Model: Fit Random Forest
    Model-->>Pipeline: Return predictions
    Pipeline->>Metrics: Calculate accuracy and report
    Metrics-->>Pipeline: Create confusion matrix
```

## Generated Files

The program creates an ml_pipeline_output directory containing student_performance.csv, summary_statistics.csv, static PNG charts, confusion_matrix.png, and interactive_student_plot.html.

## Installation and Execution

From the workspace root, install the dependencies:

    pip install -r data_science_ml_project/requirements-ml-pipeline.txt

Run the pipeline:

    python3 data_science_ml_project/data_science_ml_pipeline.py

To automatically open the generated plots after the pipeline finishes, run:

    python3 data_science_ml_project/data_science_ml_pipeline.py --show

The program prints model accuracy and a classification report in the terminal.

## Output Screenshots and Visualizations

### Matplotlib Scatter Plot

![Study hours and assignment score](ml_pipeline_output/matplotlib_scatter.png)

### Seaborn Box Plot

![Attendance distribution by result](ml_pipeline_output/seaborn_boxplot.png)

### Seaborn Correlation Heatmap

![Feature correlation heatmap](ml_pipeline_output/seaborn_heatmap.png)

### Machine Learning Confusion Matrix

![Model confusion matrix](ml_pipeline_output/confusion_matrix.png)

### Interactive Visualization

[Open the interactive Plotly student-performance visualization](ml_pipeline_output/interactive_student_plot.html)

## Conclusion

This project demonstrates an end-to-end data science workflow combining data preparation, analysis, static and interactive visualization, machine-learning development, and quantitative evaluation.
