import os

# Folder utama yang ingin kamu tampilkan strukturnya
ROOT_DIR = r"C:\A Program Code\CODE\Python\Tools"

# Folder yang akan diabaikan (diperluas secara otomatis)
AUTO_IGNORE_FOLDERS = {
    # Version control
    '.git', '.svn', '.hg', 
    # Node.js
    'node_modules', 'dist', 'build', '.next', '.nuxt',
    # Python
    '__pycache__', '.pytest_cache', '.mypy_cache', 'venv', 'env',
    '*.egg-info',
    # IDE
    '.vscode', '.idea', '.vs',
    # OS
    '.DS_Store', 'Thumbs.db',
    # Logs and temp
    'logs', 'temp', 'tmp', 'cache',
    # Dependencies
    'vendor', 'packages', 'bower_components'
}

def should_ignore(item_path, item_name):
    """Cek apakah item harus diabaikan"""
    # Cek nama folder
    if item_name in AUTO_IGNORE_FOLDERS:
        return True
    
    # Cek jika hidden folder/file (dimulai dengan dot)
    if item_name.startswith('.') and item_name not in ['.', '..']:
        return True
    
    # Cek jika folder node_modules (biasanya sangat besar)
    if item_name == 'node_modules' and os.path.isdir(item_path):
        return True
    
    return False

def print_tree(start_path, prefix="", max_depth=10, current_depth=0):
    if current_depth > max_depth:
        return
    
    try:
        items = sorted(os.listdir(start_path))
        # Filter items yang harus diabaikan
        items = [item for item in items if not should_ignore(os.path.join(start_path, item), item)]
        
        for i, item in enumerate(items):
            path = os.path.join(start_path, item)
            is_last = i == len(items) - 1

            connector = "└── " if is_last else "├── "
            print(prefix + connector + item)

            if os.path.isdir(path) and current_depth < max_depth:
                extension = "    " if is_last else "│   "
                print_tree(path, prefix + extension, max_depth, current_depth + 1)
                
    except PermissionError:
        print(prefix + "└── [Permission Denied]")
    except Exception as e:
        print(prefix + f"└── [Error: {str(e)}]")

# Jalankan
if __name__ == "__main__":
    print(f"📁 {os.path.basename(ROOT_DIR)}/")
    print_tree(ROOT_DIR)