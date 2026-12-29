PYTHON ?= python3

.PHONY: qm-android-help qm-android-check qm-android-host-test qm-android-tools check-layout

qm-android-help:
	@printf '%s\n' 'qmjyOS-Android targets:' '  qm-android-check      Run all scaffold checks' '  check-layout          Validate required directories' '  qm-android-host-test  Run host regression tests' '  qm-android-tools      Report available build tools'

qm-android-check: check-layout qm-android-host-test qm-android-tools

check-layout:
	@$(PYTHON) tools/check_layout.py

qm-android-host-test:
	@$(PYTHON) -m unittest discover -s tests/host -p 'test_*.py' -v

qm-android-tools:
	@$(PYTHON) tools/check_tools.py
