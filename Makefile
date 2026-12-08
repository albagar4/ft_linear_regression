PYTHON	= python3.13
VENV	= env
PY		= $(VENV)/bin/python

LR		= 0.1
ITER	= 1000
DATA	= data/data.csv
RESULTS	= data/results.csv

all: train

$(VENV):
	$(PYTHON) -m venv $(VENV)
	@if [ -f requirements.txt ]; then $(PY) -m pip install -q -r requirements.txt; fi

venv: $(VENV)

train: $(VENV)
	$(PY) train.py $(LR) $(ITER) $(DATA)
	@echo "Thetas saved in $(RESULTS):"
	@cat $(RESULTS)

predict: $(VENV)
	$(PY) predict.py

plot: $(VENV)
	$(PY) plot.py

precision: $(VENV)
	$(PY) precision.py

test: $(VENV)
	@PY=$(PY) LR=$(LR) ITER=$(ITER) DATA=$(DATA) bash run_tests.sh

clean:
	rm -rf __pycache__ linear_regression/__pycache__
	rm -f $(RESULTS)

fclean: clean
	rm -rf $(VENV)

re: fclean venv

.PHONY: all venv train predict plot precision test clean fclean re
