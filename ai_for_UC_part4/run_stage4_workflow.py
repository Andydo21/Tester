import os
import sys

# This script is a wrapper/twin of run_test_report_generation.py, ensuring both names exist
# and perform the test summary report generation as expected by the FSOFT QA pipelines.

sys.stdout.reconfigure(encoding="utf-8")

def main():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    source_script = os.path.join(current_dir, "run_test_report_generation.py")
    
    if os.path.exists(source_script):
        print("Executing report generation via run_test_report_generation.py...")
        sys.path.append(current_dir)
        import run_test_report_generation
        run_test_report_generation.main()
    else:
        print("Error: run_test_report_generation.py not found.")
        sys.exit(1)

if __name__ == "__main__":
    main()
