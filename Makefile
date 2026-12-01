# One-word commands for the common tasks.  Usage:  make <target>
# (Windows: use Git Bash, or run the commands after each target by hand.)

PYTHON ?= python
IMAGE  ?= eeg-signal-toolkit

.PHONY: help install test smoke run-small run-all docker-build docker-test docker-run clean

help:            ## list the commands
	@grep -E '^[a-z-]+:.*##' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-13s %s\n", $$1, $$2}'

install:         ## install the exact tested package versions
	$(PYTHON) -m pip install -r requirements-lock.txt

test:            ## fast checks on synthetic data (no download)
	$(PYTHON) -m pytest -q

smoke:           ## run the whole experiment on synthetic data (seconds, no download)
	$(PYTHON) run_cross_subject.py --synthetic --n-subjects 6 --out results_smoke

run-small:       ## real data, first 5 subjects (~40 MB download)
	$(PYTHON) run_cross_subject.py --n-subjects 5 --out results_small

run-all:         ## real data, all 104 subjects (~800 MB download, long run)
	$(PYTHON) run_cross_subject.py

docker-build:    ## build the container image
	docker build -t $(IMAGE) .

docker-test:     ## run the tests inside the container
	docker run --rm $(IMAGE) python -m pytest -q

docker-run:      ## run-small inside the container; data and results stay in ./docker-data
	docker run --rm -v "$(CURDIR)/docker-data:/data" $(IMAGE)

clean:           ## delete smoke/small outputs
	rm -rf results_smoke results_small .pytest_cache
