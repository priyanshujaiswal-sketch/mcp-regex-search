from mcp.server.fastmcp import FastMCP
import os
import re

# Initialize the server
mcp = FastMCP("local-regex-search")

# Define extensions to IGNORE (Images, binaries, etc.)
IGNORED_EXTENSIONS = {
    '.png', '.jpg', '.jpeg', '.gif', '.bmp', '.svg', '.ico', 
    '.webp', '.pdf', '.zip', '.tar', '.gz', '.exe', '.bin', 
    '.pyc', '.dll', '.so', '.dylib', '.class'
}

# Define directories to always skip
IGNORED_DIRS = {'.git', 'node_modules', '__pycache__', '.idea', '.vscode', 'dist', 'build', 'venv', 'env'}

@mcp.tool()
def search_files(directory_path: str, pattern: str) -> str:
    """
    Recursively searches for a regex pattern in a directory. 
    Ignores images and binary files.
    Returns: A string listing the File Path, Line Number, and Matched Content.
    """
    results = []
    
    
    try:
        regex = re.compile(pattern, re.IGNORECASE)
    except re.error as e:
        return f"Invalid Regex Pattern: {str(e)}"

    if not os.path.exists(directory_path):
        return "Error: The specified directory does not exist."

    for root, dirs, files in os.walk(directory_path):
        # Skip ignored directories
        dirs[:] = [d for d in dirs if d not in IGNORED_DIRS]

        for file in files:
            file_ext = os.path.splitext(file)[1].lower()
            if file_ext in IGNORED_EXTENSIONS:
                continue

            full_path = os.path.join(root, file)

            try:
                # Read file content
                with open(full_path, 'r', encoding='utf-8', errors='ignore') as f:
                    for line_idx, line in enumerate(f, 1):
                        if regex.search(line):
                            clean_line = line.strip()[:200]
                            results.append(f"File: {full_path} | Line: {line_idx} | Content: {clean_line}")
            except Exception:
                continue

    if not results:
        return "No matches found."

    return "\n".join(results)

if __name__ == "__main__":
    mcp.run()