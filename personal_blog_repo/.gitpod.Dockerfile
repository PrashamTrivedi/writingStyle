FROM gitpod/workspace-full:2022-09-03-08-31-56

ENV VERSION 0.102.3
ENV PACKAGE hugo_${VERSION}_Linux-64bit.deb


ADD https://github.com/gohugoio/hugo/releases/download/v${VERSION}/${PACKAGE} /tmp
RUN  sudo dpkg -i "/tmp/${PACKAGE}"

RUN hugo version

EXPOSE 1313
