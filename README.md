# 🧩 Customer Segmentation using K-Means Clustering

Dette prosjektet demonstrerer hvordan man kan segmentere kunder basert på alder, inntekt og kjøpsatferd ved hjelp av **K-Means clustering** i Python.

Prosjektet er laget for å vise forståelse av:
- **Databehandling og skalering**
- **Usupervisert læring (clustering)**
- **Elbow-metoden** for valg av antall klustre
- **Visualisering og innsiktsformidling**

---

## 📊 Datasett

Datasettet er hentet fra Kaggle:  
**Mall Customers Dataset**  
Hver rad representerer en kunde med følgende kolonner:

| Kolonne | Forklaring |
|----------|-------------|
| `CustomerID` | Unik kunde-ID |
| `Gender` | Kjønn |
| `Age` | Alder |
| `Annual Income (k$)` | Årlig inntekt i tusen dollar |
| `Spending Score (1-100)` | Poeng gitt av butikken basert på kjøpsvaner |

---

## ⚙️ Teknologier brukt
- Python 3.10+
- Pandas, NumPy
- Scikit-learn
- Seaborn, Matplotlib
- Joblib

---

## 🧠 Prosess

1. **Databehandling:**  
   - Laster og renser kundedata  
   - Standardiserer numeriske variabler (`Age`, `Income`, `Spending Score`)

2. **Elbow-metode:**  
   - Kjører K-Means for K = 1–10  
   - Plotter “inertia”-verdier for å finne knekkpunktet

3. **Modellering:**  
   - Trener K-Means-modell med valgt antall klustre (typisk 5)
   - Lagrer modellen som `.joblib` for videre bruk

4. **Visualisering:**  
   - Lager scatter plot av kundene (fargekodet etter cluster)
   - Lagrer resultater og figurer i `reports/`

---

## 🗂️ Prosjektstruktur

```text
customer-segmentation/
│
├─ README.md
├─ requirements.txt
├─ .gitignore
│
├─ data/
│  ├─ raw/
│  │  └─ Mall_Customers.csv
│  └─ processed/
│
├─ notebooks/
│
├─ src/
│  ├─ __init__.py
│  ├─ utils.py
│  └─ train_kmeans.py
│
├─ models/
│  ├─ kmeans_model.joblib
│  └─ scaler.joblib
│
└─ reports/
   ├─ clustered_customers.csv
   └─ figures/
      ├─ elbow_method.png
      └─ cluster_plot.png
