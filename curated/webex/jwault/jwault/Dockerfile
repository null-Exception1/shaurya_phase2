FROM python:3.14.2-slim-trixie
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN chmod -R a-w /app && chmod a+w /app/static
USER nobody
CMD ["gunicorn", "-b", "0.0.0.0:3000", "-w", "1", "app:app"]
