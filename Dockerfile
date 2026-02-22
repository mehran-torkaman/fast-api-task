FROM docker.injast.life/library/python:3.9-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install -U pip && pip install -r requirements.txt

COPY . .

RUN useradd -m apptask && chown -R apptask:apptask /app

USER apptask

EXPOSE 8000

CMD ["gunicorn", "main:app", "-k", "uvicorn.workers.UvicornWorker", "-b 0.0.0.0:8000", "-w 2"]
