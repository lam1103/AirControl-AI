# SOFTWARE DESIGN DOCUMENT (SDD)

# AIRCONTROL AI

| Thông tin            | Giá trị                    |
| -------------------- | -------------------------- |
| Project Name         | AirControl AI              |
| Document             | Software Design Document   |
| Document ID          | AAI-SDD-001                |
| Version              | 1.0                        |
| Status               | Design Baseline            |
| Architecture         | Modular Clean Architecture |
| Programming Language | Python 3.11                |
| UI Framework         | PySide6                    |

---

# 1. GIỚI THIỆU

## 1.1. Mục đích tài liệu

Tài liệu Software Design Document (SDD) mô tả thiết kế kiến trúc và cách tổ chức các thành phần của AirControl AI.

Mục đích:

- Xác định kiến trúc tổng thể của ứng dụng.
- Xác định trách nhiệm của từng layer và module.
- Xác định các class, interface và luồng dữ liệu chính.
- Quy định cách các module giao tiếp với nhau.
- Làm cơ sở để triển khai source code.
- Hỗ trợ kiểm thử, bảo trì và mở rộng dự án.

Tài liệu được viết theo hướng thực hành: người phát triển có thể dựa vào từng phần để tạo file, class và triển khai chức năng.

## 1.2. Tổng quan dự án

AirControl AI là ứng dụng desktop sử dụng webcam để nhận diện bàn tay và cử chỉ của người dùng.

Ứng dụng chuyển đổi các cử chỉ tay thành hành động trên máy tính, bao gồm:

- Theo dõi bàn tay thông qua webcam.
- Nhận diện các cử chỉ được hỗ trợ.
- Ổn định kết quả nhận diện để hạn chế thao tác nhầm.
- Điều khiển chuột và một số thao tác máy tính.
- Vẽ trên một vùng canvas ảo bằng cử chỉ tay.
- Hiển thị trạng thái và hình ảnh nhận diện thông qua giao diện desktop.

## 1.3. Phạm vi thiết kế

SDD tập trung vào các thành phần:

1. Camera Management.
2. Hand Tracking.
3. Gesture Recognition.
4. Gesture Stabilization.
5. Action Control.
6. Virtual Canvas.
7. Computer Control.
8. Desktop UI.
9. Configuration and Logging.
10. Testing and Error Handling.

Không thuộc phạm vi phiên bản MVP:

- Huấn luyện mô hình nhận diện bàn tay riêng.
- Nhận diện nhiều người cùng lúc.
- Điều khiển máy tính bằng giọng nói.
- Điều khiển máy tính từ xa.
- Lưu trữ dữ liệu người dùng trên máy chủ.
- Hệ thống tài khoản và phân quyền trực tuyến.

## 1.4. Đối tượng sử dụng tài liệu

- Developer triển khai AirControl AI.
- Người kiểm thử phần mềm.
- Người bảo trì hoặc phát triển phiên bản tiếp theo.

---

# 2. TECHNOLOGY STACK

## 2.1. Công nghệ chính

| Công nghệ      | Vai trò                           |
| -------------- | --------------------------------- |
| Python 3.11    | Ngôn ngữ lập trình                |
| OpenCV Contrib | Truy cập webcam và xử lý hình ảnh |
| MediaPipe      | Nhận diện và theo dõi bàn tay     |
| NumPy          | Xử lý dữ liệu số và hình ảnh      |
| PySide6        | Xây dựng giao diện desktop        |
| PyAutoGUI      | Điều khiển chuột và bàn phím      |
| pytest         | Kiểm thử                          |
| pytest-cov     | Đo độ bao phủ kiểm thử            |
| Ruff           | Linting và formatting             |
| mypy           | Static type checking              |
| Git            | Quản lý phiên bản                 |

## 2.2. Quy tắc sử dụng công nghệ

- OpenCV chỉ được sử dụng trực tiếp trong Infrastructure.
- MediaPipe chỉ được sử dụng trong implementation của Hand Detector.
- PyAutoGUI chỉ được sử dụng trong Computer Control Adapter.
- NumPy được sử dụng cho các phép toán xử lý dữ liệu cần thiết.
- PySide6 chịu trách nhiệm hiển thị giao diện và tiếp nhận thao tác người dùng.
- Domain không được import trực tiếp các thư viện trên.

## 2.3. Phiên bản dependency

Các phiên bản dự kiến ban đầu:

| Package               | Version                           |
| --------------------- | --------------------------------- |
| numpy                 | 1.26.4                            |
| mediapipe             | 0.10.21                           |
| opencv-contrib-python | 4.11.0.86                         |
| PySide6               | Chốt sau khi kiểm tra tương thích |
| PyAutoGUI             | Chốt sau khi kiểm tra tương thích |
| pytest                | Chốt sau khi kiểm tra tương thích |
| pytest-cov            | Chốt sau khi kiểm tra tương thích |
| ruff                  | Chốt sau khi kiểm tra tương thích |
| mypy                  | Chốt sau khi kiểm tra tương thích |

Lưu ý: Phiên bản MediaPipe và OpenCV phải được xác minh bằng import thực tế. Không giả định API của các phiên bản luôn giống nhau.

---

# 3. ARCHITECTURE OVERVIEW

## 3.1. Kiểu kiến trúc

AirControl AI sử dụng:

