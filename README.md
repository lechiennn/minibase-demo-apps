# minibase-demo-apps

App mẫu để demo và kiểm thử end-to-end [Minibase](https://github.com/lechiennn/minibase), nền tảng PaaS thu nhỏ. Mỗi thư mục là một App nhỏ có `Dockerfile`, không dùng thư viện ngoài.

| Thư mục gốc | Công nghệ | Image chạy | Port |
|---|---|---|---|
| **`frontend`** | Trang web HTML/CSS/JS + busybox `httpd` | `busybox:1.37` | 8080 |
| `go-http` | Go `net/http` | `scratch` | 8080 |
| `node-http` | Node.js `node:http` | `node:24-alpine` | 3000 |
| `python-http` | Python `http.server` | `python:3.13-alpine` | 8000 |

Để deploy, tạo App trên Minibase với repo `https://github.com/lechiennn/minibase-demo-apps`, nhánh `main`, rồi nhập **Thư mục gốc** và **Port** theo bảng. Mỗi App dùng biến `PORT` do Minibase truyền vào; nếu chạy riêng thì dùng port trong bảng.

## `frontend`: App chính để demo

Trang tự cập nhật mỗi 5 giây, không cần tải lại. Các biến môi trường (đều tuỳ chọn):

| Biến | Ý nghĩa | Ví dụ |
|---|---|---|
| `TITLE` | Tiêu đề | `Phiên bản 2` |
| `MESSAGE` | Nội dung | `Xin chào cả lớp` |
| `COLOR` | Màu nền, là một màu CSS hợp lệ | `seagreen`, `#dc2626` |

Các giá trị này **hiển thị công khai**, không dùng để chứa bí mật. Kịch bản demo (luôn mở sẵn trang của App):

1. **Deploy:** tạo App rồi mở URL. Trang hiện tên App, commit và thời điểm container khởi động.
2. **Sửa env:** đổi `TITLE` và `COLOR`. Khi deploy xong, trang tự đổi nội dung và màu nền.
3. **Không gián đoạn:** theo dõi các thanh trạng thái trong lúc deploy. Mỗi thanh là một lần kiểm tra: xanh là thành công, đỏ là thất bại.
4. **Webhook:** cấu hình webhook của App trên repo này, sửa `frontend/index.html` rồi push. Khi deploy xong, trang hiện commit mới và nút tải lại.
5. **Rollback:** quay về Deployment cũ. Nội dung và màu nền trở lại như trước.

Trong lúc chuyển phiên bản, trang có thể hiện xen kẽ bản cũ và bản mới trong chốc lát.

## `go-http`, `node-http`, `python-http`

Ba App này dùng để kiểm tra nhiều ngôn ngữ, runtime log và lỗi crash:
- `/`: hiển thị giá trị biến `MESSAGE`, để kiểm tra việc sửa env và rollback;
- `/crash`: dừng tiến trình với mã 1, để kiểm tra log và việc tự khởi động lại. Gọi lặp lại nhiều lần để App chuyển sang trạng thái `crashed`;
- log cho mỗi request, để kiểm tra runtime log.

`frontend` không có `/crash`. Trang này dùng đường dẫn tương đối nên chạy đúng dưới `https://<apps-host>/<tên-app>/`.
