FROM node:22-alpine

WORKDIR /app

ARG HUGO_VERSION
ENV PACKAGE hugo_${HUGO_VERSION}_Linux-64bit.tar.gz

RUN apk update && apk add \
    git\
    openssh\
    python3 make g++\
    && rm -rf /var/cache/apk/*

ADD https://github.com/gohugoio/hugo/releases/download/v${HUGO_VERSION}/${PACKAGE} /tmp
RUN tar xzvf "/tmp/${PACKAGE}" hugo -C /usr/local/bin \
    && rm -fr "/tmp/${PACKAGE}"


RUN hugo version

EXPOSE 1313


RUN npm install -g firebase-tools
RUN firebase --version

# CMD hugo server --bind="0.0.0.0" 
