import asyncio
import subprocess

asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

print("Running Cleaning Step...")

subprocess.run([
    "jupyter",
    "nbconvert",
    "--execute",
    "--to",
    "notebook",
    "--inplace",
    "../notebooks/data_cleaning.ipynb"
])

print("Cleaning completed")

print("Running Transformation Step...")

subprocess.run([
    "jupyter",
    "nbconvert",
    "--execute",
    "--to",
    "notebook",
    "--inplace",
    "../notebooks/data_transformation.ipynb"
])

print("Transformation completed")
print("Pipeline Finished Successfully")