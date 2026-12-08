all: install

install:
	uv sync

snake:
	uv run snakemake -c4 -p --use-conda --conda-prefix /goinfre/nbodin/conda-envs

