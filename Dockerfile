# Use the official Kali Linux rolling base image
FROM kalilinux/kali-rolling

# Set non-interactive mode for apt
ENV DEBIAN_FRONTEND=noninteractive

# Install essential penetration testing tools and Python
RUN apt-get update && apt-get install -y --no-install-recommends \
    nmap \
    masscan \
    hydra \
    sqlmap \
    python3 \
    python3-pip \
    iproute2 \
    && rm -rf /var/lib/apt/lists/*

# Set up working directory
WORKDIR /app

# Copy requirement files and install native fallbacks
COPY requirements.txt .
RUN pip3 install --no-cache-dir --break-system-packages -r requirements.txt

# Copy source code
COPY . /app/

# Set the default entrypoint to the core CLI
ENTRYPOINT ["python3", "-m", "watchtower_offensive.cli"]
