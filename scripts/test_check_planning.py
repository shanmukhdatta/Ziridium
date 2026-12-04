"""Run portable regression tests using the existing repository command."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'.agents/skills/objective-to-architecture/scripts'))
from test_planning import PlanningTests