**Modular Clean Architecture (Pragmatic)**

Kiến trúc kết hợp:

- Modular Architecture: Chia hệ thống thành các module chức năng.
- Clean Architecture: Kiểm soát hướng phụ thuộc.
- Separation of Concerns: Tách biệt trách nhiệm xử lý.

Bốn layer chính:

| Layer          | Trách nhiệm                                      |
| -------------- | ------------------------------------------------ |
| Domain         | Định nghĩa dữ liệu, quy tắc và interface cốt lõi |
| Application    | Điều phối các use case                           |
| Infrastructure | Triển khai giao tiếp với thư viện và thiết bị    |
| Presentation   | Giao diện người dùng                             |

## 3.2. Architecture Diagram

```mermaid
flowchart TB
    subgraph Presentation
        UI[Main Window]
        Overlay[Overlay]
        CanvasView[Canvas View]
    end

    subgraph Application
        ProcessFrame[Process Frame Use Case]
        GestureService[Gesture Service]
        ExecuteAction[Execute Action Use Case]
    end

    subgraph Domain
        Hand[Hand Model]
        Gesture[Gesture Model]
        CameraPort[Camera Interface]
        DetectorPort[Hand Detector Interface]
        ControllerPort[Computer Controller Interface]
        GestureRules[Gesture Rules]
    end

    subgraph Infrastructure
        Camera[OpenCV Camera Adapter]
        Detector[MediaPipe Hand Detector]
        Computer[PyAutoGUI Controller]
    end

    UI --> ProcessFrame
    ProcessFrame --> GestureService
    GestureService --> GestureRules
    ProcessFrame --> DetectorPort
    DetectorPort -. implements .-> Detector
    CameraPort -. implements .-> Camera
    ExecuteAction --> ControllerPort
    ControllerPort -. implements .-> Computer
    GestureService --> Hand
    GestureService --> Gesture
    UI --> Overlay
    UI --> CanvasView
```

Sơ đồ mô tả quan hệ logic. Các adapter Infrastructure triển khai interface được định nghĩa ở phía trong.

## 3.3. Dependency Rule

Quy tắc phụ thuộc:

```text
Presentation  ───────> Application

Infrastructure ──────> Domain / Application Interfaces

Application ─────────> Domain

Domain ──────────────> Không phụ thuộc layer bên ngoài
```

Các quy tắc bắt buộc:

1. Domain không import Application, Infrastructure hoặc Presentation.
2. Application không import OpenCV, MediaPipe, PyAutoGUI hoặc PySide6.
3. Infrastructure được phép import thư viện bên ngoài.
4. Presentation không tự xử lý thuật toán nhận diện cử chỉ.
5. Presentation không gọi PyAutoGUI trực tiếp.
6. Main chịu trách nhiệm khởi tạo và kết nối dependency.
7. Không để xuất hiện circular import.

---

# 4. PROJECT STRUCTURE

## 4.1. Cấu trúc thư mục chính thức

```text
AirControl-AI/
│
├── src/
│   └── aircontrol/
│       ├── __init__.py
│       ├── main.py
│       │
│       ├── domain/
│       │   ├── __init__.py
│       │   ├── models/
│       │   │   ├── __init__.py
│       │   │   ├── hand.py
│       │   │   └── gesture.py
│       │   ├── interfaces/
│       │   │   ├── __init__.py
│       │   │   ├── camera_interface.py
│       │   │   ├── hand_detector_interface.py
│       │   │   └── computer_controller_interface.py
│       │   ├── services/
│       │   │   ├── __init__.py
│       │   │   └── gesture_rules.py
│       │   └── exceptions/
│       │       ├── __init__.py
│       │       └── domain_exceptions.py
│       │
│       ├── application/
│       │   ├── __init__.py
│       │   ├── use_cases/
│       │   │   ├── __init__.py
│       │   │   ├── process_frame.py
│       │   │   └── execute_action.py
│       │   ├── services/
│       │   │   ├── __init__.py
│       │   │   ├── gesture_service.py
│       │   │   └── gesture_stabilizer.py
│       │   └── dto/
│       │       ├── __init__.py
│       │       └── frame_result.py
│       │
│       ├── infrastructure/
│       │   ├── __init__.py
│       │   ├── camera/
│       │   │   ├── __init__.py
│       │   │   └── opencv_camera.py
│       │   ├── vision/
│       │   │   ├── __init__.py
│       │   │   └── mediapipe_detector.py
│       │   └── input/
│       │       ├── __init__.py
│       │       └── pyautogui_controller.py
│       │
│       ├── presentation/
│       │   ├── __init__.py
│       │   ├── windows/
│       │   │   ├── __init__.py
│       │   │   └── main_window.py
│       │   ├── widgets/
│       │   │   ├── __init__.py
│       │   │   └── camera_view.py
│       │   └── overlay/
│       │       ├── __init__.py
│       │       └── overlay.py
│       │
│       └── shared/
│           ├── __init__.py
│           ├── config.py
│           └── logging/
│               ├── __init__.py
│               └── logger.py
│
├── tests/
│   ├── unit/
│   │   ├── domain/
│   │   └── application/
│   ├── integration/
│   │   ├── camera/
│   │   ├── hand_tracking/
│   │   └── gesture/
│   └── e2e/
│
├── assets/
│   ├── icons/
│   ├── models/
│   └── samples/
│
├── docs/
│   ├── PROJECT_OVERVIEW.md
│   ├── SRS.md
│   ├── SDD.md
│   ├── DD.md
│   ├── TEST_PLAN.md
│   └── USER_GUIDE.md
│
├── scripts/
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── pyproject.toml
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── CHANGELOG.md
└── LICENSE
```

