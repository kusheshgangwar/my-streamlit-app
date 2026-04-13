# 📋 Data Schema & Column Specifications

## Dataset Requirements

This document defines the exact format and specifications for the medical dataset used in the Disease Prediction System.

---

## 📊 Column Specifications

### 1. **Patient_ID** 
- **Type**: String/Text
- **Format**: P followed by numbers (e.g., P001, P1234)
- **Requirement**: Unique for each patient
- **Description**: Unique patient identifier
- **Example Values**: P001, P002, P003
- **Processing**: Dropped during model training (not used)

### 2. **Age**
- **Type**: Integer
- **Range**: 0 to 120 years
- **Requirement**: Mandatory
- **Description**: Patient's age in years
- **Validation**: Must be positive integer
- **Example Values**: 25, 45, 67

### 3. **Gender**
- **Type**: Categorical String
- **Valid Values**: 
  - "Male"
  - "Female"
  - (Case-sensitive)
- **Requirement**: Mandatory
- **Description**: Patient's gender
- **Processing**: Label encoded (Male=0, Female=1 or vice versa)
- **Example Values**: Male, Female

### 4. **Blood_Pressure_mmHg**
- **Type**: String (Special Format)
- **Format**: "XXX/XX" (Systolic/Diastolic)
- **Range**: Systolic (70-200), Diastolic (40-130)
- **Requirement**: Mandatory
- **Description**: Blood pressure reading in mmHg
- **Processing**: Split into Systolic_BP and Diastolic_BP columns
- **Example Values**: 120/80, 135/85, 140/90

### 5. **Heart_Rate_bpm**
- **Type**: Integer
- **Range**: 40 to 200 beats per minute
- **Requirement**: Mandatory
- **Description**: Patient's heart rate
- **Validation**: Must be positive integer
- **Used In**: Health_Index calculation
- **Example Values**: 70, 85, 95

### 6. **Body_Temperature_C**
- **Type**: Float/Decimal
- **Range**: 35.0 to 42.0°C
- **Requirement**: Mandatory
- **Decimal Places**: 1-2 recommended
- **Description**: Patient's body temperature in Celsius
- **Processing**: Used in Health_Index calculation
- **Example Values**: 36.8, 37.0, 38.5

### 7. **Oxygen_Saturation_%**
- **Type**: Integer
- **Range**: 50 to 100 percent
- **Requirement**: Mandatory
- **Description**: Blood oxygen saturation percentage (SpO2)
- **Validation**: 0-100 range
- **Used In**: Health_Index calculation
- **Example Values**: 95, 97, 98

### 8. **Symptom_1** (Primary Symptom)
- **Type**: Categorical String
- **Common Values**:
  - Fever
  - Cough
  - Shortness of breath
  - Chest Pain
  - Fatigue
  - Headache
  - Nausea
  - Dizziness
  - Joint Pain
  - Sore Throat
  - Runny Nose
  - Swelling
  - Chills
  - Body Aches
- **Requirement**: Mandatory
- **Description**: Patient's primary symptom
- **Processing**: One-hot encoded
- **Note**: Can include other symptoms

### 9. **Symptom_2** (Secondary Symptom)
- **Type**: Categorical String
- **Common Values**: Same as Symptom_1
- **Requirement**: Mandatory
- **Description**: Patient's secondary symptom
- **Processing**: One-hot encoded
- **Note**: Should be different from Symptom_1 (preferably)

### 10. **Symptom_3** (Tertiary Symptom)
- **Type**: Categorical String
- **Common Values**: Same as Symptom_1
- **Requirement**: Mandatory
- **Description**: Patient's tertiary symptom
- **Processing**: One-hot encoded
- **Note**: Should be different from Symptom_1 and Symptom_2

### 11. **Diagnosis**
- **Type**: Categorical String
- **Valid Values**:
  - Pneumonia
  - Heart Disease
  - Influenza
  - Common Cold
  - Arthritis
  - Migraine
  - (Other conditions as applicable)
- **Requirement**: Mandatory
- **Description**: Primary disease diagnosis
- **Processing**: Label encoded (Target variable for ML model)
- **Note**: This is the dependent variable (Y)

### 12. **Severity**
- **Type**: Categorical String
- **Valid Values**:
  - "Low"
  - "Medium"
  - "High"
  - (Case-sensitive)
- **Requirement**: Mandatory
- **Description**: Disease severity level
- **Processing**: Label encoded
- **Example Values**: Low, Medium, High

