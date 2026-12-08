YAML_FILE	:= config/config.yaml
MK_FILE		:= config.mk

-include $(MK_FILE)

all: install

install:
	uv sync

snake:
	uv run snakemake -c4 -p --use-conda --conda-prefix /goinfre/nbodin/conda-envs

yaml: $(MK_FILE)
	@echo "Generated $(MK_FILE) from $(YAML_FILE)."

$(MK_FILE): $(YAML_FILE) src/wsg_qc/yaml_to_mk.py
	uv run src/wsg_qc/yaml_to_mk.py $(YAML_FILE) $(MK_FILE)

.PHONY: all install snake yaml