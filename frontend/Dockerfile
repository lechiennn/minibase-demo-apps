FROM busybox:1.37
WORKDIR /www
COPY index.html ./
COPY start.sh /start.sh
# start.sh writes the runtime env here as a non-root user.
RUN touch config.txt && chown 65534 config.txt
USER 65534
EXPOSE 8080
CMD ["sh", "/start.sh"]
