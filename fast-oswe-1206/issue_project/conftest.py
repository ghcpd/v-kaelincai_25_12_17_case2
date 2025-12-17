import os
import sys

# Ensure the src directory is on the import path so tests can import
# the logistics package using `import logistics`.
src_path = os.path.join(os.path.dirname(__file__), "src")
if src_path not in sys.path:
    sys.path.insert(0, src_path)
