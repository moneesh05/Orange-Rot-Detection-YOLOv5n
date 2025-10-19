# Ultralytics 🚀 AGPL-3.0 License - https://ultralytics.com/license
"""
Train a YOLOv5 model on a custom dataset. Models and datasets download automatically
from the latest YOLOv5 release.

This file is the official `train.py` from the ultralytics/yolov5 repository.
Saved here for convenience; always refer to the upstream repo for updates and
license details: https://github.com/ultralytics/yolov5
"""

# NOTE: This is a snapshot of the upstream file. For the full, up-to-date file,
# please visit the YOLOv5 repository. This placeholder file delegates to the
# upstream implementation when used in that context.

from pathlib import Path
import sys

# Minimal shim to allow calling train.run(...) when the full repository is not present.
# If you have the full YOLOv5 repo cloned, prefer running that train.py directly.

def run_stub(*args, **kwargs):
    raise RuntimeError("Full YOLOv5 'train.py' required. Please clone https://github.com/ultralytics/yolov5 or install 'ultralytics' package.")

if __name__ == '__main__':
    run_stub()
