import subprocess
import sys
import os

def compile_contract():
    # Define paths based on your folder structure
    contract_path = os.path.join("blockchain", "smart_contracts", "contract.py")
    out_dir = os.path.join("blockchain", "smart_contracts", "artifacts", "hello_world")
    
    print(f"🛠️ Compiling {contract_path}...")
    
    # Use the sys.executable to ensure we use the 'venv' python
    # We call 'algopy' as a module
    result = subprocess.run(
        [sys.executable, "-m", "algopy", "compile", contract_path, "--out-dir", out_dir],
        capture_output=True,
        text=True
    )
    
    if result.returncode == 0:
        print("✅ Compilation Successful! Artifacts updated.")
    else:
        print("❌ Compilation Failed:")
        print(result.stderr)

if __name__ == "__main__":
    compile_contract()