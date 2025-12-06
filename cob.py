import os
import sys

def check_project_structure():
    """Check if all required files exist"""
    required_files = [
        'manage.py',
        'shipping_project/__init__.py',
        'shipping_project/settings.py',
        'shipping_project/urls.py',
        'shipping_app/__init__.py',
        'shipping_app/views.py',
        'shipping_app/urls.py',
        'shipping_app/templates/shipping_app/index.html',
    ]
    
    print("Checking project structure...")
    missing_files = []
    
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("❌ Missing files:")
        for file in missing_files:
            print(f"   - {file}")
    else:
        print("✅ All required files found!")
    
    return len(missing_files) == 0

if __name__ == "__main__":
    if check_project_structure():
        print("\n✅ Project structure is correct!")
        print("Run: python manage.py runserver")
    else:
        print("\n❌ Please create missing files first.")