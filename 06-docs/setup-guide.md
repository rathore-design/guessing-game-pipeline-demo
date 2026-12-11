# Setup Guide

## Run the game

```bash
cd 02-application
PYTHONPATH=src python3 -m app
```

## Run tests

Create and activate an isolated environment from the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r 02-application/requirements.txt
cd 02-application
PYTHONPATH=src python3 -m pytest ../03-tests
```