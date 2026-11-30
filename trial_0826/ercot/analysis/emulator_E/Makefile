# Prompt 68 — EMULATOR knee + GP uncertainty figures (no PCM, no CRC). Run from trial_0826/ercot:
#     make -f analysis/emulator_E/Makefile knee          # figs/fig_knee_committed.png (+ knee_E_*.csv)
#     make -f analysis/emulator_E/Makefile uncertainty   # analysis/ercot_gp/figs/fig_gp_uncertainty_committed.png (+ gp_uncertainty_E*.csv)
#     make -f analysis/emulator_E/Makefile test          # toy-front tests
#     make -f analysis/emulator_E/Makefile all
PY ?= /opt/anaconda3/envs/bogp-botorch/bin/python
EMU := analysis/emulator_E
GP  := analysis/ercot_gp

.PHONY: all knee uncertainty test tables

all: knee uncertainty test

knee:
	$(PY) $(EMU)/knee_E.py all

uncertainty: knee
	$(PY) $(GP)/gp_uncertainty_E.py all

tables:
	$(PY) $(EMU)/knee_E.py tables
	$(PY) $(GP)/gp_uncertainty_E.py tables

test:
	$(PY) -m pytest $(EMU)/test_knee_E.py -q -p no:cacheprovider
