import sys
from pathlib import Path

# Add ROOT to paths - it is needed for imports, if the agent is running by `adk web`
ROOT = str(Path(__file__).resolve().parents[2])
sys.path.append(ROOT)

from . import agent
