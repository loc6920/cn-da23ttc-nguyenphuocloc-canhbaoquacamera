from ultralytics import YOLO
from pathlib import Path
from datetime import datetime
import cv2
import time
#khoi tạo flask
from flask import Flask, render_template, Response, request, redirect, url_for
app = Flask(__name__)

# tạo một thư mục ảnh ở trong phần static ảnh
save_dir = Path(app.root_path) / "static" / "captures"
save_dir.mkdir(parents=True, exist_ok=True)

#khởi tạo biến roi
roi = None
camera = cv2.VideoCapture()

#khởi tạo model yolo11 nano
model = YOLO("yolo11n.pt")

@app.route("/nguon-video", methods=["POST"])
def doi_nguon():
    global camera
    url = request.form["video_url"].strip()

    camera.release()
    camera = cv2.VideoCapture(url)
   
    if not camera.isOpened():
        return "<script>alert('Không kết nối được camera!'); window.history.back();</script>"
    
    return redirect(url_for("index"))



#mở trang chỉ html lên
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/thongbao")
def thongbao():
    ds_anh = sorted(save_dir.glob("*.jpg"), reverse=True)
    return render_template("thongbao.html", ds_anh=ds_anh)

@app.route("/gioithieu")
def gioithieu():
    return render_template("gioithieu.html")

#hàm đọc xử lý video
def xuly_video():
    co_anh = False
    prev_time = time.perf_counter()

    #đọc từng frame nếu không còn thì dừng
    while True:
        co_nguoi = False
        success, frame = camera.read()
        if not success: 
            break;
    
        #giảm độ phân giải tăng fps
        frame = cv2.resize(frame, (800, 450))
        #lấy frame đã đọc đem đi dự doán và trả về kết quả
        results = model.predict(frame,classes=[0],conf=0.5,imgsz=416,verbose=False)
        # Tính FPS
        current_time = time.perf_counter()
        delta_time = current_time - prev_time
        fps = 1 / delta_time if delta_time > 0 else 0
        prev_time = current_time

        # Hiển thị FPS
        cv2.putText(frame,f"FPS: {fps:.2f}",(10, 30),cv2.FONT_HERSHEY_SIMPLEX, 0.7,(0, 255, 0),2)

        #kiểm tra có roi chưa
        if roi is not None:
            left = int(roi["x"])
            top = int(roi["y"])
            right = int(roi["width"] + roi["x"])
            bot = int(roi["height"]+ roi["y"])
            cv2.rectangle(frame,(left,top),(right,bot),(0, 0, 255),2)
            

            #lấy khung của vật thể
            for box in results[0].boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
                x_tam = (x1+x2)/2
                y_tam = (y1 + y2)/2
                confidence = float(box.conf[0]) * 100
                if ((left <= x_tam <= right) and (top <= y_tam <= bot)):
                    cv2.rectangle(frame,(x1,y1),(x2,y2),(0, 255, 0),1 )
                    cv2.putText(frame, f"{confidence:.1f}%", (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 1)
                    co_nguoi=True

        if (co_nguoi):
            if (not co_anh):
                ten_anh = datetime.now().strftime("%Y%m%d_%H%M%S_%f") + ".jpg"
                duong_dan = save_dir / ten_anh
                luu_anh = cv2.imwrite(str(duong_dan),frame)
                if luu_anh:
                    co_anh = True
        else: co_anh = False                      

        #chuyển các frame thì ảnh dạng jpeg
        ret, buffer = cv2.imencode(".jpg", frame)
        
        if not ret: 
            continue;
        # Gửi frame lên website
        yield (b"--frame\r\n"b"Content-Type: image/jpeg\r\n\r\n"+ buffer.tobytes() + b"\r\n")

#lấy video đã được chuyển lên flask đem qua cho html hiển thị
@app.route('/video')
def hienthi():
    return Response(
        xuly_video(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )

@app.route('/roi', methods=["POST"])
def giatri():
    global roi
    data = request.get_json()
    roi = data if data["width"] > 0 and data["height"] > 0 else None
    return "Đã cập nhật ROI"

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)


