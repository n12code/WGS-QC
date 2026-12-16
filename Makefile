YAML_FILE			:= config/config.yaml
LOCAL_YAML_FILE		:= config/local.yaml
MK_FILE				:= config.mk
SRC_DIR				:= src/wgs_qc
WORKFLOW_CONDA_ENVS := workflow/envs

RUN					:= uv run

-include $(MK_FILE)






all: install

install:
	uv sync

snake:
	$(RUN) snakemake --cores $(RESOURCES_MAX_CORES) --resources mem_mb=$$(($(RESOURCES_MAX_RAM_GB)*1024)) --default-resources mem_mb=1024 -p --use-conda --conda-prefix $(PATH_CONDA_ENVS)

snake_dry:
	$(RUN) snakemake --cores $(RESOURCES_MAX_CORES) --resources mem_mb=$$(($(RESOURCES_MAX_RAM_GB)*1024)) --default-resources mem_mb=1024 -p -n --use-conda --conda-prefix $(PATH_CONDA_ENVS)

snake_re:
	$(RUN) snakemake --cores $(RESOURCES_MAX_CORES) --resources mem_mb=$$(($(RESOURCES_MAX_RAM_GB)*1024)) --default-resources mem_mb=1024 --rerun-incomplete --use-conda --conda-prefix $(PATH_CONDA_ENVS)

yaml: $(MK_FILE)
	@echo "Generated $(MK_FILE) from $(YAML_FILE)."

pin:
	$(RUN) snakedeploy pin-conda-envs --conda-frontend conda workflow/envs/*.yaml

samples:
	$(RUN) $(SRC_DIR)/select_samples.py $(PATH_CANDIDATES) $(PATH_SAMPLES) 


$(MK_FILE): $(YAML_FILE) $(wildcard $(LOCAL_YAML_FILE)) $(SRC_DIR)/yaml_to_mk.py
	$(RUN) $(SRC_DIR)/yaml_to_mk.py $(YAML_FILE) $(MK_FILE) $(wildcard $(LOCAL_YAML_FILE))





.PHONY: all install snake snake_dry snake_re yaml pin samples