## 4.2. Quy tắc tạo file

Không tạo toàn bộ file rỗng ngay từ đầu.

Tạo theo từng phase:

- Phase 1: Domain models, interfaces, camera, hand detector.
- Phase 2: Gesture rules, gesture service, stabilizer.
- Phase 3: Canvas-related domain/application components và giao diện vẽ.
- Phase 4: Presentation.
- Phase 5: Computer control.
- Phase 6: Testing, packaging và documentation.

Nếu một thành phần chưa có trách nhiệm độc lập thì chưa cần tạo file riêng.

---

# 5. DOMAIN LAYER DESIGN

Domain chứa các mô hình và quy tắc cốt lõi. Không được phụ thuộc vào framework hoặc thiết bị.

## 5.1. Hand Model

File:

`src/aircontrol/domain/models/hand.py`

Class: `Hand`

Trách nhiệm:

- Biểu diễn dữ liệu bàn tay được phát hiện.
- Lưu trữ các landmarks.
- Cung cấp dữ liệu vị trí cần thiết cho các module khác.

Thuộc tính dự kiến:

| Attribute  | Type                 | Ý nghĩa                   |
| ---------- | -------------------- | ------------------------- |
| landmarks  | tuple[Landmark, ...] | Danh sách 21 điểm bàn tay |
| handedness | str \| None          | Left hoặc Right           |
| confidence | float                | Độ tin cậy nhận diện      |

`Landmark` là kiểu dữ liệu biểu diễn một điểm trên bàn tay.

File có thể định nghĩa:

```python
@dataclass(frozen=True)
class Landmark:
    x: float
    y: float
    z: float
```

Các tọa độ được chuẩn hóa theo dữ liệu detector, thông thường x và y nằm trong khoảng 0 đến 1.

## 5.2. Gesture Model

File:

`src/aircontrol/domain/models/gesture.py`

Enum: `GestureType`

Các cử chỉ MVP:

| Gesture     | Ý nghĩa                            |
| ----------- | ---------------------------------- |
| INDEX_UP    | Chỉ ngón trỏ                       |
| PINCH       | Chạm ngón cái và ngón trỏ          |
| FIST        | Nắm bàn tay                        |
| OPEN_PALM   | Xòe bàn tay                        |
| TWO_FINGERS | Giơ ngón trỏ và ngón giữa          |
| NONE        | Không nhận diện được cử chỉ hợp lệ |

Class: `Gesture`

Thuộc tính:

| Attribute    | Type        | Ý nghĩa             |
| ------------ | ----------- | ------------------- |
| gesture_type | GestureType | Loại cử chỉ         |
| confidence   | float       | Độ tin cậy          |
| timestamp    | float       | Thời điểm nhận diện |

Không nên lưu trạng thái điều khiển chuột trực tiếp trong Gesture Model. Gesture chỉ mô tả hành động mà bàn tay đang biểu diễn.

## 5.3. Domain Interfaces

### CameraInterface

File:

`domain/interfaces/camera_interface.py`

Trách nhiệm: Định nghĩa hợp đồng truy cập camera.

Methods:

| Method      | Input | Output          |
| ----------- | ----- | --------------- |
| open()      | Không | bool            |
| read()      | Không | Frame hoặc None |
| is_opened() | Không | bool            |
| release()   | Không | None            |

`Frame` là dữ liệu hình ảnh đầu vào. Trong implementation OpenCV, frame có thể là NumPy array.

### HandDetectorInterface

File:

`domain/interfaces/hand_detector_interface.py`

Trách nhiệm: Định nghĩa hợp đồng nhận diện bàn tay.

Methods:

| Method        | Input | Output     |
| ------------- | ----- | ---------- |
| detect(frame) | Frame | list[Hand] |
| close()       | Không | None       |

Implementation cụ thể sử dụng MediaPipe.

### ComputerControllerInterface

File:

`domain/interfaces/computer_controller_interface.py`

Trách nhiệm: Định nghĩa hợp đồng điều khiển máy tính.

Methods dự kiến:

| Method                | Input           | Output |
| --------------------- | --------------- | ------ |
| move_mouse(x, y)      | Tọa độ màn hình | None   |
| press_mouse(button)   | Tên nút         | None   |
| release_mouse(button) | Tên nút         | None   |
| click_mouse(button)   | Tên nút         | None   |
| scroll(amount)        | Giá trị cuộn    | None   |
| release_all()         | Không           | None   |

Application sử dụng interface này mà không cần biết implementation đang dùng PyAutoGUI hay công nghệ khác.

## 5.4. Gesture Rules

File:

`domain/services/gesture_rules.py`

Class: `GestureRules`

Trách nhiệm:

- Xác định trạng thái các ngón tay.
- Tính toán khoảng cách giữa các landmarks.
- Áp dụng quy tắc để xác định loại cử chỉ.

Methods dự kiến:

