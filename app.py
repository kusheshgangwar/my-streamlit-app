import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pickle
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, roc_auc_score
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="🏥 Medical Disease Prediction",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {background-color: #f8f9fa;}
    .stTabs [data-baseweb="tab-list"] button [data-testid="stMarkdownContainer"] p {font-size: 1.1rem; font-weight: 600;}
    .metric-card {background-color: #fff; padding: 20px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);}
    </style>
    """, unsafe_allow_html=True)

# Global variables for model and preprocessing
if 'model' not in st.session_state:
    st.session_state.model = None
if 'X' not in st.session_state:
    st.session_state.X = None
if 'y' not in st.session_state:
    st.session_state.y = None
if 'data' not in st.session_state:
    st.session_state.data = None
if 'label_encoders' not in st.session_state:
    st.session_state.label_encoders = {}
if 'symptom_columns' not in st.session_state:
    st.session_state.symptom_columns = []


def load_and_preprocess_data(file_path):
    """Load and preprocess the dataset"""
    try:
        data = pd.read_csv(file_path)
        st.session_state.data = data.copy()
        
        # Data cleaning
        data = data.drop(["Patient_ID", "Treatment_Plan"], axis=1, errors='ignore')
        
        # Split Blood Pressure
        if "Blood_Pressure_mmHg" in data.columns:
            data[['Systolic_BP','Diastolic_BP']] = data['Blood_Pressure_mmHg'].str.split('/', expand=True)
            data['Systolic_BP'] = data['Systolic_BP'].astype(int)
            data['Diastolic_BP'] = data['Diastolic_BP'].astype(int)
            data = data.drop("Blood_Pressure_mmHg", axis=1)
        
        # Feature Engineering
        data["Health_Index"] = (
            data["Heart_Rate_bpm"] +
            data["Body_Temperature_C"] -
            data["Oxygen_Saturation_%"]
        )
        
        # One-hot encode symptoms
        symptom_cols = [col for col in data.columns if col.startswith('Symptom_')]
        data = pd.get_dummies(data, columns=symptom_cols)
        st.session_state.symptom_columns = [col for col in data.columns if col.startswith('Symptom_')]
        
        # Label Encoding
        le_gender = LabelEncoder()
        le_diagnosis = LabelEncoder()
        le_severity = LabelEncoder()
        
        data["Gender"] = le_gender.fit_transform(data["Gender"])
        data["Diagnosis"] = le_diagnosis.fit_transform(data["Diagnosis"])
        data["Severity"] = le_severity.fit_transform(data["Severity"])
        
        st.session_state.label_encoders = {
            'Gender': le_gender,
            'Diagnosis': le_diagnosis,
            'Severity': le_severity
        }
        
        return data
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None


def train_models(X, y):
    """Train both Decision Tree and Random Forest models"""
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Decision Tree
    dt_model = DecisionTreeClassifier(random_state=42, max_depth=10)
    dt_model.fit(X_train, y_train)
    dt_pred = dt_model.predict(X_test)
    dt_accuracy = accuracy_score(y_test, dt_pred)
    
    # Random Forest
    rf_model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=15)
    rf_model.fit(X_train, y_train)
    rf_pred = rf_model.predict(X_test)
    rf_accuracy = accuracy_score(y_test, rf_pred)
    
    # Select best model
    best_model = rf_model if rf_accuracy >= dt_accuracy else dt_model
    
    return {
        'dt_model': dt_model,
        'rf_model': rf_model,
        'best_model': best_model,
        'X_train': X_train,
        'X_test': X_test,
        'y_train': y_train,
        'y_test': y_test,
        'dt_accuracy': dt_accuracy,
        'rf_accuracy': rf_accuracy,
        'dt_pred': dt_pred,
        'rf_pred': rf_pred
    }


def main():
    # Sidebar
    with st.sidebar:
        st.title("🏥 Medical Disease Predictor")
        st.markdown("---")
        
        # File Upload
        st.subheader("📁 Dataset Configuration")
        uploaded_file = st.file_uploader("Upload CSV Dataset", type="csv")
        
        if uploaded_file is not None:
            # Save uploaded file temporarily
            temp_path = "temp_disease_data.csv"
            with open(temp_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            if st.button("🚀 Process & Train Model", use_container_width=True):
                with st.spinner("Processing data and training models..."):
                    # Load and preprocess
                    data = load_and_preprocess_data(temp_path)
                    
                    if data is not None:
                        st.session_state.data = data
                        X = data.drop(["Diagnosis"], axis=1)
                        y = data["Diagnosis"]
                        
                        st.session_state.X = X
                        st.session_state.y = y
                        
                        # Train models
                        results = train_models(X, y)
                        st.session_state.model = results
                        
                        st.success("✅ Models trained successfully!")
        
        st.markdown("---")
        st.info("📊 Upload a dataset and click 'Process & Train Model' to get started!")
    
    # Main content
    if st.session_state.model is None:
        # Welcome page
        st.markdown("""
        # 🏥 Welcome to Medical Disease Prediction System
        
        ### Features:
        - 🤖 **Dual Model Training**: Decision Tree & Random Forest
        - 🔮 **Disease Prediction**: Predict medical conditions from patient data
        - 📊 **Data Analysis**: Comprehensive EDA and visualization
        - 📈 **Model Evaluation**: Detailed performance metrics
        
        ### Getting Started:
        1. Upload your medical dataset (CSV format)
        2. Click "Process & Train Model"
        3. Explore the dashboard and make predictions
        
        ### Dataset Requirements:
        Your CSV should contain these columns:
        - `Patient_ID`, `Age`, `Gender`, `Systolic_BP`, `Diastolic_BP`
        - `Heart_Rate_bpm`, `Body_Temperature_C`, `Oxygen_Saturation_%`
        - `Symptom_1`, `Symptom_2`, `Symptom_3`
        - `Diagnosis`, `Severity`, `Treatment_Plan`
        """)
    else:
        # Tabs
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "📊 Dashboard", 
            "🔮 Make Prediction", 
            "📈 Data Analysis", 
            "📉 Model Performance", 
            "ℹ️ About"
        ])
        
        # ==================== TAB 1: DASHBOARD ====================
        with tab1:
            st.header("📊 Dashboard Overview")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(
                    "Random Forest Accuracy",
                    f"{st.session_state.model['rf_accuracy']:.2%}",
                    "🌲 Ensemble Model"
                )
            
            with col2:
                st.metric(
                    "Decision Tree Accuracy",
                    f"{st.session_state.model['dt_accuracy']:.2%}",
                    "🌳 Single Tree Model"
                )
            
            with col3:
                best_model_name = "Random Forest" if st.session_state.model['rf_accuracy'] >= st.session_state.model['dt_accuracy'] else "Decision Tree"
                st.metric(
                    "Best Model",
                    best_model_name,
                    "✅ Selected"
                )
            
            st.markdown("---")
            
            # Dataset statistics
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.info(f"📊 Total Records: {len(st.session_state.data)}")
            with col2:
                st.info(f"🔢 Features: {len(st.session_state.X.columns)}")
            with col3:
                st.info(f"👥 Classes: {len(st.session_state.y.unique())}")
            with col4:
                st.info(f"📉 Train/Test: 80/20")
            
            st.markdown("---")
            
            # Model Comparison
            st.subheader("🔄 Model Comparison")
            comparison_data = {
                'Model': ['Decision Tree', 'Random Forest'],
                'Accuracy': [
                    st.session_state.model['dt_accuracy'],
                    st.session_state.model['rf_accuracy']
                ]
            }
            comparison_df = pd.DataFrame(comparison_data)
            
            fig, ax = plt.subplots(figsize=(8, 4))
            bars = ax.bar(comparison_df['Model'], comparison_df['Accuracy'], 
                          color=['#FF6B6B', '#4ECDC4'], width=0.6)
            ax.set_ylabel('Accuracy Score', fontsize=12, fontweight='bold')
            ax.set_ylim(0, 1)
            
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{height:.2%}', ha='center', va='bottom', fontweight='bold')
            
            plt.tight_layout()
            st.pyplot(fig, use_container_width=True)
        
        # ==================== TAB 2: MAKE PREDICTION ====================
        with tab2:
            st.header("🔮 Disease Prediction")
            
            col1, col2 = st.columns([1, 2])
            
            with col1:
                st.subheader("📋 Patient Information")
                
                # Get unique values for dropdowns
                gender_values = st.session_state.label_encoders['Gender'].classes_
                severity_values = st.session_state.label_encoders['Severity'].classes_
                
                # Create input form
                age = st.number_input("Age", min_value=0, max_value=120, value=35)
                gender = st.selectbox("Gender", gender_values)
                systolic = st.number_input("Systolic BP", min_value=70, max_value=200, value=120)
                diastolic = st.number_input("Diastolic BP", min_value=40, max_value=130, value=80)
                
            with col2:
                st.subheader("🔬 Medical Vitals")
                
                heart_rate = st.number_input("Heart Rate (bpm)", min_value=40, max_value=200, value=75)
                temperature = st.number_input("Body Temperature (°C)", min_value=35.0, max_value=42.0, value=37.0, step=0.1)
                oxygen = st.number_input("Oxygen Saturation (%)", min_value=50, max_value=100, value=98)
                severity = st.selectbox("Severity", severity_values)
            
            # Symptoms
            st.subheader("🤒 Symptoms")
            symptom_cols = 3
            symptom_options = ['Fever', 'Cough', 'Shortness of breath', 'Chest Pain', 
                             'Fatigue', 'Headache', 'Nausea', 'Dizziness', 'Joint Pain']
            
            symptoms_selected = st.multiselect(
                "Select Present Symptoms",
                symptom_options,
                default=['Fever']
            )
            
            # Make prediction
            if st.button("🎯 Predict Disease", use_container_width=True, key="predict_btn"):
                # Prepare input data
                input_data = pd.DataFrame({
                    'Age': [age],
                    'Gender': [st.session_state.label_encoders['Gender'].transform([gender])[0]],
                    'Systolic_BP': [systolic],
                    'Diastolic_BP': [diastolic],
                    'Heart_Rate_bpm': [heart_rate],
                    'Body_Temperature_C': [temperature],
                    'Oxygen_Saturation_%': [oxygen],
                    'Severity': [st.session_state.label_encoders['Severity'].transform([severity])[0]],
                    'Health_Index': [heart_rate + temperature - oxygen]
                })
                
                # Add symptom columns (one-hot encoded)
                for col in st.session_state.symptom_columns:
                    input_data[col] = 0
                
                # Match columns
                for col in st.session_state.X.columns:
                    if col not in input_data.columns:
                        input_data[col] = 0
                
                input_data = input_data[st.session_state.X.columns]
                
                # Make prediction
                prediction = st.session_state.model['best_model'].predict(input_data)[0]
                probability = st.session_state.model['best_model'].predict_proba(input_data)[0]
                
                diagnosis_classes = st.session_state.label_encoders['Diagnosis'].classes_
                predicted_disease = diagnosis_classes[prediction]
                confidence = probability[prediction] * 100
                
                # Display results
                st.markdown("---")
                st.success(f"### 🎯 Predicted Disease: **{predicted_disease}**")
                st.info(f"### 📊 Confidence: **{confidence:.2f}%**")
                
                # Show probabilities for all classes
                st.subheader("📈 Disease Probabilities")
                prob_df = pd.DataFrame({
                    'Disease': diagnosis_classes,
                    'Probability': probability
                }).sort_values('Probability', ascending=False)
                
                fig, ax = plt.subplots(figsize=(10, 5))
                colors = ['#4ECDC4' if i == 0 else '#95E1D3' for i in range(len(prob_df))]
                ax.barh(prob_df['Disease'], prob_df['Probability'], color=colors)
                ax.set_xlabel('Probability', fontweight='bold')
                ax.set_title('Disease Prediction Probabilities', fontweight='bold', fontsize=14)
                
                for i, (disease, prob) in enumerate(zip(prob_df['Disease'], prob_df['Probability'])):
                    ax.text(prob, i, f' {prob:.2%}', va='center', fontweight='bold')
                
                plt.tight_layout()
                st.pyplot(fig, use_container_width=True)
        
        # ==================== TAB 3: DATA ANALYSIS ====================
        with tab3:
            st.header("📊 Exploratory Data Analysis")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Age Distribution
                st.subheader("📊 Age Distribution")
                fig, ax = plt.subplots(figsize=(8, 5))
                ax.hist(st.session_state.data["Age"], bins=20, color='#4ECDC4', edgecolor='black', alpha=0.7)
                ax.set_xlabel('Age', fontweight='bold')
                ax.set_ylabel('Count', fontweight='bold')
                ax.grid(alpha=0.3)
                plt.tight_layout()
                st.pyplot(fig, use_container_width=True)
                
                # Gender Distribution
                st.subheader("👥 Gender Distribution")
                gender_counts = st.session_state.data["Gender"].value_counts()
                fig, ax = plt.subplots(figsize=(8, 5))
                colors = ['#FF6B6B', '#4ECDC4']
                ax.pie(gender_counts.values, labels=['Female' if i == 0 else 'Male' for i in gender_counts.index], 
                       autopct='%1.1f%%', colors=colors, startangle=90)
                ax.set_title('Gender Distribution', fontweight='bold')
                plt.tight_layout()
                st.pyplot(fig, use_container_width=True)
            
            with col2:
                # Disease Distribution
                st.subheader("🏥 Disease Distribution")
                diagnosis_counts = st.session_state.y.value_counts()
                diagnosis_classes = st.session_state.label_encoders['Diagnosis'].classes_
                diagnosis_labels = [diagnosis_classes[i] for i in diagnosis_counts.index]
                
                fig, ax = plt.subplots(figsize=(8, 5))
                ax.barh(diagnosis_labels, diagnosis_counts.values, color='#95E1D3')
                ax.set_xlabel('Count', fontweight='bold')
                ax.set_title('Disease Distribution', fontweight='bold')
                ax.grid(alpha=0.3, axis='x')
                plt.tight_layout()
                st.pyplot(fig, use_container_width=True)
                
                # Severity Distribution
                st.subheader("⚠️ Severity Distribution")
                severity_counts = st.session_state.data["Severity"].value_counts()
                fig, ax = plt.subplots(figsize=(8, 5))
                colors_severity = ['#FF6B6B', '#FFE66D', '#4ECDC4']
                ax.bar(range(len(severity_counts)), severity_counts.values, color=colors_severity[:len(severity_counts)])
                ax.set_xticks(range(len(severity_counts)))
                ax.set_xticklabels([st.session_state.label_encoders['Severity'].classes_[i] for i in severity_counts.index], rotation=45)
                ax.set_ylabel('Count', fontweight='bold')
                ax.grid(alpha=0.3, axis='y')
                plt.tight_layout()
                st.pyplot(fig, use_container_width=True)
            
            # Correlation Heatmap
            st.subheader("🔗 Feature Correlation Matrix")
            numeric_data = st.session_state.data.select_dtypes(include=[np.number])
            corr = numeric_data.corr()
            
            fig, ax = plt.subplots(figsize=(12, 8))
            sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', center=0, ax=ax, cbar_kws={'label': 'Correlation'})
            ax.set_title('Feature Correlation Heatmap', fontweight='bold', fontsize=14)
            plt.tight_layout()
            st.pyplot(fig, use_container_width=True)
            
            # Vital Signs by Disease
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("❤️ Heart Rate by Disease")
                disease_names = st.session_state.label_encoders['Diagnosis'].classes_
                data_with_disease = st.session_state.data.copy()
                data_with_disease['Disease'] = [disease_names[int(i)] for i in st.session_state.y]
                
                fig, ax = plt.subplots(figsize=(10, 5))
                data_with_disease.boxplot(column='Heart_Rate_bpm', by='Disease', ax=ax)
                ax.set_xlabel('Disease', fontweight='bold')
                ax.set_ylabel('Heart Rate (bpm)', fontweight='bold')
                plt.suptitle('')
                plt.xticks(rotation=45)
                plt.tight_layout()
                st.pyplot(fig, use_container_width=True)
            
            with col2:
                st.subheader("🌡️ Temperature by Disease")
                fig, ax = plt.subplots(figsize=(10, 5))
                data_with_disease.boxplot(column='Body_Temperature_C', by='Disease', ax=ax)
                ax.set_xlabel('Disease', fontweight='bold')
                ax.set_ylabel('Temperature (°C)', fontweight='bold')
                plt.suptitle('')
                plt.xticks(rotation=45)
                plt.tight_layout()
                st.pyplot(fig, use_container_width=True)
        
        # ==================== TAB 4: MODEL PERFORMANCE ====================
        with tab4:
            st.header("📉 Model Performance Metrics")
            
            col1, col2 = st.columns(2)
            
            # Decision Tree Performance
            with col1:
                st.subheader("🌳 Decision Tree Classifier")
                
                dt_pred = st.session_state.model['dt_pred']
                y_test = st.session_state.model['y_test']
                
                st.metric("Accuracy", f"{st.session_state.model['dt_accuracy']:.2%}")
                
                # Confusion Matrix
                st.markdown("**Confusion Matrix:**")
                cm_dt = confusion_matrix(y_test, dt_pred)
                fig, ax = plt.subplots(figsize=(6, 5))
                sns.heatmap(cm_dt, annot=True, fmt='d', cmap='Blues', ax=ax, cbar=False)
                ax.set_xlabel('Predicted', fontweight='bold')
                ax.set_ylabel('Actual', fontweight='bold')
                plt.tight_layout()
                st.pyplot(fig, use_container_width=True)
            
            # Random Forest Performance
            with col2:
                st.subheader("🌲 Random Forest Classifier")
                
                rf_pred = st.session_state.model['rf_pred']
                
                st.metric("Accuracy", f"{st.session_state.model['rf_accuracy']:.2%}")
                
                # Confusion Matrix
                st.markdown("**Confusion Matrix:**")
                cm_rf = confusion_matrix(y_test, rf_pred)
                fig, ax = plt.subplots(figsize=(6, 5))
                sns.heatmap(cm_rf, annot=True, fmt='d', cmap='Greens', ax=ax, cbar=False)
                ax.set_xlabel('Predicted', fontweight='bold')
                ax.set_ylabel('Actual', fontweight='bold')
                plt.tight_layout()
                st.pyplot(fig, use_container_width=True)
            
            st.markdown("---")
            
            # Classification Report
            st.subheader("📊 Detailed Classification Report (Random Forest)")
            
            diagnosis_classes = st.session_state.label_encoders['Diagnosis'].classes_
            report = classification_report(y_test, rf_pred, target_names=diagnosis_classes, output_dict=True)
            report_df = pd.DataFrame(report).transpose()
            
            st.dataframe(report_df, use_container_width=True)
            
            # Feature Importance
            st.markdown("---")
            st.subheader("⭐ Feature Importance (Random Forest)")
            
            importance = st.session_state.model['rf_model'].feature_importances_
            features = st.session_state.X.columns
            feat_imp = pd.DataFrame({
                'Feature': features,
                'Importance': importance
            }).sort_values('Importance', ascending=True).tail(15)
            
            fig, ax = plt.subplots(figsize=(10, 6))
            ax.barh(feat_imp['Feature'], feat_imp['Importance'], color='#4ECDC4')
            ax.set_xlabel('Importance Score', fontweight='bold')
            ax.set_title('Top 15 Most Important Features', fontweight='bold')
            ax.grid(alpha=0.3, axis='x')
            plt.tight_layout()
            st.pyplot(fig, use_container_width=True)
        
        # ==================== TAB 5: ABOUT ====================
        with tab5:
            st.header("ℹ️ About This System")
            
            st.markdown("""
            ## 🏥 Medical Disease Prediction System
            
            ### Overview
            This application uses machine learning to predict medical diseases based on patient symptoms 
            and vital signs. It implements two classification models:
            
            - **Random Forest**: Ensemble learning method with high accuracy
            - **Decision Tree**: Single tree model with interpretability
            
            ### Models Used
            - **Random Forest Classifier**: 100 trees with max_depth=15
            - **Decision Tree Classifier**: Single tree with max_depth=10
            
            ### Data Processing
            1. **Data Cleaning**: Removed irrelevant columns (Patient_ID, Treatment_Plan)
            2. **Feature Engineering**: Created Health_Index = Heart_Rate + Temperature - O2_Sat
            3. **Encoding**: One-hot encoding for symptoms, label encoding for categorical variables
            4. **Train-Test Split**: 80% training, 20% testing
            
            ### Features Used
            - **Patient Demographics**: Age, Gender
            - **Vital Signs**: Heart Rate, Body Temperature, Oxygen Saturation
            - **Blood Pressure**: Systolic & Diastolic
            - **Symptoms**: Symptom_1, Symptom_2, Symptom_3
            - **Severity Level**: Patient severity classification
            
            ### Model Performance
            The best performing model is automatically selected for predictions. Both models are 
            evaluated using:
            - Accuracy Score
            - Confusion Matrix
            - Classification Reports
            - Feature Importance Analysis
            
            ### How to Use
            1. **Upload Data**: Provide a CSV file with patient data
            2. **Train Models**: Click "Process & Train Model"
            3. **Make Predictions**: Fill in patient information and click "Predict Disease"
            4. **Analyze Results**: View detailed predictions and model performance
            
            ### Technology Stack
            - **Framework**: Streamlit
            - **ML Libraries**: Scikit-learn
            - **Data Processing**: Pandas, NumPy
            - **Visualization**: Matplotlib, Seaborn
            
            ### Author & Version
            - **Version**: 1.0
            - **Last Updated**: 2024
            - **Purpose**: Educational & Clinical Support Tool
            
            ---
            
            ⚠️ **Disclaimer**: This tool is for educational and support purposes only. 
            It should not be used as a substitute for professional medical diagnosis. 
            Always consult with healthcare professionals for medical decisions.
            """)

if __name__ == "__main__":
    main()
