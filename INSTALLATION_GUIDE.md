# 🔧 Installation Guide - Step by Step

## Complete Installation Instructions for All Operating Systems

---

## 📋 Prerequisites Check

Before starting, verify you have:

- [ ] **Internet Connection** (for downloading packages)
- [ ] **Minimum 4GB RAM** (8GB recommended)
- [ ] **500MB Free Disk Space**
- [ ] **Administrator Access** (for software installation)

---

## 🪟 WINDOWS Installation Guide

### Step 1: Install Python

1. **Download Python**
   - Go to https://www.python.org/downloads/
   - Download Python 3.10 or higher (click the yellow button)
   - Version 3.11+ recommended

2. **Run the Installer**
   - Double-click the downloaded `.exe` file
   - ⚠️ **IMPORTANT**: Check "Add Python to PATH"
   - Click "Install Now"

3. **Verify Installation**
   - Press `Win + R`
   - Type `cmd` and press Enter
   - Type: `python --version`
   - Should show: `Python 3.x.x`

### Step 2: Create Project Folder

1. **Create Folder**
   - Right-click on Desktop
   - Select "New" → "Folder"
   - Name it: `medical-disease-prediction`

2. **Extract Files**
   - Download all 7 files to this folder
   - Extract if they're in a ZIP

### Step 3: Open Command Prompt

1. **Navigate to Folder**
   - Press `Win + R`
   - Type: `cmd`
   - Press Enter

2. **Change Directory**
   ```bash
   cd Desktop\medical-disease-prediction
   ```
   (Press Enter)

### Step 4: Create Virtual Environment

```bash
python -m venv venv
```
Wait for it to finish (1-2 minutes)

### Step 5: Activate Virtual Environment

```bash
venv\Scripts\activate
```

Your prompt should now show: `(venv) C:\...>`

### Step 6: Install Dependencies

```bash
pip install -r requirements.txt
```

Wait for installation to complete (3-5 minutes)

### Step 7: Run the Application

```bash
streamlit run app.py
```

Your browser should open automatically to `http://localhost:8501`

---

## 🍎 macOS Installation Guide

### Step 1: Install Python (if not already installed)

1. **Check if Python is installed**
   - Open Terminal (Cmd + Space, type "Terminal")
   - Type: `python3 --version`
   - If version shows, skip to Step 2

2. **Install Using Homebrew** (if not installed)
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```

3. **Install Python 3.10+**
   ```bash
   brew install python@3.11
   ```

### Step 2: Create Project Folder

```bash
# Create folder in Documents
mkdir ~/Documents/medical-disease-prediction
cd ~/Documents/medical-disease-prediction
```

### Step 3: Extract Files

- Download all 7 files to this folder
- Extract if needed

### Step 4: Create Virtual Environment

```bash
python3 -m venv venv
```

### Step 5: Activate Virtual Environment

```bash
source venv/bin/activate
```

Your prompt should now show: `(venv) ...`

### Step 6: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 7: Run the Application

```bash
streamlit run app.py
```

Your default browser should open automatically.

---

## 🐧 Linux Installation Guide

### Step 1: Install Python and pip (if needed)

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip python3-venv
```

**Fedora:**
```bash
sudo dnf install python3 python3-pip
```

**Arch:**
```bash
sudo pacman -S python python-pip
```

### Step 2: Create Project Folder

```bash
mkdir ~/medical-disease-prediction
cd ~/medical-disease-prediction
```

### Step 3: Extract Files

- Download all 7 files to this folder
- Extract if needed

### Step 4: Create Virtual Environment

```bash
python3 -m venv venv
```

### Step 5: Activate Virtual Environment

```bash
source venv/bin/activate
```

Your prompt should show: `(venv) ...`

### Step 6: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 7: Run the Application

```bash
streamlit run app.py
```

Browser should open to `http://localhost:8501`

---

## ✅ Verification Checklist

After installation, verify everything works:

```bash
# Check Python version
python --version
# Should show: Python 3.10+ or 3.11+

# Check pip version
pip --version
# Should show: pip X.X.X from...

# Check virtual environment is active
# Your prompt should start with (venv)

# Verify key packages installed
pip list
# Should show: streamlit, pandas, scikit-learn, matplotlib, seaborn
```

---

## 🎯 First Launch

### 1. Upload Sample Data
- Click "Upload CSV Dataset" in sidebar
- Select `sample_disease_data.csv`
- File size should be ~3KB

### 2. Train Models
- Click "🚀 Process & Train Model"
- Wait for training (should take 20-60 seconds)
- Status bar will show progress

### 3. Check Dashboard
- Click on "📊 Dashboard" tab
- See model accuracies
- Review dataset statistics

### 4. Make a Prediction
- Go to "🔮 Make Prediction" tab
- Fill in patient information
- Click "🎯 Predict Disease"
- View results!

---

## 🔧 Troubleshooting Installation

### Issue: "Python is not recognized"

**Solution (Windows):**
1. Uninstall Python
2. Download again from python.org
3. **IMPORTANT**: Check "Add Python to PATH" during installation
4. Reinstall
5. Restart command prompt
6. Try again

**Solution (Mac/Linux):**
```bash
# Use python3 explicitly
python3 -m venv venv
source venv/bin/activate
python3 --version
```

### Issue: "No module named 'venv'"

**Solution:**
```bash
# Install venv package
python -m pip install --upgrade pip

# Then create virtual environment again
python -m venv venv
```

### Issue: Virtual environment won't activate