| Method                   | Trách nhiệm                  |
| ------------------------ | ---------------------------- |
| calculate_distance(a, b) | Tính khoảng cách hai điểm    |
| get_finger_states(hand)  | Xác định trạng thái ngón tay |
| recognize(hand)          | Trả về loại cử chỉ phù hợp   |

Không sử dụng MediaPipe API trực tiếp tại đây.

Các ngưỡng nhận diện phải được cấu hình hoặc tách thành hằng số có tên rõ ràng, tránh hardcode rải rác.

---

# 6. APPLICATION LAYER DESIGN

Application chịu trách nhiệm điều phối quy trình xử lý.

Không trực tiếp đọc webcam, gọi PyAutoGUI hoặc thao tác UI.

## 6.1. ProcessFrameUseCase

File:

`application/use_cases/process_frame.py`

Trách nhiệm:

Điều phối việc xử lý một frame hình ảnh.

Input:

- Frame hình ảnh từ camera.

Quy trình:

1. Nhận frame.
2. Gửi frame đến HandDetectorInterface.
3. Nhận danh sách bàn tay.
4. Chuyển dữ liệu bàn tay đến GestureService.
5. Nhận kết quả gesture đã được ổn định.
6. Trả về kết quả xử lý cho Presentation.

Output: `FrameResult`.

## 6.2. FrameResult DTO

File:

`application/dto/frame_result.py`

Trách nhiệm: Chứa kết quả xử lý một frame để Presentation sử dụng.

Thuộc tính dự kiến:

| Attribute        | Type       | Ý nghĩa                        |
| ---------------- | ---------- | ------------------------------ |
| hands            | list[Hand] | Danh sách bàn tay              |
| gesture          | Gesture    | Cử chỉ hiện tại                |
| is_hand_detected | bool       | Có phát hiện bàn tay hay không |

Có thể mở rộng thêm thông tin phục vụ hiển thị, nhưng không đưa các đối tượng UI vào DTO.

## 6.3. GestureService

File:

`application/services/gesture_service.py`

Trách nhiệm:

- Nhận dữ liệu bàn tay.
- Gọi GestureRules để nhận diện.
- Gửi kết quả qua GestureStabilizer.
- Trả về cử chỉ ổn định.

Methods:

| Method          | Trách nhiệm                       |
| --------------- | --------------------------------- |
| recognize(hand) | Nhận diện cử chỉ                  |
| reset()         | Xóa trạng thái nhận diện trước đó |

## 6.4. GestureStabilizer

File:

`application/services/gesture_stabilizer.py`

Trách nhiệm:

Giảm hiện tượng kết quả nhận diện thay đổi liên tục giữa các frame.

Cách hoạt động:

1. Nhận gesture mới từ GestureService.
2. Lưu lịch sử các kết quả gần nhất.
3. Đếm số lần xuất hiện của từng gesture.
4. Chỉ chấp nhận gesture khi đáp ứng điều kiện ổn định.
5. Trả về gesture đã ổn định hoặc NONE.

Cấu hình ban đầu đề xuất:

| Parameter           | Giá trị khởi đầu |
| ------------------- | ---------------- |
| History size        | 5 frame          |
| Minimum occurrences | 3 frame          |
| Reset on no-hand    | Có               |

Các giá trị này cần được kiểm thử và điều chỉnh khi chạy webcam thực tế.

Không dùng một khoảng thời gian cố định làm tiêu chí duy nhất vì tốc độ xử lý frame có thể thay đổi.

## 6.5. ExecuteActionUseCase

File:

`application/use_cases/execute_action.py`

Trách nhiệm:

- Nhận gesture đã ổn định.
- Xác định action tương ứng theo chế độ hoạt động.
- Gọi interface phù hợp để thực thi hành động.
- Kiểm soát trạng thái nhấn và thả chuột.

Không để việc nhận diện cử chỉ trực tiếp thực hiện thao tác máy tính.

---

# 7. INFRASTRUCTURE LAYER DESIGN

Infrastructure triển khai các interface và kết nối thư viện bên ngoài.

## 7.1. OpenCVCamera

File:

`infrastructure/camera/opencv_camera.py`

Class: `OpenCVCamera`

Implements: `CameraInterface`

Trách nhiệm:

- Mở webcam.
- Đọc frame.
- Thiết lập độ phân giải.
- Kiểm tra trạng thái camera.
- Giải phóng tài nguyên.

Methods:

| Method      | Trách nhiệm           |
| ----------- | --------------------- |
| open()      | Khởi tạo VideoCapture |
| read()      | Đọc một frame         |
| is_opened() | Kiểm tra camera       |
| release()   | Đóng camera           |

Cấu hình ban đầu:

| Parameter    | Giá trị                |
| ------------ | ---------------------- |
| Camera index | 0                      |
| Width        | 640                    |
| Height       | 480                    |
| Backend      | CAP_DSHOW trên Windows |

Nếu camera không mở được, phải trả về lỗi phù hợp và thông báo cho Application/Presentation.

Không để camera tiếp tục hoạt động sau khi ứng dụng đóng.

## 7.2. MediaPipeHandDetector

File:

`infrastructure/vision/mediapipe_detector.py`

Class: `MediaPipeHandDetector`

Implements: `HandDetectorInterface`

Trách nhiệm:

