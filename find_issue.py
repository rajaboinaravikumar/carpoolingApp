import os
import sys

print("=== FINDING THE ISSUE ===")
print(f"Current directory: {os.getcwd()}")

# List all files
print("\nFiles in current directory:")
for file in os.listdir('.'):
    print(f"  {file}")

print("\nFiles in app directory:")
if os.path.exists('app'):
    for file in os.listdir('app'):
        print(f"  {file}")
else:
    print("  ❌ app directory doesn't exist!")

# Check main.py content
main_path = os.path.join('app', 'main.py')
if os.path.exists(main_path):
    print(f"\n✅ main.py exists at: {main_path}")
    print("Content of main.py:")
    with open(main_path, 'r') as f:
        content = f.read()
        print("--- START CONTENT ---")
        print(content)
        print("--- END CONTENT ---")
        
    # Check if 'app' is in the content
    if 'app = FastAPI()' in content:
        print("✅ 'app = FastAPI()' found in main.py")
    else:
        print("❌ 'app = FastAPI()' NOT found in main.py")
else:
    print(f"❌ main.py not found at: {main_path}")

print("\n=== DEBUG COMPLETE ===")