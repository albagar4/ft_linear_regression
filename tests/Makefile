# Test suite: it isn't part of the 42 delivery.
# Run it from the project root with: make -C tests
# You can change the training values: make -C tests LR=0.5 ITER=200

ROOT	= ..
PY		= env/bin/python

LR		= 0.1
ITER	= 1000
DATA	= data/data.csv

test:
	@$(MAKE) -s -C $(ROOT) venv
	@PY=$(PY) LR=$(LR) ITER=$(ITER) DATA=$(DATA) bash run_tests.sh

.PHONY: test
