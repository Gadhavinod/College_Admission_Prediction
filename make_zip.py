import os
import zipfile

def create_zip():
    source_dir = r"r:\CollegeAdmissionPrediction"
    zip_path = r"r:\CollegeAdmissionPrediction_Share.zip"
    
    # Folders to exclude
    excludes = ['venv', '__pycache__', '.git', '.idea', '.vscode']
    
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(source_dir):
            # Modify dirs in-place to exclude unwanted directories
            dirs[:] = [d for d in dirs if d not in excludes]
            
            for file in files:
                if file.endswith('.zip') or file.endswith('.pyc'):
                    continue
                    
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, source_dir)
                zipf.write(file_path, arcname)

    print(f"Zip file created successfully at: {zip_path}")

if __name__ == "__main__":
    create_zip()
