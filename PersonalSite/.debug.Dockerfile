FROM node:22-bullseye

WORKDIR /app

ARG HUGO_VERSION
RUN echo ${HUGO_VERSION}
ENV PACKAGE hugo_${HUGO_VERSION}_Linux-64bit.tar.gz

RUN apt-get update && \
    apt-get install -y \
    git \
    openssh-client \
    python3 \
    make \
    g++ \
    && apt-get clean && \
    rm -rf /var/lib/apt/lists/*


ADD https://github.com/gohugoio/hugo/releases/download/v${HUGO_VERSION}/${PACKAGE} /tmp
RUN tar xzvf "/tmp/${PACKAGE}" -C /usr/local/bin \
    && rm -fr "/tmp/${PACKAGE}"



RUN hugo version

EXPOSE 1313


# CMD hugo server --bind="0.0.0.0" 
