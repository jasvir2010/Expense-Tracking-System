import os
import sys

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
print(f"Project root: {project_root}")
backend_path = os.path.join(project_root, 'backend')
print(f"Backend path: {backend_path}")

if project_root not in sys.path:
    sys.path.insert(0, project_root)
if backend_path not in sys.path:
    sys.path.insert(0, backend_path)
