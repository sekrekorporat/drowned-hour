#!/usr/bin/env python3
import os, sys
os.execv(sys.executable, [sys.executable, '/work/gameloop/watchdog.py', 'drowned-hour'] + sys.argv[1:])
