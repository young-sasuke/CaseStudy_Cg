import subprocess
import sys
import warnings
warnings.filterwarnings("ignore")

print("======================================")
print("🚀 Starting Manufacturing Data Pipeline")
print("======================================")

# --------------------------------------------------
# STEP 1 — DATA CLEANING
# --------------------------------------------------

print("\n🔹 Running Cleaning Step...")

subprocess.run([
    "jupyter",
    "nbconvert",
    "--execute",
    "--to",
    "notebook",
    "--inplace",
    "../notebooks/data_cleaning.ipynb"
], check=True)

print("✅ Cleaning completed")

# --------------------------------------------------
# STEP 2 — DATA TRANSFORMATION
# --------------------------------------------------

print("\n🔹 Running Transformation Step...")

subprocess.run([
    "jupyter",
    "nbconvert",
    "--execute",
    "--to",
    "notebook",
    "--inplace",
    "../notebooks/data_transformation.ipynb"
], check=True)

print("✅ Transformation completed")

# --------------------------------------------------
# STEP 3 — LAUNCH STREAMLIT DASHBOARD (NON-BLOCKING)
# --------------------------------------------------

print("\n🔹 Launching Analytics Dashboard...")

subprocess.Popen([
    sys.executable,
    "-m",
    "streamlit",
    "run",
    "../dashboard.py"
])

print("\n✅ Dashboard launched successfully!")
print("👉 Open: http://localhost:8501")

print("\n======================================")
print("🎉 Pipeline Finished Successfully")
print("======================================")