- Khởi tạo MediaPipe Hands.
- Nhận frame.
- Chuyển đổi dữ liệu hình ảnh khi cần.
- Phát hiện bàn tay.
- Chuyển landmarks thành Domain Hand Model.
- Giải phóng tài nguyên nhận diện.

Cấu hình ban đầu:

| Parameter            | Giá trị |
| -------------------- | ------- |
| Max hands            | 1       |
| Model complexity     | 0       |
| Detection confidence | 0.7     |
| Tracking confidence  | 0.7     |

Các thông số này cần được xác minh theo API thực tế của phiên bản MediaPipe đã cài.

Không trả trực tiếp MediaPipe Landmark Object ra ngoài Infrastructure.

## 7.3. PyAutoGUIController

File:

`infrastructure/input/pyautogui_controller.py`

Class: `PyAutoGUIController`

Implements: `ComputerControllerInterface`

Trách nhiệm:

- Di chuyển chuột.
- Click chuột.
- Giữ và thả chuột.
- Cuộn trang.
- Giải phóng trạng thái nút chuột khi dừng.

Quy tắc an toàn:

- Không di chuyển chuột khi chưa có hand tracking hợp lệ.
- Không giữ chuột vô thời hạn.
- Khi ứng dụng dừng phải gọi release_all().
- Có cơ chế dừng điều khiển bằng bàn phím.
- Không thực hiện thao tác nguy hiểm chỉ vì một frame nhận diện đơn lẻ.
- Giới hạn tọa độ trong phạm vi màn hình hợp lệ.

Failsafe của PyAutoGUI cần được giữ hoặc cấu hình rõ ràng. Không vô hiệu hóa cơ chế an toàn một cách tùy tiện.

---

# 8. VIRTUAL CANVAS DESIGN

Virtual Canvas là chức năng vẽ bằng cử chỉ tay.

Phần xử lý trạng thái và nét vẽ thuộc Application/Domain; phần hiển thị thuộc Presentation.

## 8.1. Trách nhiệm

- Nhận tọa độ ngón tay.
- Ánh xạ tọa độ camera sang tọa độ canvas.
- Xác định khi nào bắt đầu vẽ.
- Lưu các điểm vẽ.
- Xử lý màu sắc và độ dày nét.
- Xóa hoặc lưu hình ảnh.

## 8.2. Thành phần đề xuất

### CanvasState

Lưu trạng thái canvas:

- Các nét vẽ.
- Màu hiện tại.
- Độ dày hiện tại.
- Trạng thái đang vẽ.

### VirtualCanvasService

Trách nhiệm:

- Thêm điểm vẽ.
- Kết thúc nét vẽ.
- Xóa canvas.
- Thay đổi màu và độ dày.
- Chuẩn bị dữ liệu để hiển thị.

### CanvasView

Thuộc Presentation.

Trách nhiệm:

- Hiển thị canvas.
- Vẽ các nét từ dữ liệu nhận được.
- Hiển thị công cụ và trạng thái.

## 8.3. Quy tắc vẽ

- INDEX_UP có thể được sử dụng để di chuyển con trỏ vẽ.
- PINCH có thể được dùng để kích hoạt thao tác vẽ.
- OPEN_PALM hoặc gesture khác có thể được dùng cho thao tác kết thúc hoặc chuyển chế độ theo thiết kế tương tác cuối cùng.

Mapping gesture phải được quản lý tập trung, không viết rải rác trong UI.

Chi tiết mapping sẽ được chốt trong DD trước khi triển khai chức năng.

## 8.4. Lưu hình ảnh

- Chỉ lưu khi người dùng yêu cầu.
- Kiểm tra đường dẫn đầu ra.
- Thông báo khi lưu thành công hoặc thất bại.
- Không tự động ghi đè file nếu chưa có xác nhận phù hợp.

---

# 9. PRESENTATION LAYER DESIGN

Presentation sử dụng PySide6.

## 9.1. MainWindow

File:

`presentation/windows/main_window.py`

Class: `MainWindow`

Trách nhiệm:

- Hiển thị giao diện chính.
- Hiển thị trạng thái camera.
- Hiển thị camera preview.
- Tiếp nhận thao tác người dùng.
- Khởi động và dừng xử lý.
- Nhận kết quả từ Application để cập nhật giao diện.

Không chứa thuật toán nhận diện cử chỉ.

## 9.2. CameraView

File:

`presentation/widgets/camera_view.py`

Trách nhiệm:

- Hiển thị hình ảnh camera.
- Hiển thị trạng thái phát hiện bàn tay.
- Hiển thị landmarks nếu chế độ debug được bật.
- Hiển thị gesture hiện tại và độ tin cậy từ kết quả xử lý frame.

## 9.3. Overlay

File:

`presentation/overlay/overlay.py`

Trách nhiệm:

- Hiển thị thông tin trạng thái trên màn hình.
- Hiển thị gesture hiện tại.
- Hiển thị trạng thái hoạt động.
- Hiển thị cảnh báo khi camera hoặc hệ thống gặp lỗi.

Overlay không trực tiếp thực hiện thao tác chuột.

## 9.4. UI interaction

MainWindow cung cấp các thao tác:

- Start Camera.
- Stop Camera.
- Start Gesture Control.
- Stop Gesture Control.
- Switch Drawing Mode.
- Clear Canvas.
- Save Canvas.
- Exit Application.

