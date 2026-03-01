FROM debian:stable-slim

RUN apt-get update && apt-get install -y \
    ftp \
	netbase \
    iproute2 \
    iputils-ping \
    net-tools \
    && rm -rf /var/lib/apt/lists/*

CMD ["bash"]