# AirControl AI

Ứng dụng desktop sử dụng Computer Vision và Hand Gesture Recognition để nhận diện cử chỉ bàn tay thông qua webcam, hỗ trợ vẽ trên bảng vẽ ảo và điều khiển máy tính.

---

## 1. Giới thiệu

### 1.1. Mục tiêu dự án

AirControl AI hướng đến việc giúp người dùng tương tác với máy tính bằng cử chỉ tay thay vì chỉ sử dụng chuột và bàn phím.

Các chức năng dự kiến:

- Nhận diện bàn tay thông qua webcam.
- Theo dõi 21 điểm landmark trên bàn tay.
- Nhận diện các cử chỉ cơ bản.
- Vẽ và viết bằng chuyển động bàn tay.
- Hiển thị bảng vẽ ảo trên desktop.
- Điều khiển con trỏ chuột bằng cử chỉ tay.
- Mở rộng nhận diện hình vẽ và chữ viết bằng AI.

### 1.2. Công nghệ sử dụng

| Công nghệ   | Vai trò                        |
| ----------- | ------------------------------ |
| Python 3.11 | Ngôn ngữ lập trình             |
| OpenCV      | Xử lý hình ảnh từ webcam       |
| MediaPipe   | Nhận diện bàn tay và landmarks |
| NumPy       | Xử lý dữ liệu tọa độ           |
| PySide6     | Xây dựng giao diện desktop     |
| PyAutoGUI   | Điều khiển chuột               |
| pytest      | Kiểm thử                       |

---

## 2. Yêu cầu hệ thống

Trước khi cài đặt, máy tính cần đáp ứng:

| Thành phần       | Yêu cầu                                 |
| ---------------- | --------------------------------------- |
| Operating System | Windows 10/11                           |
| Python           | Python 3.11.x                           |
| RAM              | Khuyến nghị 8 GB trở lên                |
| Camera           | Webcam tích hợp hoặc webcam ngoài       |
| IDE              | Visual Studio Code hoặc IDE Python khác |
| Git              | Khuyến nghị cài đặt để quản lý mã nguồn |

**Lưu ý:**

- Nên sử dụng Python 3.11 để đảm bảo tương thích với các thư viện của dự án.
- Không khuyến nghị sử dụng Python 3.14 cho môi trường hiện tại.
- Webcam cần được cấp quyền truy cập trong Windows.
- Các thư viện cần được cài đặt trong virtual environment, không cài trực tiếp vào Python toàn hệ thống.

---

## 3. Cài đặt dự án

### 3.1. Cài đặt Python

Tải Python 3.11 tại:

https://www.python.org/downloads/

Trong quá trình cài đặt, chọn:

- Add Python to PATH.
- Install Python Launcher nếu tùy chọn này xuất hiện.

Kiểm tra Python:

```powershell
py -3.11 --version
```

Kết quả mong đợi:

```text
Python 3.11.x
```

Nếu máy không nhận lệnh `py`, kiểm tra lại Python Launcher hoặc đường dẫn cài đặt Python.

### 3.2. Tải mã nguồn dự án

Nếu sử dụng Git:

```powershell
git clone <REPOSITORY_URL>
```

Di chuyển vào thư mục dự án:

```powershell
cd AirControl-AI
```

Nếu đã có mã nguồn trên máy, mở PowerShell tại thư mục gốc của dự án.

Ví dụ:

```powershell
cd C:\Users\84342\AirControl-AI
```

### 3.3. Tạo Virtual Environment

Virtual Environment giúp cô lập các thư viện của dự án, tránh xung đột với những dự án Python khác.

Tạo môi trường:

```powershell
py -3.11 -m venv .venv
```

Giải thích:

- `py -3.11`: Sử dụng Python 3.11.
- `-m venv`: Tạo môi trường ảo.
- `.venv`: Tên thư mục chứa môi trường ảo.

Sau khi chạy, cấu trúc thư mục sẽ có thêm:

```text
AirControl-AI/
├── .venv/
├── src/
├── tests/
├── requirements.txt
└── README.md
```

### 3.4. Kích hoạt Virtual Environment

Chạy lệnh:

```powershell
.\.venv\Scripts\Activate.ps1
```

Khi kích hoạt thành công, PowerShell sẽ hiển thị tiền tố `(.venv)`:

```powershell
(.venv) PS C:\Users\84342\AirControl-AI>
```