### 13. **Treatment_Plan**
- **Type**: String/Text
- **Format**: Descriptive text
- **Requirement**: Mandatory (but dropped during training)
- **Description**: Treatment recommendations or plan
- **Processing**: Dropped during model training (informational only)
- **Example Values**: 
  - Antibiotics
  - Rest and Hydration
  - Medication and Cardiac Rehabilitation
  - Physical Therapy

---

## 🔧 Data Processing Pipeline

```
RAW DATA (CSV)
    ↓
[Step 1] DROP COLUMNS
    - Patient_ID (identifier, not needed)
    - Treatment_Plan (informational, not needed)
    ↓
[Step 2] SPLIT BLOOD PRESSURE
    - Blood_Pressure_mmHg → Systolic_BP + Diastolic_BP
    ↓
[Step 3] FEATURE ENGINEERING
    - Health_Index = Heart_Rate + Temperature - Oxygen%
    ↓
[Step 4] ENCODING
    - One-hot encoding: Symptom_1, Symptom_2, Symptom_3
    - Label encoding: Gender, Diagnosis, Severity
    ↓
[Step 5] FEATURE MATRIX (X) & TARGET (y)
    - X = All features (except Diagnosis)
    - y = Diagnosis
    ↓
[Step 6] TRAIN-TEST SPLIT
    - 80% training data
    - 20% testing data
    ↓
[Step 7] MODEL TRAINING
    - Decision Tree Classifier
    - Random Forest Classifier
```

---

## ✅ Data Quality Checklist

Before uploading your dataset, verify:

- [ ] File is CSV format (.csv)
- [ ] All 13 columns are present
- [ ] Column names match exactly (case-sensitive):
  ```
  Patient_ID, Age, Gender, Blood_Pressure_mmHg, 
  Heart_Rate_bpm, Body_Temperature_C, Oxygen_Saturation_%,
  Symptom_1, Symptom_2, Symptom_3, 
  Diagnosis, Severity, Treatment_Plan
  ```
- [ ] No column names have extra spaces
- [ ] Age is integer (not text)
- [ ] Gender values are exactly "Male" or "Female"
- [ ] Blood Pressure format is "XXX/XX" (with slash)
- [ ] Heart Rate, Oxygen are integers
- [ ] Temperature is decimal (not integer)
- [ ] All symptom fields have values
- [ ] Diagnosis field is filled
- [ ] Severity is one of: Low, Medium, High
- [ ] No blank/empty rows (except last row)
- [ ] Encoding is UTF-8
- [ ] Data is realistic (no negative values, extreme outliers)
- [ ] At least 50+ records for meaningful training

---

## 🔄 Data Encoding Details

### Label Encoding (for categorical variables)
```
Gender:
  Female → 0
  Male   → 1

Severity:
  Low    → 0
  Medium → 1
  High   → 2

Diagnosis (example with 6 diseases):
  Pneumonia      → 0
  Heart Disease  → 1
  Influenza      → 2
  Common Cold    → 3
  Arthritis      → 4
  Migraine       → 5
```

### One-Hot Encoding (for symptoms)
```
Original:
  Symptom_1: "Fever"
  Symptom_2: "Cough"
  Symptom_3: "Fatigue"

Becomes:
  Symptom_1_Fever               → 1
  Symptom_1_Cough               → 0
  Symptom_1_Shortness of breath → 0
  ... (all combinations)
  Symptom_2_Fever               → 0
  Symptom_2_Cough               → 1
  ... (and so on)
```

---

## 📊 Valid Range Summary Table

| Column | Type | Min | Max | Nullable |
|--------|------|-----|-----|----------|
| Patient_ID | String | - | - | No |
| Age | Integer | 0 | 120 | No |
| Gender | String | - | - | No |
| Blood_Pressure (Systolic) | Integer | 70 | 200 | No |
| Blood_Pressure (Diastolic) | Integer | 40 | 130 | No |
| Heart_Rate_bpm | Integer | 40 | 200 | No |
| Body_Temperature_C | Float | 35.0 | 42.0 | No |
| Oxygen_Saturation_% | Integer | 50 | 100 | No |
| Symptom_1 | String | - | - | No |
| Symptom_2 | String | - | - | No |
| Symptom_3 | String | - | - | No |
| Diagnosis | String | - | - | No |
| Severity | String | - | - | No |
| Treatment_Plan | String | - | - | No |

---

## 💾 Sample Record Format

```csv
P001,35,Male,120/80,75,37.0,98,Fever,Cough,Fatigue,Pneumonia,High,Antibiotics
```

