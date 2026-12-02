# Targets that are not files. docs, dist and tests are also folders of the
# repository: without .PHONY, make would take them as up to date.
.PHONY: all dist upload install-dev lint typecheck check tests \
	tests-readonly docs clean

# Python used to create the environment: the latest version supported. Any
# version from 3.11 (requires-python) works, e.g. make PYTHON=python3.11.
PYTHON ?= python3.15

# Named "venv" because [tool.pyright] looks for the environment there.
VENV = venv
VENV_READY = $(VENV)/.installed

all: dist

# Source distribution (sdist), built with the [build-system] of
# pyproject.toml. dist/ is emptied first, so upload sends only this build.
dist: $(VENV_READY)
	rm -rf dist
	$(VENV)/bin/python -m build --sdist

upload: dist
	$(VENV)/bin/twine upload dist/*

# Created on the first command and reinstalled when pyproject.toml changes.
# An existing environment is not created again, so its Python is kept.
$(VENV_READY): pyproject.toml
	test -x $(VENV)/bin/python || $(PYTHON) -m venv $(VENV)
	$(VENV)/bin/python -c 'import sys; sys.exit(sys.version_info < (3, 11) and "$(VENV) usa Python %s.%s; se requiere 3.11 o superior: rm -rf $(VENV)" % sys.version_info[:2])'
	$(VENV)/bin/python -m pip install --upgrade pip
	$(VENV)/bin/python -m pip install -e .
	$(VENV)/bin/python -m pip install --group dev
	touch $(VENV_READY)

install-dev: $(VENV_READY)

lint: $(VENV_READY)
	$(VENV)/bin/ruff check .

# Both check against the venv interpreter, so each Python version (3.11 to
# 3.15 in CI) is checked with its own rules.
typecheck: $(VENV_READY)
	$(VENV)/bin/mypy
	$(VENV)/bin/pyright --pythonpath $(VENV)/bin/python

check: lint typecheck

tests: $(VENV_READY)
	$(VENV)/bin/python tests/run.py

# Subset run by the CI: the tests without network and the ones that only
# read from the API (they do not issue, cancel nor send BHEs).
tests-readonly: $(VENV_READY)
	$(VENV)/bin/python tests/run.py api_client.test_cliente
	$(VENV)/bin/python tests/run.py bhe.boletas.test_listar_bhes
	$(VENV)/bin/python tests/run.py bhe.boletas.test_obtener_detalle_bhe
	$(VENV)/bin/python tests/run.py bhe.boletas.test_descargar_pdf_bhe
	$(VENV)/bin/python tests/run.py bhe.boletas.test_calcular_monto_bruto
	$(VENV)/bin/python tests/run.py bhe.boletas.test_calcular_monto_liquido
	$(VENV)/bin/python tests/run.py bhe.receptores.test_listar_receptores
	$(VENV)/bin/python tests/run.py bhe.receptores.test_obtener_detalle_receptor
	$(VENV)/bin/python tests/run.py bhe.servicios.test_listar_servicios
	$(VENV)/bin/python tests/run.py bhe.servicios.test_obtener_detalle_servicio

# sphinx-apidoc -f regenerates the .rst of the API reference, so new modules
# are added to it.
docs: $(VENV_READY)
	$(VENV)/bin/sphinx-apidoc -f -o docs bhexpress
	$(VENV)/bin/sphinx-build -b html docs docs/_build/html

clean:
	rm -rf dist build bhexpress.egg-info .ruff_cache .mypy_cache
	find . -type d -name __pycache__ -not -path './$(VENV)/*' -exec rm -rf {} +