Các thao tác được chuyển đến Application thông qua use case hoặc service tương ứng.

---

# 10. APPLICATION FLOW

## 10.1. Startup Flow

```mermaid
flowchart TD
    A[Start Application] --> B[Load Configuration]
    B --> C[Initialize Dependencies]
    C --> D[Initialize Main Window]
    D --> E[Wait for User]
    E --> F[User Starts Camera]
    F --> G[Open Camera]
    G --> H{Camera Opened?}
    H -->|No| I[Display Error]
    H -->|Yes| J[Start Processing]
```

## 10.2. Frame Processing Flow

```mermaid
flowchart TD
    A[Read Camera Frame] --> B{Frame Valid?}
    B -->|No| C[Handle Camera Error]
    B -->|Yes| D[Detect Hand]
    D --> E{Hand Detected?}
    E -->|No| F[Return NONE]
    E -->|Yes| G[Convert to Hand Model]
    G --> H[Recognize Gesture]
    H --> I[Stabilize Gesture]
    I --> J[Create FrameResult]
    F --> J
    J --> K[Update UI]
```

## 10.3. Gesture Action Flow

```mermaid
flowchart TD
    A[Stable Gesture] --> B[Check Application Mode]
    B --> C{Mode}
    C -->|Drawing| D[Canvas Action]
    C -->|Computer Control| E[Computer Action]
    C -->|Idle| F[No Action]
    D --> G[Update Canvas]
    E --> H[Execute Controller]
```

## 10.4. Shutdown Flow

```mermaid
flowchart TD
    A[User Requests Exit] --> B[Stop Processing]
    B --> C[Release All Mouse Buttons]
    C --> D[Release Camera]
    D --> E[Close Hand Detector]
    E --> F[Close UI]
    F --> G[Application Exit]
```

Việc giải phóng tài nguyên phải được thực hiện kể cả khi xảy ra exception.

---

# 11. THREADING AND PERFORMANCE DESIGN

## 11.1. Vấn đề cần giải quyết

Xử lý camera và AI theo thời gian thực có thể làm giao diện bị treo nếu toàn bộ tác vụ chạy trên UI thread.

Do đó, AirControl AI sử dụng mô hình tách biệt:

- UI Thread: Hiển thị và tiếp nhận thao tác.
- Processing Worker: Đọc frame và thực hiện hand tracking, gesture recognition.

## 11.2. Luồng xử lý đề xuất

```text
Main UI Thread
     |
     | Start / Stop
     v
Processing Worker
     |
     +--> Camera Adapter
     |
     +--> Hand Detector
     |
     +--> Gesture Service
     |
     +--> Frame Result
              |
              v
        Qt Signal / Slot
              |
              v
          Main UI
```

## 11.3. Quy tắc thread safety

- Không cập nhật QWidget trực tiếp từ worker thread.
- Dùng Qt Signal/Slot để chuyển dữ liệu sang UI thread.
- Không để nhiều thread đồng thời truy cập camera.
- Không chia sẻ mutable state mà không có cơ chế đồng bộ.
- Khi dừng ứng dụng phải chờ worker kết thúc ở mức phù hợp.
- Không để queue frame tăng vô hạn.

## 11.4. Hiệu năng mục tiêu

Các mục tiêu ban đầu:

| Metric            | Target                           |
| ----------------- | -------------------------------- |
| Camera resolution | 640 × 480                        |
| Max tracked hands | 1                                |
| Processing FPS    | Mục tiêu 20 FPS trở lên          |
| UI responsiveness | Không bị block bởi inference     |
| Memory usage      | Không tăng liên tục khi chạy lâu |

Các mục tiêu cần được đo trên máy thực tế. Không coi đây là cam kết hiệu năng trước khi benchmark.

Ưu tiên xử lý frame mới nhất thay vì cố gắng xử lý toàn bộ frame cũ trong trường hợp hệ thống không theo kịp camera.

---

# 12. ERROR HANDLING DESIGN

## 12.1. Các nhóm lỗi

| Error              | Nguyên nhân                  | Cách xử lý                       |
| ------------------ | ---------------------------- | -------------------------------- |
| CameraNotFound     | Không tìm thấy webcam        | Hiển thị thông báo               |
| CameraOpenError    | Không mở được camera         | Dừng camera worker               |
| FrameReadError     | Không đọc được frame         | Thử lại có giới hạn hoặc dừng    |
| HandDetectionError | Detector gặp lỗi             | Log và xử lý theo chính sách     |
| InvalidGestureData | Dữ liệu gesture không hợp lệ | Bỏ qua kết quả frame             |
| ControllerError    | Điều khiển máy tính thất bại | Dừng hành động và giải phóng nút |
| CanvasSaveError    | Không lưu được ảnh           | Thông báo người dùng             |
| ConfigurationError | Cấu hình không hợp lệ        | Dùng giá trị an toàn hoặc dừng   |

## 12.2. Quy tắc xử lý

1. Không bỏ qua exception một cách im lặng.
2. Ghi log có ngữ cảnh.
3. Không để lỗi một frame làm sập toàn bộ ứng dụng nếu có thể phục hồi an toàn.
4. Nếu lỗi ảnh hưởng đến an toàn điều khiển, phải dừng hành động.
5. Khi không xác định được trạng thái hệ thống, ưu tiên trạng thái không thực thi hành động.

