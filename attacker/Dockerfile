FROM python:3.11-slim

RUN apt-get update && apt-get install -y \
    iproute2 \
    iputils-ping \
    net-tools \
    tcpdump \
    && rm -rf /var/lib/apt/lists/*

RUN pip install scapy

WORKDIR /app

COPY . /app/

CMD ["bash"]