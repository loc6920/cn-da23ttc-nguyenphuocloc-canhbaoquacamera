# Xây dựng hệ thống phát hiện vật thể và cảnh báo từ camera

Ứng dụng web sử dụng **Python (Flask)**, **OpenCV** và mô hình **YOLO11n (Ultralytics)** để phát hiện người theo thời gian thực từ camera hoặc video, cho phép người dùng thiết lập vùng giám sát **ROI (Region of Interest)** và tự động lưu hình ảnh cảnh báo khi có người đi vào khu vực theo dõi.

## Tính năng chính

- **Chọn nguồn Camera / Video linh hoạt:** Hỗ trợ nhập đường dẫn luồng camera (RTSP/HTTP) hoặc file video có sẵn để giám sát.
- **Phát hiện người theo thời gian thực:** Sử dụng mô hình `YOLO11n` lọc riêng lớp người (`person`, ngưỡng tin cậy `0.5`) và hiển thị trực tiếp **FPS** cùng **độ tin cậy (%)** trên khung hình.
- **Thiết lập & xóa vùng giám sát (ROI):** Kéo thả chuột trực tiếp trên khung video (HTML5 Canvas) để khoanh vùng khu vực cần theo dõi, hoặc nhấn **Xóa ROI** để hủy vùng giám sát.
- **Tự động chụp ảnh cảnh báo:** Khi phát hiện người đi vào bên trong vùng ROI, hệ thống tự động chụp và lưu hình ảnh định dạng `.jpg` theo mốc thời gian vào thư mục `static/captures/`.
- **Quản lý & xem lại hình ảnh cảnh báo:** Hiển thị bộ sưu tập ảnh cảnh báo mới nhất kèm ngày giờ ghi nhận và hỗ trợ nhấn vào ảnh để phóng to.
- **Trang giới thiệu & hướng dẫn:** Cung cấp thông tin tổng quan về hệ thống và các bước sử dụng ngay trên giao diện web.

## Công nghệ sử dụng

- **Backend:** Python, Flask
- **AI / Thị giác máy tính:** Ultralytics YOLO11n, OpenCV (`cv2`)
- **Frontend:** HTML5, CSS3, JavaScript (Canvas API, Fetch API)

## Cài đặt và chạy dự án

### 1. Yêu cầu môi trường

- Python 3.9 trở lên
- `pip` (trình quản lý gói của Python)



Cài đặt các thư viện cần thiết: `pip install flask ultralytics opencv-python`


### 2. Khởi chạy ứng dụng

`python app.py`
Sau khi chạy thành công, mở trình duyệt và truy cập: http://127.0.0.1:5000

## Thông tin sinh viên thực hiện

- **Sinh viên:** Nguyễn Phước Lộc
- **Lớp:** DA23TTC
- 