**Windows:**
```bash
# Try long path
C:\path\to\project\venv\Scripts\activate.bat
```

**Mac/Linux:**
```bash
# Try with bash explicitly
bash venv/bin/activate
```

### Issue: Pip install fails

**Solution 1: Upgrade pip**
```bash
python -m pip install --upgrade pip
```

**Solution 2: Install with specific version**
```bash
pip install streamlit==1.28.1
pip install pandas==2.0.3
```

**Solution 3: Use requirements file with --no-cache**
```bash
pip install -r requirements.txt --no-cache-dir
```

### Issue: Port 8501 already in use

**Solution:**
```bash
# Use a different port
streamlit run app.py --server.port 8502
```

### Issue: App loads but very slow

**Solution:**
1. Close other applications
2. Check available RAM (`tasklist` on Windows)
3. Restart the app
4. Use smaller dataset first

---

## 📦 Package Versions Installed

When you run `pip install -r requirements.txt`, the following will be installed:

```
streamlit              (1.28.1)    - Web framework
pandas                 (2.0.3)     - Data processing
numpy                  (1.24.3)    - Numerical computing
scikit-learn          (1.3.0)     - Machine learning
matplotlib            (3.7.2)     - Plotting library
seaborn               (0.12.2)    - Statistical visualization
pickle-mixin          (1.0.0)     - Pickle utilities
```

Total size: ~200-300 MB

---

## 🔄 Updating Packages (Optional)

If you want to update packages later:

```bash
# Activate virtual environment first
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

# Update a specific package
pip install --upgrade streamlit

# Or update all packages
pip install --upgrade -r requirements.txt
```

---

## 🗑️ Uninstalling / Cleanup

If you want to remove the virtual environment:

```bash
# Deactivate first
deactivate

# Windows: Delete the folder
rmdir /s venv

# Mac/Linux: Delete the folder
rm -rf venv
```

To completely remove the project:
- Just delete the entire project folder
- No system changes were made

---

## 🌐 Running on Different Networks

### Behind Corporate Proxy

```bash
pip install -r requirements.txt --proxy [user:passwd@]proxy.server:port
```

### With Custom PyPI Index

```bash
pip install -r requirements.txt -i https://pypi.org/simple/
```

---

## 📊 System Requirements Verification

### Minimum:
- OS: Windows 7+, macOS 10.12+, or Ubuntu 16.04+
- Python: 3.8+
- RAM: 2GB
- Disk: 300MB

### Recommended:
- OS: Windows 10+, macOS 12+, or Ubuntu 20.04+
- Python: 3.10 or 3.11
- RAM: 8GB+
- Disk: 1GB (for datasets)
- SSD: For faster performance

### Optimal:
- OS: Windows 11, macOS 13+, or Ubuntu 22.04+
- Python: 3.11+
- RAM: 16GB+
- Disk: 2GB+ SSD
- CPU: Intel i7/Apple M1+ or better

---

## 🎯 Next Steps After Installation

1. **Read Documentation**
   - QUICK_START.md (5 min)
   - README.md (detailed)

2. **Test with Sample Data**
   - Use sample_disease_data.csv
   - Explore all tabs
   - Make test predictions

3. **Prepare Your Data**
   - Follow DATA_SCHEMA.md format
   - Validate with checklist
   - Test with small dataset first

4. **Customize the App**
   - Modify colors and styling
   - Add custom symptoms
   - Adjust model parameters

5. **Deploy (Optional)**
   - Use Streamlit Cloud
   - Deploy to AWS/Azure
   - Create Docker container

---

## ✨ Installation Complete Checklist

```
✓ Python 3.8+ installed
✓ Project folder created
✓ Files extracted
✓ Virtual environment created
✓ Virtual environment activated
✓ Dependencies installed (pip list shows all packages)
✓ Streamlit runs successfully
✓ Browser opens to localhost:8501
✓ Dashboard loads without errors
✓ Can upload sample CSV
✓ Models train successfully
✓ Can make predictions
✓ All 5 tabs accessible
✓ Visualizations display correctly
```

If all checkmarks complete ✓, you're ready to go!

---

## 🆘 Still Having Issues?

### Get Help:
1. **Check the Error Message** - Read it carefully
2. **Google the Error** - Most issues are common
3. **Check README.md** - Troubleshooting section
4. **Review Comments** - In app.py code
5. **Update Everything** - `pip install --upgrade -r requirements.txt`

### Common Fixes:
```bash
# Nuclear option - reinstall everything
deactivate
rmdir venv
python -m venv venv
venv\Scripts\activate  # or source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

---

## 📝 Installation Log

Keep track of your installation:

```
System: [Windows/Mac/Linux]
Python Version: [3.x.x]
Installation Date: [date]
Issues Encountered: [list any]
Resolution: [what worked]
```

---

## 🎉 Congratulations!

You've successfully installed the **Medical Disease Prediction System**!

### What You Can Now Do:
✅ Upload medical datasets
✅ Train ML models
✅ Make disease predictions
✅ Analyze medical data
✅ View model performance
✅ Export results

### Start Using It:
```bash
streamlit run app.py
```

---

## 📞 Installation Support

If you're still stuck:
1. Review this guide carefully
2. Check your Python version (`python --version`)
3. Verify all files are present
4. Try with sample data first
5. Check internet connection
6. Try different Python version

---

**Happy Installing! 🚀**

Once complete, refer to QUICK_START.md to begin using the application.

---

*Installation Guide v1.0 - Updated 2024*
