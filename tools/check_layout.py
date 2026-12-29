#!/usr/bin/env python3
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ('build', 'kernel/config', 'kernel/patches', 'android/hal', 'android/aidl', 'android/sepolicy', 'android/init', 'android/system-services', 'device/common', 'compatibility/cts', 'compatibility/vts', 'tools', 'tests/host', 'docs')
missing = [p for p in REQUIRED if not (ROOT / p).is_dir()]
if missing:
    print('Android scaffold layout: FAIL')
    for path in missing: print(f'  missing: {path}')
    sys.exit(1)
print(f'Android scaffold layout: PASS ({len(REQUIRED)} required directories)')
