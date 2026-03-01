FROM debian:stable-slim

RUN apt-get update && apt-get install -y \
    vsftpd \
    iproute2 \
    iputils-ping \
    net-tools \
    && rm -rf /var/lib/apt/lists/*

RUN useradd -m ftpuser && echo "ftpuser:ftp123" | chpasswd

RUN printf "listen=YES\n\
listen_ipv6=NO\n\
anonymous_enable=NO\n\
local_enable=YES\n\
write_enable=YES\n\
pasv_enable=NO\n" > /etc/vsftpd.conf

CMD ["/usr/sbin/vsftpd", "/etc/vsftpd.conf"]