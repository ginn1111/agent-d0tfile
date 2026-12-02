FROM nousresearch/hermes-sandbox:desktop

USER root

RUN apt-get update && apt-get install -y \
    gh \
    git \
    jq \
    curl \
    wget \
    ripgrep \
    fd-find \
    tree \
    unzip \
    && rm -rf /var/lib/apt/lists/*

ENV HOME=/root
ENV USER=root
ENV LOGNAME=root

ENV XDG_CACHE_HOME=/root/.cache
ENV XDG_CONFIG_HOME=/root/.config
ENV XDG_DATA_HOME=/root/.local/share
ENV XDG_RUNTIME_DIR=/root/.runtime

RUN mkdir -p \
    $XDG_CACHE_HOME \
    $XDG_CONFIG_HOME \
    $XDG_DATA_HOME \
    $XDG_RUNTIME_DIR \
    && chmod 700 $XDG_RUNTIME_DIR

WORKDIR /root
