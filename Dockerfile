# Container with the exact environment used for the benchmark.
#   docker build -t eeg-signal-toolkit .
#   docker run --rm -v "$PWD/docker-data:/data" eeg-signal-toolkit
FROM python:3.13-slim

# Don't write .pyc files, print output immediately
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    MNE_DATA=/data/mne_data \
    MPLBACKEND=Agg

WORKDIR /app

# 1) Install packages first, so this slow layer is cached when only code changes
COPY requirements-lock.txt .
RUN pip install --no-cache-dir -r requirements-lock.txt

# 2) Copy the code
COPY bci/ bci/
COPY tests/ tests/
COPY run_cross_subject.py pytest.ini ./

# Downloaded EEG, the preprocessed cache and results all go to /data
VOLUME ["/data"]

# Default: real-data run on 5 subjects. Override, e.g.:
#   docker run --rm eeg-signal-toolkit python -m pytest -q
CMD ["python", "run_cross_subject.py", "--n-subjects", "5", "--cache", "/data/cache", "--out", "/data/results"]
