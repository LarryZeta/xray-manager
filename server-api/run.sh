#!/bin/bash

python3 -m venv env
source env/bin/activate
pip install --no-cache-dir --upgrade -r ./requirements.txt
cd app
nohup ~/server-api/env/bin/uvicorn main:app --host 127.0.0.0 --port 10080 &