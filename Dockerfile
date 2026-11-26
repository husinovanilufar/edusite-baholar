# Ko'p bosqichli (multi-stage) build: test bosqichi + yengil ishchi image
FROM python:3.12-slim AS test
WORKDIR /src
COPY requirements*.txt ./
RUN pip install --no-cache-dir -r requirements-dev.txt
COPY . .
RUN pytest -q -p no:cacheprovider && touch /tmp/testlar-otdi

FROM python:3.12-slim AS runtime
ARG APP_VERSION=dev
ENV APP_VERSION=${APP_VERSION}
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd -u 1000 app
COPY app/ app/
# test bosqichiga bog'liqlik: testlar o'tmasa, image yig'ilmaydi
COPY --from=test /tmp/testlar-otdi /tmp/
USER app
EXPOSE 5000
HEALTHCHECK CMD python -c "import urllib.request;urllib.request.urlopen('http://localhost:5000/health')"
CMD ["gunicorn", "-b", "0.0.0.0:5000", "-w", "2", "app.main:app"]
