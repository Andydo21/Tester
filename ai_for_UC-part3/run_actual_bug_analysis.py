import os
import sys
import shutil

# This script is a wrapper/twin of run_ai_agent_analysis.py, ensuring both names exist
# and perform the actual bug analysis as expected by the FSOFT QA pipelines.

sys.stdout.reconfigure(encoding="utf-8")

def main():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    source_script = os.path.join(current_dir, "run_ai_agent_analysis.py")
    
    if os.path.exists(source_script):
        print("Executing bug analysis via run_ai_agent_analysis.py...")
        # Import main from run_ai_agent_analysis
        sys.path.append(current_dir)
        import run_ai_agent_analysis
        run_ai_agent_analysis.main()
    else:
        print("Error: run_ai_agent_analysis.py not found.")
        sys.exit(1)

if __name__ == "__main__":
    main()
