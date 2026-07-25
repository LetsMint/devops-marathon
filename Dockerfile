
# Stage 1: Builder stage
FROM python:3.9 as builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# Stage 2: Final lightweight runtime stage
FROM python:3.9-slim
WORKDIR /app
# Copy installed packages from builder stage
COPY --from=builder /root/.local /root/.local
COPY app.py .
ENV PATH=/root/.local/bin:$PATH

CMD ["python", "app.py"]

