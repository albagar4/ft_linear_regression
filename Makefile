PYTHON	= python3.13
VENV	= env
PY		= $(VENV)/bin/python

all: train

$(VENV):
	$(PYTHON) -m venv $(VENV)
	$(PY) -m pip install -q -r requirements.txt

venv: $(VENV)

train: $(VENV)
	$(PY) train.py

predict: $(VENV)
	$(PY) predict.py

plot: $(VENV)
	$(PY) plot.py

precision: $(VENV)
	$(PY) precision.py

clean:
	rm -rf linear_regression/__pycache__ data/results.csv

fclean: clean
	rm -rf $(VENV)

re: fclean venv

.PHONY: all venv train predict plot precision clean fclean re