Nếu PowerShell báo lỗi Execution Policy, có thể cho phép script trong phiên hiện tại:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Sau đó kích hoạt lại:

```powershell
.\.venv\Scripts\Activate.ps1
```

Lưu ý: Thiết lập `Scope Process` chỉ áp dụng cho cửa sổ PowerShell hiện tại.

### 3.5. Nâng cấp pip

Sau khi kích hoạt môi trường ảo:

```powershell
python -m pip install --upgrade pip
```

Lệnh này nâng cấp công cụ quản lý thư viện Python trong virtual environment.

### 3.6. Cài đặt thư viện

Đảm bảo đã có file `requirements.txt` tại thư mục gốc dự án.

Chạy:

```powershell
python -m pip install -r requirements.txt
```

Lệnh này đọc danh sách thư viện trong `requirements.txt` và tự động cài đặt các phiên bản được khai báo.

Danh sách thư viện nền tảng:

```text
numpy==1.26.4
mediapipe==0.10.21
opencv-contrib-python==4.11.0.86
PySide6
PyAutoGUI
pytest
```

Nếu cần tái tạo môi trường từ đầu, nên sử dụng đúng phiên bản Python và các phiên bản thư viện đã được kiểm thử.

### 3.7. Kiểm tra môi trường

Kiểm tra phiên bản Python:

```powershell
python --version
```

Kiểm tra các thư viện:

```powershell
python -m pip list
```

Kiểm tra xung đột dependency:

```powershell
python -m pip check
```

Kiểm tra import:

```powershell
python -c "import cv2, mediapipe as mp, numpy as np; print('OpenCV:', cv2.__version__); print('MediaPipe:', mp.__version__); print('NumPy:', np.__version__)"
```

Nếu không xuất hiện lỗi import và các phiên bản hiển thị đúng, môi trường nền tảng đã sẵn sàng.

---

## 4. Cấu trúc thư mục dự án

```text
AirControl-AI/
│
├── src/
│   └── aircontrol/
│       ├── __init__.py
│       ├── main.py
│       ├── domain/
│       │   ├── models/
│       │   ├── interfaces/
│       │   ├── services/
│       │   └── exceptions/
│       ├── application/
│       │   ├── use_cases/
│       │   ├── services/
│       │   └── dto/
│       ├── infrastructure/
│       │   ├── camera/
│       │   │   ├── __init__.py
│       │   │   └── opencv_camera.py
│       │   ├── vision/
│       │   │   ├── __init__.py
│       │   │   └── mediapipe_detector.py
│       │   └── input/
│       ├── presentation/
│       │   ├── windows/
│       │   ├── widgets/
│       │   └── overlay/
│       └── shared/
│           └── logging/
│
├── assets/
│   ├── icons/
│   ├── models/
│   └── samples/
├── docs/
│   ├── Project Architecture Standard v1.0.md
│   ├── SDD.md
│   └── SRS.md
├── scripts/
├── tests/
│   ├── unit/
│   │   ├── domain/
│   │   └── application/
│   ├── integration/
│   │   ├── camera/
│   │   ├── hand_tracking/
│   │   └── gesture/
│   └── e2e/
├── .github/
│   └── workflows/
├── requirements.txt
├── .gitignore
└── README.md
```

### Chức năng các thư mục

| Thư mục                       | Chức năng                                      |
| ----------------------------- | ---------------------------------------------- |
| `src/aircontrol/domain`       | Mô hình dữ liệu và quy tắc nghiệp vụ           |
| `src/aircontrol/application`  | Use case và điều phối luồng xử lý              |
| `src/aircontrol/infrastructure` | Tích hợp camera, computer vision và thiết bị |
| `src/aircontrol/presentation` | Giao diện và hiển thị                          |
| `src/aircontrol/shared`       | Cấu hình và thành phần dùng chung              |
| `assets`                      | Icon, model và dữ liệu mẫu                     |
| `docs`                        | SRS, SDD và tài liệu kiến trúc                 |
| `tests`                       | Unit, integration và end-to-end tests          |

Lưu ý: Cấu trúc thư mục theo SDD và Project Architecture Standard v1.0. Các module và file khác sẽ được tạo khi triển khai từng Phase.

---

## 5. Khởi động dự án

Có hai thao tác cần phân biệt:

- **Khởi động môi trường:** Kích hoạt `.venv` và đảm bảo các thư viện đã cài đặt.
- **Chạy ứng dụng:** Thực thi file entry point của chương trình.

### 5.1. Mở terminal tại thư mục dự án

```powershell
cd C:\Users\84342\AirControl-AI
```

### 5.2. Kích hoạt môi trường ảo

```powershell
.\.venv\Scripts\Activate.ps1
```

Kiểm tra:

```powershell
python --version
```

### 5.3. Chạy ứng dụng

Khi entry point `src/aircontrol/main.py` đã được triển khai:

```powershell
python -m src.aircontrol.main
```

Giải thích:

- `python`: Sử dụng Python trong môi trường đang kích hoạt.
- `-m`: Chạy module Python.
- `src.aircontrol.main`: Xác định entry point của ứng dụng.

Sử dụng cách chạy module giúp quản lý import package nhất quán hơn.

**Lưu ý:** Lệnh này chỉ chạy được sau khi entry point và các module phụ thuộc đã được triển khai. Trong quá trình phát triển, không phải mọi Phase đều có thể chạy ứng dụng hoàn chỉnh.

---

## 6. Chạy dự án theo từng Phase

Dự án được phát triển theo từng giai đoạn. Mỗi Phase có mục tiêu và cách kiểm thử riêng.

| Phase   | Nội dung               | Trạng thái      |
| ------- | ---------------------- | --------------- |
| Phase 1 | Camera & Hand Tracking | Đang phát triển |
| Phase 2 | Gesture Recognition    | Chưa triển khai |
| Phase 3 | Virtual Canvas         | Chưa triển khai |
| Phase 4 | Desktop Overlay        | Chưa triển khai |
| Phase 5 | Computer Control       | Chưa triển khai |
| Phase 6 | AI Enhancement         | Chưa triển khai |

### Phase 1 – Camera & Hand Tracking

Mục tiêu:

- Mở webcam.
- Hiển thị hình ảnh camera.
- Nhận diện bàn tay.
- Hiển thị 21 landmarks.

Lệnh chạy dự kiến:

```powershell
python -m src.aircontrol.main
```

Kết quả mong đợi:

- Một cửa sổ camera xuất hiện.
- Hình ảnh webcam được hiển thị.
- Khi đưa bàn tay vào khung hình, hệ thống hiển thị landmarks.

Phím `Q` có thể được sử dụng để đóng cửa sổ camera trong phiên bản kiểm thử OpenCV.

### Phase 2 – Gesture Recognition

Mục tiêu:

- Nhận diện các cử chỉ.
- Hiển thị tên gesture.
- Kiểm tra độ ổn định.

### Phase 3 – Virtual Canvas

Mục tiêu:

- Vẽ bằng cử chỉ tay.
- Thay đổi công cụ vẽ.
- Xóa và lưu bản vẽ.

### Phase 4 – Desktop Overlay

Mục tiêu:

- Hiển thị overlay trên desktop.
- Tích hợp bảng vẽ và trạng thái tracking.

### Phase 5 – Computer Control

Mục tiêu:

- Di chuyển chuột.
- Click và scroll.
- Bật/tắt chế độ điều khiển an toàn.

### Phase 6 – AI Enhancement

Mục tiêu:

- Nhận diện hình vẽ.
- OCR chữ viết.
- Mở rộng khả năng nhận diện.

---

## 7. Các lệnh thường sử dụng

### 7.1. Quản lý môi trường

| Lệnh                                        | Chức năng                    |
| ------------------------------------------- | ---------------------------- |
| `py -3.11 --version`                        | Kiểm tra Python 3.11         |
| `py -3.11 -m venv .venv`                    | Tạo môi trường ảo            |
| `.\.venv\Scripts\Activate.ps1`              | Kích hoạt môi trường         |
| `deactivate`                                | Thoát môi trường ảo          |
| `python --version`                          | Kiểm tra Python đang sử dụng |
| `python -m pip list`                        | Xem thư viện đã cài          |
| `python -m pip check`                       | Kiểm tra xung đột thư viện   |
| `python -m pip install -r requirements.txt` | Cài thư viện dự án           |

### 7.2. Quản lý thư viện

Cài thêm một thư viện:

```powershell
python -m pip install ten_thu_vien
```

Ví dụ:

```powershell
python -m pip install pytest
```

Gỡ thư viện:

