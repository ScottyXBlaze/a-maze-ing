VENV = .venv
BIN = ${VENV}/bin
PY = $(BIN)/python3
PIP = $(BIN)/pip
RM = rm -rf

C_RESET		= \033[0m
C_GREEN		= \033[032m
C_BLUE		= \033[034m
C_MAGENTA	= \033[035m

${VENV}:
	@if [ ! -d ${VENV} ]; then \
		echo "$(C_BLUE)Creating virtual environment...$(C_RESET)"; \
		python3 -m venv ${VENV}; \
		$(PIP) install --upgrade pip; \
		$(PIP) install lib/mlx-2.2-py3-none-any.whl; \
		$(PIP) install -r requirement.txt; \
		echo "${C_MAGENTA}Project dependencies installed${C_RESET}"; \
	fi


run: ${VENV}
	@${PY} a_maze_ing.py config.txt

install: ${VENV}

debug: ${VENV}
	@${PY} -m pdb a_maze_ing.py config.txt

clean:
	@${RM} .mypy_cache
	@${RM} */__pycache__
	@${RM} */*/__pycache__
	@echo "${C_GREEN}Our project environment is clean${C_RESET}"

lint: ${VENV}
	@${PY} -m flake8 . --exclude=${VENV}
	@${PY} -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
	@echo "${C_BLUE}Everything is safe${C_RESET}"

lint-strict: ${VENV}
	@${PY} -m flake8 . --exclude=${VENV}
	@${PY} -m mypy . --strict
	@echo "${C_BLUE}Everything is safe${C_RESET}"

re: delete install

.PHONY: install run clean lint lint-strict
