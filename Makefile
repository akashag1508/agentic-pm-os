# make setup, make demo, make test, make skills
PY := $(if $(wildcard .venv/Scripts/python.exe),.venv/Scripts/python,.venv/bin/python)

setup:
	python -m venv .venv
	$(PY) -m pip install -q -r requirements.txt

demo:
	$(PY) demo.py

test:
	$(PY) -m pytest

skills:
	$(PY) skills/package.py

clean:
	rm -rf out dist .pytest_cache

.PHONY: setup demo test skills clean
