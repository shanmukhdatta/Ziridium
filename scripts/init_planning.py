#!/usr/bin/env python3
"""Repository convenience entry point for the portable workspace initializer."""
import runpy
import sys
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'.agents/skills/objective-to-architecture/scripts'
sys.path.insert(0,str(p))
if __name__=='__main__': runpy.run_path(str(p/'init_planning.py'),run_name='__main__')
