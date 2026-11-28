## The code needs following packages:

MODULE CODE:
import matplotlib.pyplot as plt
import pandas as pd



USER CODE:
from pathlib import Path
import sys
raw_dir = Path(__file__).resolve().parent.parent / "raw"
sys.path.insert(0, str(raw_dir))

import module 