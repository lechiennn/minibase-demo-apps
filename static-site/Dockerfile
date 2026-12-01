FROM busybox:1.37
WORKDIR /www
COPY index.html style.css ./
USER 65534
EXPOSE 8080
CMD ["sh", "-c", "exec httpd -f -v -p ${PORT:-8080} -h /www"]
