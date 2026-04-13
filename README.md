# 🏥 Medical Disease Prediction System - Streamlit Application

A comprehensive machine learning application for predicting medical diseases based on patient symptoms and vital signs using Streamlit.

## 📋 Table of Contents
- [Features](#features)
- [System Requirements](#system-requirements)
- [Installation](#installation)
- [Project Structure](#project-structure)
- [Dataset Format](#dataset-format)
- [Usage Guide](#usage-guide)
- [Model Information](#model-information)
- [Troubleshooting](#troubleshooting)

## ✨ Features

### 🎯 Core Functionality
- **Dual Model Training**: Automatically trains both Decision Tree and Random Forest models
- **Smart Model Selection**: Automatically uses the best performing model for predictions
- **Interactive Disease Prediction**: Real-time prediction with confidence scores
- **Patient Data Input**: User-friendly form for entering patient information

### 📊 Dashboard & Visualization
- **Model Performance Dashboard**: Compare model accuracies and metrics
- **Comprehensive EDA**: 
  - Age, Gender, and Disease distributions
  - Severity analysis
  - Vital signs correlation matrix
  - Disease-specific vital sign analysis

### 📈 Model Evaluation
- **Confusion Matrix**: Visual representation of model predictions
- **Classification Reports**: Detailed precision, recall, F1-score metrics
- **Feature Importance**: Top 15 most important features analysis
- **Disease Probabilities**: Detailed probability distribution for all disease classes

### 📱 User Interface
- **Intuitive Layout**: 5-tab interface for different functionalities
- **Real-time Processing**: Instant predictions and analysis
- **Professional Styling**: Clean, modern design with custom CSS

## 🔧 System Requirements

- **Python**: 3.8 or higher
- **RAM**: Minimum 4GB (8GB recommended)
- **Disk Space**: 500MB free space
- **OS**: Windows, macOS, or Linux

## 📦 Installation

### Step 1: Clone or Download the Project
```bash
# If using git
git clone <repository-url>
cd medical-disease-prediction

# Or simply download the files to a folder
```

### Step 2: Create a Virtual Environment (Recommended)

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

## 📁 Project Structure

```
medical-disease-prediction/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── README.md                       # This file
└── sample_data/
    └── sample_disease_data.csv     # Sample dataset for testing
```

## 📊 Dataset Format

Your CSV dataset should contain the following columns:

| Column | Type | Description | Example |
|--------|------|-------------|---------|
| Patient_ID | String | Unique patient identifier | P001 |
| Age | Integer | Patient age in years | 35 |
| Gender | String | Male or Female | Male |
| Blood_Pressure_mmHg | String | Systolic/Diastolic format | 120/80 |
| Heart_Rate_bpm | Integer | Heart rate in beats per minute | 75 |
| Body_Temperature_C | Float | Body temperature in Celsius | 37.0 |
| Oxygen_Saturation_% | Integer | SpO2 percentage | 98 |
| Symptom_1 | String | Primary symptom | Fever |
| Symptom_2 | String | Secondary symptom | Cough |
| Symptom_3 | String | Tertiary symptom | Fatigue |
| Diagnosis | String | Disease/Condition | Pneumonia |
| Severity | String | Low, Medium, High | High |
| Treatment_Plan | String | Treatment description | Antibiotics |

### Sample Data Format:
```csv
Patient_ID,Age,Gender,Blood_Pressure_mmHg,Heart_Rate_bpm,Body_Temperature_C,Oxygen_Saturation_%,Symptom_1,Symptom_2,Symptom_3,Diagnosis,Severity,Treatment_Plan
P001,35,Male,120/80,75,37.0,98,Fever,Cough,Fatigue,Pneumonia,High,Antibiotics
P002,42,Female,135/85,88,38.5,96,Chest Pain,Shortness of breath,Dizziness,Heart Disease,High,Medication
P003,28,Male,110/70,70,36.8,99,Headache,Nausea,Fatigue,Influenza,Medium,Rest and Hydration
```

## 🚀 Usage Guide

### Starting the Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

### Step-by-Step Usage

#### 1. **Upload Dataset**
   - Click on the file uploader in the sidebar
   - Select your CSV file containing patient data
   - Click "Process & Train Model" button

#### 2. **Training Phase** (Automatic)
   - Data will be preprocessed automatically
   - Both Decision Tree and Random Forest models will be trained
   - Models will be evaluated on the test set
   - Best model will be selected

#### 3. **Making Predictions** (Tab: 🔮 Make Prediction)
   - **Patient Information Section**:
     - Enter patient age (0-120)
     - Select gender from dropdown
     - Input blood pressure (Systolic & Diastolic)
   
   - **Medical Vitals Section**:
     - Enter heart rate (40-200 bpm)
     - Input body temperature (35-42°C)
     - Enter oxygen saturation (50-100%)
     - Select severity level
   
   - **Symptoms Selection**:
     - Select one or more symptoms from the list
     - Available symptoms: Fever, Cough, Shortness of breath, Chest Pain, etc.
   
   - Click "🎯 Predict Disease" button
   - View predicted disease with confidence percentage
   - Analyze probability distribution across all disease classes

#### 4. **Data Analysis** (Tab: 📊 Data Analysis)
   - View age distribution histogram
   - See gender distribution pie chart
   - Analyze disease frequency
   - Check severity levels
   - Examine feature correlations
   - Compare vital signs across diseases

#### 5. **Model Performance** (Tab: 📉 Model Performance)
   - View confusion matrices for both models
   - Read detailed classification reports
   - Analyze feature importance ranking
   - Compare model accuracies

#### 6. **Dashboard** (Tab: 📊 Dashboard)
   - Quick overview of model accuracies
   - Dataset statistics
   - Model comparison visualization

## 🤖 Model Information

### Decision Tree Classifier
- **Type**: Single decision tree
- **Max Depth**: 10
- **Best For**: Interpretability
- **Pros**: Easy to understand, fast predictions
- **Cons**: May overfit, less accurate than ensemble methods

### Random Forest Classifier
- **Type**: Ensemble learning (100 trees)
- **Max Depth**: 15 per tree
- **Best For**: Accuracy
- **Pros**: Higher accuracy, handles feature importance well
- **Cons**: More complex, slower training

### Feature Engineering
- **Health Index**: `Heart_Rate + Temperature - Oxygen_Saturation`
- **Encoding**: 
  - One-hot encoding for symptoms
  - Label encoding for categorical variables
  - Proper train-test splitting (80/20)

## 🔍 Troubleshooting

### Issue: "No module named 'streamlit'"
**Solution:**
```bash
pip install streamlit
# Or reinstall all requirements
pip install -r requirements.txt
```

### Issue: "CSV file not loading"
**Solution:**
1. Ensure CSV file has all required columns
2. Check for special characters or encoding issues
3. Try opening the file in a text editor to verify format
4. Ensure column names match exactly (case-sensitive)

### Issue: "Models not training"
**Solution:**
1. Verify dataset has at least 100 rows
2. Check if "Diagnosis" column exists
3. Look for missing or invalid values
4. Ensure numeric columns contain numbers

### Issue: "Port 8501 already in use"
**Solution:**
```bash
# Use a different port
streamlit run app.py --server.port 8502
```

### Issue: "Application runs slowly"
**Solution:**
1. Use a smaller dataset initially
2. Increase system RAM
3. Close other applications
4. Update libraries: `pip install --upgrade -r requirements.txt`

## 📈 Performance Metrics

The application calculates and displays:
- **Accuracy**: Overall correct predictions percentage
- **Precision**: Correct positive predictions rate
- **Recall**: True positive rate
- **F1-Score**: Harmonic mean of precision and recall
- **Confusion Matrix**: TP, TN, FP, FN breakdown

## 🎨 UI Components

### Dashboard Tab
- Model accuracy cards
- Dataset statistics
- Model comparison bar chart

### Prediction Tab
- Patient information input form
- Medical vitals input section
- Symptoms multi-select
- Prediction results display
- Disease probability bar chart

### Data Analysis Tab
- Age distribution histogram
- Gender distribution pie chart
- Disease frequency bar chart
- Severity distribution
- Correlation heatmap
- Vital signs box plots by disease

### Model Performance Tab
- Confusion matrices (both models)
- Classification reports table
- Feature importance bar chart

### About Tab
- System information
- Technology stack details
- Usage instructions

## 🔐 Data Privacy

- All data is processed locally on your machine
- No data is sent to external servers
- Uploaded files are temporarily stored and can be deleted manually
- No data logging or tracking is performed

## 📝 Notes

- Always validate predictions with medical professionals
- This tool is for educational and support purposes only
- Do not use as a substitute for professional medical diagnosis
- Ensure dataset quality for better predictions
- More data = Better model performance

## 🤝 Contributing

To improve this project:
1. Test with different datasets
2. Suggest new features
3. Report bugs and issues
4. Recommend model improvements

## 📄 License

This project is open-source and available for educational use.

## 🆘 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review the README carefully
3. Check dataset format requirements
4. Verify all dependencies are installed correctly

## 🎯 Future Enhancements

Potential improvements for future versions:
- Add more ML models (SVM, XGBoost, Neural Networks)
- Implement model comparison visualization
- Add patient history tracking
- Export prediction reports
- Add data validation warnings
- Implement cross-validation
- Add hyperparameter tuning
- Database integration for patient records

---

**Version**: 1.0  
**Last Updated**: 2024  
**Status**: Production Ready ✅

Enjoy using the Medical Disease Prediction System! 🏥
