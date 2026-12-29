#!/usr/bin/env python3
import shutil, sys
required = ('python3', 'make')
missing = [name for name in required if shutil.which(name) is None]
optional = ('git', 'repo', 'javac', 'adb', 'fastboot')
print('Required host tools:')
for name in required: print(f'  {name}: {"OK" if shutil.which(name) else "MISSING"}')
print('Optional Android tools:')
for name in optional: print(f'  {name}: {"available" if shutil.which(name) else "not installed"}')
if missing:
    print('Android host tools: FAIL'); sys.exit(1)
print('Android host tools: PASS (AOSP/SDK tools optional at scaffold stage)')
