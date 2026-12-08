# Multi-stage build: build a wheel, then install it into a slim runtime image.
FROM python:3.12-slim AS build
WORKDIR /src
RUN pip install --no-cache-dir build
COPY pyproject.toml README.md LICENSE ./
COPY src ./src
RUN python -m build --wheel --outdir /dist

FROM python:3.12-slim
RUN useradd --create-home app
WORKDIR /home/app
COPY --from=build /dist/*.whl /tmp/
RUN pip install --no-cache-dir /tmp/*.whl && rm /tmp/*.whl
USER app
# Replaced by the search API server once the api module lands.
CMD ["python", "-m", "mini_google"]
