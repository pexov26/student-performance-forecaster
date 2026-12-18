# 🎓 Student Performance Forecaster

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://student-performance-forecaster-fp79egyyurnuldzz828xye.streamlit.app/)

**Live Demo:** [Click here to view the dashboard](https://student-performance-forecaster-fp79egyyurnuldzz828xye.streamlit.app/)

## 📌 Project Overview
The Student Performance Forecaster is an interactive, end-to-end **Machine Learning + Streamlit** web application that predicts a student's exam score from daily lifestyle inputs. It combines real-time inference, performance tiering, attendance/eligibility signals, and exploratory dashboards over a synthetic dataset of **30,000 student records**.

The repository also includes a separate **research notebook + dataset** analyzing productivity/distraction patterns (20,000 records) under `research/`.

## 🚀 Key Features (as implemented)
- **Real-time exam score prediction:** Random Forest Regressor predicts `Exam_Score` from `Study_Hours_Daily`, `Sleep_Hours_Daily`, and `Phone_Usage_Hours_Daily`.
- **Performance tiering:** Categorizes scores into `Poor`, `Below Average`, `Average`, and `Toppers` (score bins).
- **Eligibility pipeline:** Attendance-based status flags (`Eligible`, `Warning`, `Fine Required`) and eligibility/attendance visualizations.
- **Interactive EDA dashboard:** Grade distribution, phone-usage impact, productivity/AI-tool deep dive, and performance-mix charts (Plotly/Streamlit).
- **Reproducible data & training scripts:** Dataset generator (`data/generate_dataset.py`) and training pipeline (`src/train_model.py`).

## ✅ Problems Solved

### ML / analytics problem
- **Predict academic outcomes from habits:** estimates exam performance from study, sleep, and phone usage to make habit impact visible.
- **Turn raw student metrics into decisions:** combines prediction with tiering and attendance-eligibility views for actionable student monitoring.
- **Explain patterns, not just predict:** dashboard charts show how phone usage, productivity, and AI-tool usage relate to performance tiers.

### Technical / deployment fixes (from git history)
- **Absolute data/model paths for deployment:** fixed loading failures by resolving `data/` and `models/` paths from `app.py` location (`58f0861`).
- **Model packaging for cloud deploy:** trained and saved a compressed Random Forest model with `joblib.dump(..., compress=3)` (`0500ba3`, `dcf7fed`).
- **Streamlit UI compatibility:** updated deprecated width parameters to current Streamlit usage (`0a0a917`).
- **Feature-name consistency:** restored/kept expected `Sleep_Hours_Daily` input schema (`0cdd2d9`).

## 📚 Research Resource (Productivity & Distraction Analysis)
The `research/` folder contains a separate EDA project (not used by the live forecaster app):

- **Notebook:** [`research/productivity_analysis.ipynb`](./research/productivity_analysis.ipynb)
- **Dataset:** [`research/student_productivity_distraction_dataset_20000.csv`](./research/student_productivity_distraction_dataset_20000.csv) (20,000 rows × 18 columns)

**Research dataset schema (high level):** demographics (`age`, `gender`), habits (`study_hours_per_day`, `sleep_hours`, `phone_usage_hours`, `social_media_hours`, `youtube_hours`, `gaming_hours`, `breaks_per_day`, `coffee_intake_mg`, `exercise_minutes`), outcomes/indicators (`assignments_completed`, `attendance_percentage`, `stress_level`, `focus_score`, `final_grade`, `productivity_score`).

**Key findings (from the notebook):**
- Study hours show a positive relationship with productivity/final outcomes.
- Higher distraction (phone/social/media/gaming usage) is associated with lower productivity.
- Focus and sleep positively influence performance.
- High-performing students show more disciplined habit patterns (segmentation/grouped analysis).

## 🧠 Skills Learned
- End-to-end ML workflow: data generation, feature selection, train/test split, Random Forest training, evaluation, and model serialization.
- Building interactive ML apps with Streamlit (sidebar inputs, real-time inference, KPI/cards, charts).
- Data analysis & visualization with Pandas/Plotly (and Matplotlib/Seaborn in research EDA).
- Practical deployment debugging (path resolution, dependency/runtime issues, Streamlit API changes, model artifact handling).
- Repository structuring: separating deployed app assets from research resources.

## 🛠️ Tools & Libraries Used
**Core app / ML (root `requirements.txt`):**
- `streamlit`
- `pandas`
- `numpy`
- `plotly`
- `scikit-learn`
- `joblib`

**Research EDA:**
- `matplotlib`
- `seaborn`

**Project assets:**
- Model: `models/student_rf_model.pkl` (joblib-serialized Random Forest; compressed)
- Forecaster dataset: `data/ultimate_student_metrics_30k.csv` (30,000 rows × 11 columns)
- Research dataset: `research/student_productivity_distraction_dataset_20000.csv` (20,000 rows × 18 columns)

## 📁 Project Structure
```text
student-performance-forecaster/
├── app.py                                 # Streamlit entry point (loads data/model, renders dashboard)
├── data/
│   ├── generate_dataset.py                # Synthetic 30k dataset generator
│   └── ultimate_student_metrics_30k.csv   # Forecaster dataset (30k rows)
├── models/
│   └── student_rf_model.pkl               # Trained Random Forest model (joblib, compressed)
├── notebooks/
│   └── 01_EDA_and_CrossFiltering.ipynb    # Forecaster EDA notebook
├── research/
│   ├── productivity_analysis.ipynb         # Productivity/distraction EDA (20k dataset)
│   └── student_productivity_distraction_dataset_20000.csv
├── src/
│   ├── charts_and_metrics.py              # Plotly charts / dashboard sections
│   ├── model_inference.py                 # Model loading + prediction
│   ├── train_model.py                     # Training/evaluation pipeline
│   └── ui_filters.py                      # Sidebar inputs/UI
├── .gitignore
├── requirements.txt
└── README.md
```

## 💻 Local Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/pexov26/student-performance-forecaster.git
   cd student-performance-forecaster
   ```

2. **(Optional) Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows: .venv\Scripts\activate
   # macOS/Linux: source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Streamlit app:**
   ```bash
   streamlit run app.py
   ```

### Optional: regenerate data / retrain model
Run from the repository root:
```bash
python data/generate_dataset.py
python src/train_model.py
```

## 🔮 Future Upgrades
- **Use attendance in prediction (or clarify UI):** currently attendance affects sidebar eligibility but is not an input to the ML model.
- **Add model evaluation artifacts:** persist metrics (MAE/RMSE/R²), feature importance, and validation plots in the repo/app.
- **Improve model portability:** consider a smaller/lightweight model artifact or hosted model storage strategy (current pickle is ~38 MB).
- **Unify naming & cleanup:** fix minor inconsistencies (e.g., unused imports, generator output path) and add basic tests/linting.
- **Expand research integration:** add a small comparison note linking productivity/distraction insights to forecaster feature design.