## 12.3. Logging

Sử dụng Python logging.

Các mức log:

- DEBUG: Thông tin phục vụ phát triển.
- INFO: Các sự kiện vận hành.
- WARNING: Vấn đề có thể phục hồi.
- ERROR: Lỗi chức năng.
- CRITICAL: Lỗi nghiêm trọng khiến ứng dụng không thể tiếp tục an toàn.

Không log dữ liệu hình ảnh webcam liên tục.

---

# 13. CONFIGURATION DESIGN

File:

`src/aircontrol/shared/config.py`

Quản lý cấu hình:

| Configuration            | Default |
| ------------------------ | ------- |
| CAMERA_INDEX             | 0       |
| CAMERA_WIDTH             | 640     |
| CAMERA_HEIGHT            | 480     |
| MAX_HANDS                | 1       |
| MIN_DETECTION_CONFIDENCE | 0.7     |
| MIN_TRACKING_CONFIDENCE  | 0.7     |
| GESTURE_HISTORY_SIZE     | 5       |
| GESTURE_MIN_OCCURRENCES  | 3       |
| DEBUG_MODE               | False   |

Các thông số cần thay đổi trong quá trình phát triển phải được quản lý tập trung.

Không để cùng một giá trị cấu hình xuất hiện ở nhiều file.

---

# 14. TESTING DESIGN

## 14.1. Unit Test

Tập trung vào logic độc lập:

| Module             | Test cases                            |
| ------------------ | ------------------------------------- |
| Hand Model         | Khởi tạo hợp lệ, dữ liệu không hợp lệ |
| Gesture Rules      | Tính khoảng cách, trạng thái ngón tay |
| Gesture Rules      | Nhận diện các gesture                 |
| Gesture Stabilizer | Ổn định, đổi gesture, reset           |
| Gesture Service    | Kết hợp recognition và stabilization  |
| Canvas Service     | Thêm điểm, kết thúc nét, xóa canvas   |
| Execute Action     | Mapping gesture và action             |

Không cần camera thật cho các unit test này.

## 14.2. Integration Test

Kiểm tra:

- OpenCV Camera kết hợp MediaPipe Detector.
- Hand Detector kết hợp Gesture Service.
- Gesture Service kết hợp Execute Action.
- Canvas Service kết hợp Canvas View ở mức giao tiếp phù hợp.

Có thể sử dụng video mẫu thay cho webcam để kiểm thử lặp lại.

## 14.3. End-to-End Test

Kiểm tra các luồng chính:

1. Khởi động ứng dụng.
2. Mở webcam.
3. Nhận diện bàn tay.
4. Nhận diện gesture.
5. Thực hiện thao tác vẽ.
6. Thực hiện thao tác điều khiển máy tính.
7. Dừng hệ thống và giải phóng tài nguyên.

Các thao tác máy tính thật phải được kiểm thử trong môi trường an toàn.

## 14.4. Testing principles

- Test phải có kết quả xác định.
- Không phụ thuộc vào thiết bị cá nhân nếu không cần thiết.
- Sử dụng mock cho interface bên ngoài.
- Test lỗi và điều kiện biên.
- Kiểm tra các trường hợp không phát hiện bàn tay.
- Kiểm tra khi camera bị ngắt.
- Kiểm tra việc dừng và giải phóng chuột.

---

# 15. SECURITY AND SAFETY DESIGN

AirControl AI có khả năng tác động trực tiếp đến máy tính thông qua chuột và bàn phím.

Do đó, cần có các cơ chế:

1. Computer Control mặc định ở trạng thái tắt khi ứng dụng khởi động.
2. Người dùng phải chủ động bật chế độ điều khiển.
3. Có phím tắt hoặc thao tác riêng để dừng điều khiển.
4. Khi mất tracking, không tiếp tục thực thi hành động giữ chuột.
5. Khi ứng dụng đóng, giải phóng tất cả nút chuột đang được giữ.
6. Giới hạn tọa độ chuột trong màn hình.
7. Không thực hiện thao tác nguy hiểm dựa trên một frame đơn lẻ.
8. Không thu thập hoặc gửi video webcam ra ngoài khi chưa có sự cho phép rõ ràng.

---

# 16. DEVELOPMENT PLAN

## Phase 1 – Environment, Camera and Hand Tracking

Mục tiêu: Có thể mở webcam và nhận diện bàn tay.

Thành phần:

- Domain Hand Model.
- CameraInterface.
- HandDetectorInterface.
- OpenCVCamera.
- MediaPipeHandDetector.

Kết quả:

- Mở webcam.
- Đọc frame.
- Phát hiện bàn tay.
- Trích xuất 21 landmarks.
- Hiển thị landmarks để debug.

Acceptance Criteria:

- Camera hoạt động ổn định.
- Không crash khi camera không khả dụng.
- Detector trả về Hand Model độc lập MediaPipe.
- Tài nguyên được giải phóng khi dừng.

## Phase 2 – Gesture Recognition

Mục tiêu: Nhận diện và ổn định cử chỉ.

Thành phần:

- Gesture Model.
- GestureRules.
- GestureService.
- GestureStabilizer.
- ProcessFrameUseCase.

Gesture MVP:

- INDEX_UP.
- PINCH.
- FIST.
- OPEN_PALM.
- TWO_FINGERS.
- NONE.

