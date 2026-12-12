FROM ubuntu:24.04
ARG TARGETARCH
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl unzip zip && rm -rf /var/lib/apt/lists/*
RUN case "$TARGETARCH" in amd64) asset=x86_64; checksum=7de765ccbb9c2ae685c5394c70518a1a948801fb488ea419150fb54f5b41bd0b ;; arm64) asset=arm64; checksum=82e66fff67936a081f05995bade42f29558753b5a98e953a50890afd17f04c9b ;; *) exit 1 ;; esac && \
    curl -fL --retry 3 "https://github.com/BeamMP/BeamMP-Server/releases/download/v3.9.3/BeamMP-Server.ubuntu.24.04.$asset" -o /usr/local/bin/BeamMP-Server && \
    echo "$checksum  /usr/local/bin/BeamMP-Server" | sha256sum -c - && chmod +x /usr/local/bin/BeamMP-Server
WORKDIR /server
COPY mods.txt /app/mods.txt
COPY mods/ /app/mods/
COPY scripts/setup.sh /app/setup.sh
COPY scripts/entrypoint.sh /app/entrypoint.sh
RUN chmod +x /app/setup.sh /app/entrypoint.sh
ENTRYPOINT ["/app/entrypoint.sh"]
