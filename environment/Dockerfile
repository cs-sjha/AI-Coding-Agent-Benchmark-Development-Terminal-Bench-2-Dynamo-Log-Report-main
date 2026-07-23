FROM python:latest

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY environment/access.log /app/access.log
COPY environment/solution_hint.py /app/solution_hint.py
