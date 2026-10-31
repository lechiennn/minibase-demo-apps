# examples — App mẫu

Mỗi thư mục là một ứng dụng nhỏ có `Dockerfile`, dùng để demo và kiểm thử end-to-end. Mỗi app có:
- trang hiển thị giá trị một biến môi trường, để kiểm tra env;
- endpoint `/crash` để demo trạng thái `crashed`.

| Thư mục | Stack | Port |
|---|---|---|
| `node-express/` | Node.js + Express | 3000 |
| `python-flask/` | Python + Flask (gunicorn) | 8000 |
| `go-http/` | Go net/http (multi-stage, distroless) | 8080 |
| `static-site/` | HTML tĩnh + nginx | 80 |
