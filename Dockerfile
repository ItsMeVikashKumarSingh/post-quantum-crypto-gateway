FROM python:3.11-slim-bookworm

# Install build dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    cmake \
    git \
    libssl-dev \
    && rm -rf /var/lib/apt/lists/*

# Build and install liboqs (C library)
RUN git clone --depth 1 --branch 0.10.0 https://github.com/open-quantum-safe/liboqs.git /tmp/liboqs \
    && cmake -S /tmp/liboqs -B /tmp/liboqs/build -DBUILD_SHARED_LIBS=ON \
    && cmake --build /tmp/liboqs/build --parallel 4 \
    && cmake --build /tmp/liboqs/build --target install \
    && rm -rf /tmp/liboqs

# Set shared library path so python can find liboqs.so
ENV LD_LIBRARY_PATH=/usr/local/lib:$LD_LIBRARY_PATH

# Clone and install liboqs-python wrapper
RUN git clone --depth 1 --branch 0.10.0 https://github.com/open-quantum-safe/liboqs-python.git /tmp/liboqs-python \
    && cd /tmp/liboqs-python \
    && pip install . \
    && rm -rf /tmp/liboqs-python

# Create application directory
WORKDIR /app

# Copy and install python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Expose port and start application (Port 7860 is required for Hugging Face Spaces)
EXPOSE 7860
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "7860"]
