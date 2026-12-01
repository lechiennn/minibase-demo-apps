# examples — App mẫu

Mỗi thư mục là một App nhỏ có `Dockerfile`, không dùng thư viện ngoài, dùng để demo và kiểm thử end-to-end.

| Thư mục gốc | Công nghệ | Image chạy | Port |
|---|---|---|---|
| `examples/go-http` | Go `net/http` | `scratch` | 8080 |
| `examples/node-http` | Node.js `node:http` | `node:24-alpine` | 3000 |
| `examples/python-http` | Python `http.server` | `python:3.13-alpine` | 8000 |
| `examples/static-site` | HTML/CSS + busybox `httpd` | `busybox` | 8080 |

Để deploy, tạo App với URL của repo công khai chứa thư mục này, rồi nhập **Thư mục gốc** và **Port** theo bảng. Mỗi App dùng biến `PORT` do Minibase truyền vào; nếu chạy riêng thì dùng port trong bảng.

Ba App Go, Node.js và Python có thêm:
- `/`: hiển thị giá trị biến `MESSAGE`, để kiểm tra việc sửa env và rollback;
- `/crash`: dừng tiến trình với mã 1, để kiểm tra log và việc tự khởi động lại. Gọi lặp lại nhiều lần để App chuyển sang trạng thái `crashed`;
- log cho mỗi request, để kiểm tra runtime log.

Trang tĩnh không đọc env và không có `/crash`. Trang này dùng đường dẫn tương đối tới `style.css`, để kiểm tra App chạy đúng dưới `https://<apps-host>/<tên-app>/`.
