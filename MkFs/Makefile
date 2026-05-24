ENV_NAME=md2ipynb
PYTHON=python

.PHONY: create env remove convert run clean

PROJECT_DIR := $(HOME)/Documentos/GitHub/Docs-SrAnderson-mio/learn-quarto/dev/Programs/Utils/4extensionsOfFiles/4mds/2ipynb

LOG_DIR := $(HOME)/md2ipynb_logs

create:
	micromamba env create -f ../Envs/md2ipynb.yml -y

TARGET ?= $(PWD)

run:
	@mkdir -p $(LOG_DIR)

	@TIMESTAMP=$$(date +%Y%m%d_%H%M%S); \
	PYTHON_LOG="$(LOG_DIR)/md2ipynb_python_$$TIMESTAMP.log"; \
	echo "[RUN] md2ipynb.py"; \
	echo "[TARGET] $(TARGET)"; \
	echo "[LOG] $$PYTHON_LOG"; \
	micromamba run -n $(ENV_NAME) \
		python3 $(PROJECT_DIR)/md2ipynb.py "$(TARGET)" \
		> "$$PYTHON_LOG" 2>&1; \
	echo "[OK] Completed"

remove:
	micromamba env remove -n $(ENV_NAME)

clean:
	rm -f *.ipynb