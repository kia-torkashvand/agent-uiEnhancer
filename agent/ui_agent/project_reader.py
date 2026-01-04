"""
React project file reader
Scans and reads relevant source files
"""
import os
from typing import List, Dict


# File extensions to process
ALLOWED_EXTENSIONS = (
    ".js", ".jsx", 
    ".ts", ".tsx",
    ".css", ".scss", ".sass",
    ".json"  # For package.json, tsconfig, etc.
)

# Directories to skip
SKIP_DIRS = {
    "node_modules",
    "build",
    "dist",
    ".git",
    "coverage",
    ".next",
    ".vite",
    "public"
}

# Files to always skip
SKIP_FILES = {
    "package-lock.json",
    "yarn.lock",
    "pnpm-lock.yaml"
}


def read_project_files(root_dir: str) -> List[Dict[str, str]]:
    """
    Recursively read all relevant React project files
    
    Args:
        root_dir: Root directory of the React project
        
    Returns:
        List of dictionaries with 'path', 'content', 'lang' keys
    """
    if not os.path.exists(root_dir):
        raise FileNotFoundError(f"Project directory not found: {root_dir}")
    
    files = []
    
    for root, dirs, filenames in os.walk(root_dir):
        # Remove skip directories from traversal
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        
        for filename in filenames:
            # Skip unwanted files
            if filename in SKIP_FILES:
                continue
            
            # Check extension
            if not filename.endswith(ALLOWED_EXTENSIONS):
                continue
            
            file_path = os.path.join(root, filename)
            relative_path = os.path.relpath(file_path, root_dir)
            
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Determine language
                lang = _get_language(filename)
                
                files.append({
                    "path": relative_path,
                    "content": content,
                    "lang": lang,
                    "size": len(content)
                })
            except Exception as e:
                print(f"Warning: Could not read {relative_path}: {e}")
                continue
    
    # Sort by importance (components first, then styles)
    files.sort(key=_file_priority)
    
    return files


def _get_language(filename: str) -> str:
    """Determine language/type from filename"""
    ext = os.path.splitext(filename)[1].lower()
    
    lang_map = {
        ".js": "javascript",
        ".jsx": "javascript-jsx",
        ".ts": "typescript",
        ".tsx": "typescript-jsx",
        ".css": "css",
        ".scss": "scss",
        ".sass": "sass",
        ".json": "json"
    }
    
    return lang_map.get(ext, "text")


def _file_priority(file_dict: Dict) -> int:
    """
    Priority for sorting files
    Lower number = higher priority
    """
    path = file_dict["path"].lower()
    
    # Highest priority: Main app files
    if "app." in path or "main." in path or "index." in path:
        return 0
    
    # High priority: Component files
    if any(path.endswith(ext) for ext in [".jsx", ".tsx"]):
        return 1
    
    # Medium priority: JavaScript/TypeScript
    if any(path.endswith(ext) for ext in [".js", ".ts"]):
        return 2
    
    # Lower priority: Styles
    if any(path.endswith(ext) for ext in [".css", ".scss", ".sass"]):
        return 3
    
    # Lowest priority: Config files
    return 4


def get_file_summary(files: List[Dict[str, str]]) -> Dict:
    """
    Generate summary statistics about the project files
    
    Args:
        files: List of file dictionaries
        
    Returns:
        Summary statistics
    """
    summary = {
        "total_files": len(files),
        "total_size": sum(f["size"] for f in files),
        "by_language": {},
        "components": []
    }
    
    for file in files:
        lang = file["lang"]
        summary["by_language"][lang] = summary["by_language"].get(lang, 0) + 1
        
        # Track component files
        if file["lang"] in ["javascript-jsx", "typescript-jsx"]:
            summary["components"].append(file["path"])
    
    return summary
