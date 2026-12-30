# ScamGuard 🛡️

### Bilingual Myanmar–English Scam Detection System

ScamGuard is an experimental scam detection application designed to identify potentially fraudulent messages written in English, Burmese, or a mixture of both languages.

The system combines rule-based detection, machine learning, and knowledge graph visualization to provide explainable scam analysis.

## Features

- **Bilingual Detection:** Analyzes English, Burmese, and mixed-language messages.
- **Rule-Based Detection:** Identifies suspicious keywords and scam-related patterns.
- **Machine Learning:** Uses character-level TF-IDF and Logistic Regression.
- **Hybrid Detection:** Combines rule-based and machine learning scores.
- **Risk Classification:** Categorizes messages into Low, Medium, and High Risk.
- **Explainable Results:** Displays detected suspicious patterns.
- **Knowledge Graph:** Visualizes relationships between detected scam indicators.
- **Interactive Web Interface:** Built with Streamlit.

## Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- TF-IDF
- Logistic Regression
- NetworkX
- PyVis
- Joblib

## System Architecture

1. **Message Input:** Users enter English, Burmese, or mixed-language messages.
2. **Rule-Based Detection:** Checks messages against predefined scam detection rules.
3. **Machine Learning:** Uses a trained classification model to estimate scam probability.
4. **Hybrid Risk Assessment:** Combines rule-based and machine learning scores.
5. **Knowledge Graph:** Visualizes suspicious patterns and their relationships.
6. **Result Display:** Shows the final risk score, risk level, and detection evidence.

## Project Structure

```text
ScamGuard/
│
├── app.py
├── detector.py
├── rules.py
├── hybrid_detector.py
├── knowledge_graph.py
│
├── train_ml_model.py
├── test_detector.py
├── test_graph.py
├── test_new_model.py
│
├── models/
│   └── scam_ml_model.pkl
│
├── requirements.txt
├── README.md
└── .gitignore
```

Note: The trained model file is excluded from GitHub and must be generated locally.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/SaungWadiZan/ScamGuard.git
cd ScamGuard
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Train the machine learning model

```bash
python train_ml_model.py
```

The trained model will be saved inside the `models/` directory.

### 6. Run ScamGuard

```bash
streamlit run app.py
```

The application will open in your web browser.

## Model Evaluation

The machine learning model was trained using 250 manually prepared message examples.

An internal train-test evaluation produced:

- Accuracy: approximately 93.65%
- Classification method: Character-level TF-IDF with Logistic Regression.

The model was also tested using additional English, Burmese, and mixed-language example messages.

**Evaluation limitation:** The dataset is relatively small and manually prepared. These results do not establish real-world detection accuracy. Testing with larger, independent datasets is necessary.

## Limitations

- Currently focuses on text-based scam detection.
- Detection depends on the quality of predefined rules and training examples.
- New or unfamiliar scam techniques may not be detected.
- Risk scores are experimental and are not calibrated probabilities.
- A low-risk result does not guarantee that a message is safe.

## Future Improvements

- Expand the Burmese and English training datasets.
- Improve detection of code-switched scam messages.
- Add OCR for scam detection from screenshots.
- Explore speech-to-text for suspicious voice messages.
- Expand the scam pattern knowledge graph.
- Improve model evaluation using independent datasets.

## Disclaimer

ScamGuard is an educational and experimental Knowledge Engineering project. It is not a production-grade security service. Users should independently verify suspicious messages and should not rely solely on this application to determine whether a message is safe.
