PYTHON ?= python3

.PHONY: validate validate-workbuddy test check install-local-dry-run install-local

validate:
	$(PYTHON) scripts/validate-plugins.py

validate-workbuddy:
	$(PYTHON) scripts/validate-plugins.py --with-workbuddy-cli

test:
	$(PYTHON) -m unittest discover -s scripts -p "test_*.py" -v

check: test validate

install-local-dry-run:
	$(PYTHON) scripts/install-local.py --plugin xstack --dry-run

install-local:
	$(PYTHON) scripts/install-local.py --plugin xstack
