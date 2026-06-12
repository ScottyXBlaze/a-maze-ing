VENV = .venv
PY = ${VENV}/bin/python3
RM = rm -rf

UV = uv
REQUIREMENTS = requirements.txt

C_RESET		= \033[0m
C_GREEN		= \033[032m
C_BLUE		= \033[034m
C_MAGENTA	= \033[035m

CACHE		= $(shell find . -name ".mypy_cache" -o -name "__pycache__" -d)

${VENV}:
	@if [ ! -d ${VENV} ]; then \
		echo "$(C_BLUE)Creating virtual environment...$(C_RESET)"; \
		${UV} venv ; \
		${UV} pip install --upgrade pip; \
		${UV} pip install -r ${REQUIREMENTS}; \
		echo "${C_MAGENTA}Project dependencies installed${C_RESET}"; \
	fi

run: ${VENV}
	@${PY} a_maze_ing.py config.conf

install: ${VENV}

debug: ${VENV}
	@${PY} -m pdb a_maze_ing.py config.conf

clean:
	@echo "${C_BLUE}Removing temporary files or caches\n...${C_RESET}"
	@${RM} $(CACHE)
	@echo "${C_GREEN}Our project environment is clean${C_RESET}"

fclean: clean
	@echo "${C_BLUE}Removing Virtual Environment${C_RESET}"
	@${RM} $(VENV)


lint: ${VENV}
	@echo "${C_BLUE}Running flake8\n...${C_RESET}"
	@${PY} -m flake8 . --exclude=${VENV}
	@echo "${C_BLUE}Running mypy --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs\n...${C_BLUE}"
	
	@${PY} -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
	@echo "${C_BLUE}Everything is safe${C_RESET}"

lint-strict: ${VENV}
	@echo "${C_BLUE}Running flake8\n...${C_RESET}"
	@${PY} -m flake8 . --exclude=${VENV}
	@echo "${C_GREEN}flake8 done successfully\n\n${C_RESET}"
	@echo "${C_BLUE}Running mypy --strict${C_RESET}"
	@echo "${C_MAGENTA}Note: 'mlx' is a third-party library without type hints; related mypy warnings are expected.${C_RESET}"
	@echo "${C_BLUE}...${C_RESET}"
	@${PY} -m mypy . --strict

.PHONY: install run clean lint lint-strict
