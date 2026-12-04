#!/usr/bin/env python3
"""Repository convenience entry point for the portable planning validator."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'.agents/skills/objective-to-architecture/scripts'))
from planning_validator import main, check, CORE_GATES
if __name__=='__main__': raise SystemExit(main())
