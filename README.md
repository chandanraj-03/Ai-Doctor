# 🏥 Medical Symptom Analyzer

A professional, AI-powered medical symptom analysis application built with Streamlit and Machine Learning. This educational tool demonstrates the application of Support Vector Machine (SVM) algorithms in healthcare diagnostics.

## 📋 Table of Contents

- [Features](#features)
- [Demo](#demo)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [How It Works](#how-it-works)
- [Dataset](#dataset)
- [Screenshots](#screenshots)
- [Disclaimer](#disclaimer)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

### 🔍 Core Features
- **Intelligent Symptom Analysis**: ML-powered disease prediction from symptoms
- **Multi-Symptom Support**: Select up to 10 symptoms for accurate diagnosis
- **Confidence Scoring**: Visual gauge showing prediction confidence levels
- **Risk Assessment**: Automatic severity-based risk level evaluation
- **Top 3 Predictions**: Alternative diagnoses with confidence percentages

### 📊 Advanced Features
- **Diagnosis History**: Track and review past health checks
- **Usage Statistics**: Visual charts showing symptom usage patterns
- **History Filtering**: Filter by disease or risk level
- **Export Functionality**: Download diagnosis reports as text or CSV
- **Recently Used Symptoms**: Quick-select for repeated diagnoses
- **Disease Encyclopedia**: Browse comprehensive disease database

### 🎨 UI/UX Features
- **Modern Glassmorphism Design**: Professional medical aesthetic
- **Responsive Layout**: Optimized for all screen sizes
- **Interactive Visualizations**: Plotly-powered charts and gauges
- **Color-Coded Risk Levels**: 🟢 Low, 🟡 Medium, 🔴 High
- **Smooth Animations**: Enhanced user experience

## 🚀 Demo

The application includes 5 main pages:
1. **Home** - Welcome page with project information
2. **Symptom Checker** - Main diagnosis interface
3. **History** - View and analyze past diagnoses
4. **Disease Encyclopedia** - Browse disease information
5. **About** - Technical details and documentation

## 💻 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup Instructions

1. **Clone the repository**
```bash
git clone <https://github.com/chandanraj-03/Ai-Doctor>
cd med
```


2. **Install required packages**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
streamlit run app.py
```

4. **Open in browser**
The app will automatically open at `http://localhost:8501`

## 📖 Usage

### Running a Diagnosis

1. Navigate to the **Symptom Checker** page
2. Select your symptoms from the dropdown (up to 10)
3. Optionally, fill in additional information (age, gender, duration)
4. Click **🔍 Analyze Symptoms**
5. View your diagnosis results including:
   - Predicted disease
   - Confidence level
   - Risk assessment
   - Precautions
   - Medications
   - Diet recommendations
   - Exercise suggestions
6. Download the diagnosis report if needed

### Viewing History

1. Go to the **History** page
2. View statistics and symptom usage charts
3. Filter by disease or risk level
4. Export history as CSV
5. Clear history when needed

### Browsing Diseases

1. Open the **Disease Encyclopedia**
2. Search for specific diseases
3. Sort alphabetically (A-Z or Z-A)
4. View comprehensive disease information

## 📁 Project Structure

```
med/
├── app.py                      # Main Streamlit application
├── config.py                   # Configuration settings and constants
├── utils.py                    # Utility functions
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── svc.pkl                     # Trained SVM model
├── dataset/                    # Data files
│   ├── Training.csv           # Training dataset
│   ├── Training_Augmented.csv # Augmented training data
│   ├── description.csv        # Disease descriptions
│   ├── diets.csv             # Diet recommendations
│   ├── medications.csv       # Medication information
│   ├── precautions_df.csv    # Precautionary measures
│   ├── symtoms_df.csv        # Symptoms data
│   ├── Symptom-severity.csv  # Symptom severity weights
│   └── workout_df.csv        # Exercise recommendations
├── augment_data.py            # Data augmentation script
└── retrain_model.py           # Model retraining script
```

## 🛠️ Technologies Used

### Frontend
- **Streamlit** - Web application framework
- **Plotly** - Interactive visualizations
- **Custom CSS** - Modern UI styling

### Backend
- **Python 3.8+** - Core programming language
- **scikit-learn** - Machine learning library
- **Pandas** - Data manipulation
- **NumPy** - Numerical computing

### Machine Learning
- **Algorithm**: Support Vector Machine (SVM)
- **Features**: Binary symptom vectors (132 symptoms)
- **Classes**: 41 diseases
- **Accuracy**: 85%+ on test data

## 🔬 How It Works

### 1. Symptom Input
User selects symptoms from a comprehensive database of 132 possible symptoms.

### 2. Feature Engineering
Selected symptoms are converted into a binary feature vector where:
- 1 = symptom present
- 0 = symptom absent

### 3. ML Prediction
The trained SVM model analyzes the feature vector and predicts:
- Primary disease
- Confidence score
- Alternative diagnoses

### 4. Risk Assessment
Severity scores are calculated from symptom weights:
- **Low Risk** (🟢): < 30% severity
- **Medium Risk** (🟡): 30-60% severity
- **High Risk** (🔴): > 60% severity

### 5. Recommendations
The system retrieves:
- Disease description
- Precautionary measures
- Medication suggestions
- Diet recommendations
- Exercise guidelines

## 📊 Dataset

The application uses medical datasets containing:
- **Training Samples**: 4,920 records (original + augmented)
- **Symptoms**: 132 unique symptoms
- **Diseases**: 41 different conditions
- **Severity Weights**: Evidence-based symptom severity scores

**Data Sources**: Compiled from publicly available health resources for educational purposes.

## ⚠️ Disclaimer

**IMPORTANT**: This application is for **educational and informational purposes only**. 

- ❌ NOT a substitute for professional medical advice
- ❌ NOT intended for medical diagnosis or treatment
- ❌ NOT a replacement for consulting healthcare professionals

**Always seek the advice of your physician or other qualified health provider** with any questions you may have regarding a medical condition.


## 👥 Contributing

Contributions are welcome!


---

**Made with ❤️ by Chandan Raj**
*Educational Project - Not for Medical Use*
