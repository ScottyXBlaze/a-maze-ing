VENV = .venv
BIN = ${VENV}/bin
PY3 = ${BIN}/python3

${VENV}:
	@if [ ! -d ${VENV} ]; then \
		python3 -m venv ${VENV}; \
		${PY3} -m pip install --upgrade pip; \
		${PY3} -m pip install lib/mlx-2.2-py3-none-any.whl; \
		${PY3} -m pip install -r requirement.txt; \
	fi


install: ${VENV}

lint: ${VENV}
	@flake8 . --exclude=${VENV}
	@mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict: ${VENV}
	@flake8 . --exclude=${VENV}
	@mypy . --strict


.PHONY:install


