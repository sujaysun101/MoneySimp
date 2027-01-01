FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
RUN useradd --create-home --uid 10001 appuser
WORKDIR /app
COPY backend ./backend
USER appuser
HEALTHCHECK --interval=30s --timeout=5s --retries=3 CMD python -c "import backend.ledger" || exit 1
CMD ["python", "-c", "import backend.ledger; print('moneysimp-ledger ready')"]