Acceptance Criteria:

- Nhận diện được các gesture theo quy tắc đã thiết kế.
- Hạn chế đổi gesture liên tục.
- Có unit test cho thuật toán.
- Không phụ thuộc webcam trong unit test.

## Phase 3 – Virtual Canvas

Mục tiêu: Vẽ bằng cử chỉ tay.

Thành phần:

- Canvas State.
- Canvas Service.
- Coordinate Mapping.
- Canvas View.

Acceptance Criteria:

- Di chuyển vị trí vẽ.
- Bắt đầu và kết thúc nét vẽ.
- Thay đổi màu và độ dày.
- Xóa canvas.
- Lưu ảnh.

## Phase 4 – Desktop UI and Overlay

Mục tiêu: Xây dựng giao diện ứng dụng.

Thành phần:

- MainWindow.
- CameraView.
- Overlay.
- Processing Worker.
- Qt Signal/Slot.

Acceptance Criteria:

- Giao diện không bị block khi xử lý camera.
- Có thể start và stop camera.
- Hiển thị gesture.
- Hiển thị trạng thái ứng dụng.

## Phase 5 – Computer Control

Mục tiêu: Điều khiển máy tính bằng gesture.

Thành phần:

- ComputerControllerInterface.
- PyAutoGUIController.
- ExecuteActionUseCase.
- Gesture-to-action mapping.
- Safety controls.

Acceptance Criteria:

- Điều khiển chuột theo vị trí bàn tay.
- Hỗ trợ click, hold, release và scroll theo mapping đã chốt.
- Có thể dừng điều khiển ngay.
- Không để nút chuột bị giữ khi ứng dụng dừng hoặc gặp lỗi.

## Phase 6 – Integration and Release

Mục tiêu: Hoàn thiện MVP.

Công việc:

- Integration testing.
- End-to-end testing.
- Performance testing.
- Fix bugs.
- Update documentation.
- Packaging.
- Create release.

---

# 17. DEFINITION OF DONE

Một module được coi là hoàn thành khi:

- Đúng trách nhiệm đã thiết kế.
- Không vi phạm Dependency Rule.
- Interface được triển khai đầy đủ.
- Có type hints ở các public methods quan trọng.
- Có xử lý lỗi phù hợp.
- Có unit test hoặc integration test tương ứng.
- Ruff không còn lỗi chưa xử lý.
- Không có circular import.
- Tài liệu được cập nhật nếu có thay đổi thiết kế.
- Có commit mô tả rõ thay đổi.

MVP được coi là hoàn thành khi:

- Toàn bộ luồng chính hoạt động.
- Các chức năng trong phạm vi MVP đáp ứng Acceptance Criteria.
- Computer Control có cơ chế an toàn.
- Ứng dụng không treo UI trong quá trình xử lý.
- Có test cho logic quan trọng.
- README và User Guide đủ để người khác cài đặt và sử dụng.

---

# 18. DESIGN DECISIONS AND FUTURE EXTENSION

## 18.1. Các quyết định thiết kế

| ID      | Decision                   | Lý do                                   |
| ------- | -------------------------- | --------------------------------------- |
| ADR-001 | Modular Clean Architecture | Tách biệt trách nhiệm                   |
| ADR-002 | MediaPipe Adapter          | Không phụ thuộc MediaPipe trong Domain  |
| ADR-003 | PyAutoGUI Adapter          | Tách điều khiển máy tính khỏi nghiệp vụ |
| ADR-004 | PySide6 Signal/Slot        | Tránh block UI                          |
| ADR-005 | Gesture Stabilizer         | Giảm nhận diện sai do frame dao động    |
| ADR-006 | Interface-based Testing    | Dễ mock và kiểm thử độc lập             |
| ADR-007 | Safe Control Default       | Tránh thao tác máy tính ngoài ý muốn    |

## 18.2. Khả năng mở rộng

Có thể mở rộng trong tương lai:

- Hỗ trợ nhiều bàn tay.
- Thêm gesture tùy chỉnh.
- Thêm mô hình hand tracking khác.
- Thêm chế độ điều khiển ứng dụng.
- Thêm cấu hình gesture theo người dùng.
- Thêm lưu lịch sử thao tác.
- Thêm plugin cho các nhóm hành động.

Không triển khai những chức năng này trong MVP nếu chưa có yêu cầu cụ thể.

---

# 19. IMPLEMENTATION RULES

Khi bắt đầu code:

1. Đọc SDD và xác định đúng layer của file.
2. Tạo interface trước khi triển khai adapter nếu có ranh giới phụ thuộc.
3. Xây dựng Domain Model trước các module sử dụng nó.
4. Viết unit test cho logic cốt lõi.
5. Triển khai từng module theo phase.
6. Kiểm tra dependency trước khi tích hợp.
7. Không để `main.py` chứa toàn bộ nghiệp vụ.
8. Không để UI gọi trực tiếp thư viện AI hoặc điều khiển máy tính.
9. Không tạo class hoặc interface nếu chưa có lý do thiết kế.
10. Cập nhật DD khi chữ ký method hoặc trách nhiệm class thay đổi đáng kể.

**END OF DOCUMENT**

Document ID: AAI-SDD-001  
Version: 1.0  
Architecture Baseline: Project Architecture Standard v1.0
