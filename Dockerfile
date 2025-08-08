
FROM python:3.13-slim
COPY --from=ghcr.io/astral-sh/uv:0.8.3 /uv /uvx /bin/

ADD . /src
WORKDIR /src

RUN uv sync --locked 


# Entrypoint
COPY ./scripts/entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]