```powershell
python -m pip uninstall ten_thu_vien
```

Cập nhật file requirements sau khi thay đổi dependencies:

```powershell
python -m pip freeze > requirements.txt
```

Lưu ý: Chỉ cập nhật requirements sau khi đã kiểm tra dependency. Không nên chạy lệnh này tùy tiện vì nó có thể ghi thêm những package không cần thiết vào file.

### 7.3. Chạy chương trình

```powershell
python -m src.aircontrol.main
```

### 7.4. Chạy kiểm thử

```powershell
python -m pytest
```

Chạy một file test:

```powershell
python -m pytest tests/test_hand_tracking.py
```

Chạy test với thông tin chi tiết:

```powershell
python -m pytest -v
```

Lưu ý: Các lệnh test chỉ sử dụng được khi những file test tương ứng đã được tạo.

---

## 8. Xử lý lỗi thường gặp

### 8.1. Không kích hoạt được virtual environment

Lỗi:

```text
running scripts is disabled on this system
```

Cách xử lý:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Sau đó chạy lại:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 8.2. Không tìm thấy module

Lỗi:

```text
ModuleNotFoundError: No module named 'cv2'
```

Kiểm tra virtual environment đã kích hoạt chưa.

Sau đó cài lại dependencies:

```powershell
python -m pip install -r requirements.txt
```

### 8.3. Không mở được camera

Nguyên nhân có thể:

- Camera đang được ứng dụng khác sử dụng.
- Windows chưa cấp quyền truy cập camera.
- Sai camera index.
- Webcam bị ngắt kết nối.

Cách xử lý:

1. Đóng ứng dụng khác đang sử dụng webcam.
2. Kiểm tra quyền Camera trong Windows Settings.
3. Kiểm tra camera index.
4. Thử khởi động lại ứng dụng.

### 8.4. Lỗi xung đột NumPy và OpenCV

Kiểm tra:

```powershell
python -m pip check
```

Đối với cấu hình thư viện đã chọn cho dự án, kiểm tra các phiên bản:

```powershell
python -c "import cv2, mediapipe, numpy; print(cv2.__version__, mediapipe.__version__, numpy.__version__)"
```

Không tự ý nâng cấp riêng NumPy hoặc OpenCV nếu chưa kiểm tra tương thích với MediaPipe.

### 8.5. Không tìm thấy module khi chạy chương trình

Nếu gặp lỗi import liên quan đến `src`, hãy đảm bảo terminal đang ở thư mục gốc:

```powershell
cd C:\Users\84342\AirControl-AI
```

Sau đó chạy:

```powershell
python -m src.aircontrol.main
```

Không nên chạy trực tiếp file `src/aircontrol/main.py` nếu chương trình sử dụng package import theo cấu trúc trên.

---

## 9. Quyền riêng tư và an toàn

- Hình ảnh camera được xử lý trực tiếp trên máy tính.
- Ứng dụng không tải dữ liệu camera lên máy chủ theo mặc định.
- Người dùng có thể đóng ứng dụng để ngừng truy cập camera.
- Computer Control mặc định phải tắt khi khởi động.
- Người dùng cần chủ động bật chế độ điều khiển.
- Khi mất tracking, hệ thống cần dừng các thao tác điều khiển đang hoạt động.

---

## 10. Development Guidelines

Khi đóng góp hoặc phát triển dự án:

1. Đọc Project Specification trước khi triển khai.
2. Đọc Detailed Design của Phase tương ứng.
3. Không viết logic xử lý vào sai module.
4. Không tự ý thay đổi kiến trúc khi chưa đánh giá ảnh hưởng.
5. Viết test cho các chức năng quan trọng.
6. Kiểm tra lỗi trước khi tích hợp.
7. Cập nhật README và Project Specification nếu có thay đổi cần thiết.

### Quy trình phát triển

```text
Specification
     |
     v
Detailed Design
     |
     v
Implementation
     |
     v
Unit Testing
     |
     v
Integration Testing
     |
     v
Review
     |
     v
Next Phase
```

---

## 11. Project Status

**Current Version:** 1.1

**Current Phase:** Phase 1 – Camera & Hand Tracking

**Development Status:** Environment Setup / Initial Development

Các chức năng sẽ được cập nhật trạng thái khi hoàn thành từng Phase.

---

## 12. License

Project currently developed for learning and personal development purposes.

License: To be determined.
