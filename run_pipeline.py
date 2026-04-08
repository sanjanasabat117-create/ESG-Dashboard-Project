import os
import subprocess
import sys

def run_step(script_name):
    print(f"\n>>> Executing {script_name}...")
    try:
        # Run script and wait for completion
        result = subprocess.run([sys.executable, script_name], check=True, capture_output=True, text=True)
        print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error in {script_name}:")
        print(e.stderr)
        return False

def main():
    print("Starting ESG Data Pipeline Automation")
    print("========================================")
    
    steps = [
        "esg_gen.py",           # 1. Generate Raw Data
        "import_to_sqlite.py",  # 2. Ingest to SQLite
        "clean_data.py",        # 3. Clean Data (Imputation)
        "create_views.py",      # 4. Create Analytical Views
        "data_quality_report.py", # 5. Generate Health Report
        "export_all_csvs.py"    # 6. Export for Power BI
    ]
    
    for step in steps:
        if not run_step(step):
            print("\nPipeline failed. Stopping execution.")
            return

    print("\nPIPELINE COMPLETED SUCCESSFULLY!")
    print("You can now refresh your Power BI dashboard and check 'data_quality_summary.md'.")

if __name__ == "__main__":
    main()
