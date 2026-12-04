#!/usr/bin/env python3
"""Repository convenience entry point for the portable checkpoint helper."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'.agents/skills/objective-to-architecture/scripts'))
from planning_checkpoint import main
if __name__=='__main__': raise SystemExit(main())