Breakdown:
- Patient_ID: P001
- Age: 35 years
- Gender: Male
- Blood Pressure: 120/80 mmHg
- Heart Rate: 75 bpm
- Temperature: 37.0°C
- Oxygen: 98%
- Symptom 1: Fever
- Symptom 2: Cough
- Symptom 3: Fatigue
- Diagnosis: Pneumonia
- Severity: High
- Treatment: Antibiotics

---

## 🚨 Common Data Issues & Fixes

### Issue 1: Missing Values
**Problem**: Empty cells in the dataset
**Solution**: Fill with appropriate values or remove row
```
Age missing → Use median age
Symptom missing → Use "None" or common symptom
Diagnosis missing → Remove row (can't train without target)
```

### Issue 2: Wrong Format
**Problem**: Blood pressure as "120,80" instead of "120/80"
**Solution**: Use Find & Replace to change commas to slashes

### Issue 3: Text in Numeric Columns
**Problem**: "Age: 25" instead of "25"
**Solution**: Clean data or extract numbers only

### Issue 4: Case Sensitivity
**Problem**: "male" instead of "Male"
**Solution**: Standardize to exact case (Male, Female)

### Issue 5: Extra Spaces
**Problem**: "Pneumonia " or " Fever" with spaces
**Solution**: Trim all text fields

### Issue 6: Special Characters
**Problem**: "Shortness\nof breath" with line breaks
**Solution**: Remove special characters

---

## 📈 Statistical Expectations

For a balanced, realistic dataset:

- **Age Distribution**: Mean ~45, Range 18-80
- **Gender Split**: ~50-50 Male/Female
- **Heart Rate**: Mean ~75 bpm, Range 60-100
- **Temperature**: Most ~37.0°C, Some 37.5-39.0°C (sick)
- **Oxygen**: Most ~98-100%, Some 95-97% (sick)
- **Severity**: Some Low, Medium, High mix
- **Diagnosis**: Varied disease types (not all one disease)

---

## 🔍 Validation Rules

### Numeric Validations:
```
Age: 0 ≤ age ≤ 120
Systolic BP: 70 ≤ value ≤ 200
Diastolic BP: 40 ≤ value ≤ 130
Heart Rate: 40 ≤ value ≤ 200
Temperature: 35.0 ≤ value ≤ 42.0
Oxygen: 50 ≤ value ≤ 100
```

### Categorical Validations:
```
Gender: Must be "Male" or "Female"
Severity: Must be "Low", "Medium", or "High"
Diagnosis: Must be a known disease class
Symptoms: Must be from symptom list
```

---

## 🎯 Recommendation for Best Results

### Minimum Dataset Size:
- **Small**: 50+ records (for testing)
- **Medium**: 200+ records (for good training)
- **Large**: 1000+ records (for excellent results)

### Ideal Dataset:
- **300-500 records minimum**
- **Equal distribution of disease classes**
- **Diverse age range (18-80 years)**
- **Mix of severity levels**
- **Clean, complete data (no missing values)**

### Quality Metrics:
- No missing values
- No duplicate patients
- Age distribution is realistic
- Vital signs are physiologically possible
- Disease distribution is representative

---

## 📝 Creation Guide

### To create a proper dataset:

1. **Collect real or realistic medical data**
2. **Ensure all 13 columns are present**
3. **Validate each field matches specifications**
4. **Check for missing or invalid values**
5. **Ensure data is de-identified (remove real names)**
6. **Export as CSV with UTF-8 encoding**
7. **Test with the application**
8. **Iterate and improve**

---

## ✨ Final Checklist

Before uploading to the application:

```
Data Quality Checklist:
☑ File is valid CSV format
☑ All 13 required columns present
☑ No missing values in critical columns
☑ Age within 0-120 range
☑ Gender is "Male" or "Female"
☑ Blood Pressure format is "XXX/XX"
☑ All numeric fields contain numbers
☑ Temperature is realistic (35-42°C)
☑ Oxygen is 50-100%
☑ Symptoms are from valid list
☑ Diagnosis is consistent
☑ Severity is Low/Medium/High
☑ At least 50+ records
☑ Encoding is UTF-8
☑ No duplicate records
☑ Data is clean and well-formatted
```

---

## 📞 Questions?

If your data doesn't match this specification:
1. Review this document carefully
2. Check the sample_disease_data.csv format
3. Refer to the README.md for detailed examples
4. Test with the provided sample data first

---

**Last Updated**: 2024  
**Version**: 1.0  
**Status**: Complete ✅
