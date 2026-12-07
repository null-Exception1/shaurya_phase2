FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    socat \
    && rm -rf /var/lib/apt/lists/*

RUN useradd -m -s /bin/bash ctf

WORKDIR /home/ctf

COPY chal /home/ctf/chal
COPY flag.txt /home/ctf/flag.txt

RUN chmod 755 /home/ctf/chal && \
    chmod 444 /home/ctf/flag.txt && \
    chown -R root:ctf /home/ctf && \
    ln -s /home/ctf/flag.txt /flag.txt

USER ctf
EXPOSE 1337

CMD ["socat", "-T60", "TCP-LISTEN:1337,reuseaddr,fork", "EXEC:/home/ctf/chal,stderr"]
