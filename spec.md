# PROJECT SPECIFICATION

# AIRCONTROL AI

**Document Version:** 1.1  
**Project Name:** AirControl AI  
**Programming Language:** Python 3.11  
**Platform:** Windows Desktop  
**Project Type:** Computer Vision – Hand Gesture Recognition – Desktop Automation  
**Document Status:** Development Specification

---

# 1. GIỚI THIỆU DỰ ÁN

## 1.1. Tổng quan

AirControl AI là ứng dụng desktop sử dụng camera và công nghệ Computer Vision để nhận diện bàn tay, phân tích cử chỉ và chuyển đổi chúng thành các hành động tương ứng trên máy tính.

Người dùng có thể tương tác với máy tính thông qua chuyển động bàn tay mà không cần trực tiếp sử dụng chuột hoặc bàn phím trong một số thao tác.

Ứng dụng cung cấp hai nhóm chức năng chính:

- **Virtual Drawing:** Vẽ, viết và thao tác trên bảng vẽ ảo bằng cử chỉ tay.
- **Computer Control:** Điều khiển chuột và một số thao tác máy tính bằng cử chỉ tay.

Hệ thống xử lý hình ảnh trực tiếp trên máy tính, không yêu cầu tải dữ liệu camera lên máy chủ.

## 1.2. Mục tiêu

- Nhận diện bàn tay thông qua webcam.
- Xác định 21 điểm landmark trên bàn tay.
- Nhận diện các cử chỉ cơ bản.
- Chuyển đổi cử chỉ thành hành động tương ứng.
- Hỗ trợ vẽ và viết trên bảng vẽ ảo.
- Hỗ trợ điều khiển con trỏ chuột.
- Hiển thị giao diện camera và lớp phủ trên desktop.
- Xây dựng kiến trúc module độc lập, dễ mở rộng và kiểm thử.

## 1.3. Phạm vi dự án

### In Scope

1. Camera Management.
2. Hand Tracking.
3. Gesture Recognition.
4. Gesture-based Action Control.
5. Virtual Canvas.
6. Desktop Overlay.
7. Mouse Control.
8. Basic AI Enhancement.

### Out of Scope – phiên bản đầu

- Nhận diện nhiều người dùng đồng thời.
- Nhận diện toàn bộ ngôn ngữ ký hiệu.
- Điều khiển máy tính từ xa.
- Trợ lý AI kết nối LLM trên cloud.
- Điều khiển toàn bộ hệ điều hành bằng giọng nói.
- Huấn luyện mô hình AI riêng từ đầu.

## 1.4. Đối tượng sử dụng

Người dùng máy tính cá nhân có webcam, muốn tương tác với máy tính bằng cử chỉ tay.

---

# 2. SOFTWARE REQUIREMENTS SPECIFICATION (SRS)

## 2.1. Functional Requirements

| ID    | Chức năng           | Mô tả                                     | Mức độ |
| ----- | ------------------- | ----------------------------------------- | ------ |
| FR-01 | Camera Management   | Khởi tạo, đọc và giải phóng webcam        | Must   |
| FR-02 | Hand Detection      | Phát hiện bàn tay trong hình ảnh          | Must   |
| FR-03 | Landmark Detection  | Trích xuất 21 điểm trên bàn tay           | Must   |
| FR-04 | Gesture Recognition | Nhận diện cử chỉ tay cơ bản               | Must   |
| FR-05 | Gesture Stability   | Giảm nhận diện nhầm và kích hoạt liên tục | Must   |
| FR-06 | Virtual Canvas      | Vẽ và viết bằng cử chỉ tay                | Must   |
| FR-07 | Canvas Operations   | Đổi màu, kích thước bút, xóa và lưu ảnh   | Must   |
| FR-08 | Desktop Overlay     | Hiển thị lớp phủ trên desktop             | Should |
| FR-09 | Mouse Control       | Di chuyển và thao tác chuột bằng tay      | Should |
| FR-10 | Scroll Control      | Cuộn trang bằng cử chỉ                    | Should |
| FR-11 | Safety Control      | Bật/tắt chế độ điều khiển máy tính        | Must   |
| FR-12 | AI Enhancement      | Nhận diện hình dạng và hỗ trợ OCR         | Could  |

## 2.2. Mô tả chức năng

### FR-01 – Camera Management

- Mở webcam mặc định.
- Cho phép cấu hình độ phân giải.
- Đọc hình ảnh theo từng frame.
- Kiểm tra trạng thái camera.
- Giải phóng tài nguyên khi ứng dụng đóng.

### FR-02 và FR-03 – Hand Tracking

- Nhận diện tối đa một bàn tay trong phiên bản MVP.
- Phát hiện 21 landmarks.
- Trả về tọa độ x, y, z của từng landmark.
- Hiển thị các điểm và đường nối trên hình ảnh camera.
- Trả về kết quả rỗng nếu không phát hiện bàn tay.

### FR-04 – Gesture Recognition

Các cử chỉ cơ bản:

| Gesture     | Mô tả                     | Mục đích                           |
| ----------- | ------------------------- | ---------------------------------- |
| INDEX_UP    | Chỉ ngón trỏ              | Di chuyển con trỏ hoặc chuẩn bị vẽ |
| PINCH       | Chụm ngón cái và ngón trỏ | Chọn hoặc nhấn                     |
| FIST        | Nắm bàn tay               | Dừng thao tác hoặc xóa theo chế độ |
| OPEN_PALM   | Xòe bàn tay               | Dừng hoặc chuyển chế độ            |
| TWO_FINGERS | Giơ hai ngón tay          | Cuộn hoặc chọn công cụ             |

Việc ánh xạ cử chỉ sang hành động phải được quản lý bởi ActionController, không đặt trực tiếp trong HandDetector.

### FR-05 – Gesture Stability

- Kiểm tra cử chỉ qua nhiều frame.
- Sử dụng ngưỡng thời gian hoặc số frame ổn định.
- Có cơ chế cooldown giữa các lần kích hoạt.
- Tránh một cử chỉ ngắn gây ra nhiều hành động liên tiếp.

### FR-06 và FR-07 – Virtual Canvas

- Vẽ nét tự do.
- Viết chữ bằng tay.
- Vẽ đường thẳng.
- Vẽ hình tròn.
- Vẽ hình trái tim.
- Thay đổi màu bút.
- Thay đổi kích thước bút.
- Xóa nội dung.
- Lưu bản vẽ thành ảnh.

Trong MVP, chữ viết được lưu dưới dạng nét vẽ. Nhận diện chữ viết bằng OCR là chức năng mở rộng.

### FR-08 – Desktop Overlay

- Hiển thị lớp phủ trên màn hình.
- Hỗ trợ nền trong suốt.
- Có thể hiển thị con trỏ hoặc bảng vẽ ảo.
- Không làm mất khả năng thao tác với các ứng dụng khác.
- Có thể ẩn hoặc đóng overlay.

### FR-09 và FR-10 – Computer Control

- Di chuyển chuột theo vị trí ngón trỏ.
- Nhấn chuột bằng cử chỉ PINCH.
- Giữ và thả chuột theo trạng thái cử chỉ.
- Cuộn trang bằng cử chỉ được cấu hình.
- Có cơ chế giới hạn và làm mượt chuyển động.

### FR-11 – Safety Control

- Computer Control mặc định ở trạng thái tắt khi khởi động.
- Người dùng phải chủ động bật chế độ điều khiển.
- Có thao tác dừng khẩn cấp.
- Khi mất tracking, hệ thống phải giải phóng trạng thái giữ chuột.
- Không tự động thực hiện thao tác nguy hiểm khi nhận diện không chắc chắn.

### FR-12 – AI Enhancement

Các tính năng dự kiến:

- Nhận diện hình học để chuyển nét vẽ thành hình cơ bản.
- OCR để nhận diện chữ viết.
- Mở rộng tập cử chỉ.
- Hỗ trợ câu lệnh bằng giọng nói.

## 2.3. Non-Functional Requirements

| ID     | Yêu cầu         | Mô tả                                               |
| ------ | --------------- | --------------------------------------------------- |
| NFR-01 | Performance     | Mục tiêu 20–30 FPS trên cấu hình phù hợp            |
| NFR-02 | Reliability     | Xử lý được tình trạng mất camera hoặc mất tracking  |
| NFR-03 | Maintainability | Tổ chức code theo module độc lập                    |
| NFR-04 | Extensibility   | Có thể bổ sung gesture và action mới                |
| NFR-05 | Privacy         | Xử lý camera local, không upload mặc định           |
| NFR-06 | Usability       | Giao diện dễ hiểu, thao tác rõ ràng                 |
| NFR-07 | Resource Usage  | Ưu tiên chạy CPU, tối ưu cho máy cấu hình phổ thông |

## 2.4. Acceptance Criteria

| ID    | Tiêu chí nghiệm thu                                           |
| ----- | ------------------------------------------------------------- |
| AC-01 | Ứng dụng mở được webcam                                       |
| AC-02 | Hiển thị hình ảnh camera theo thời gian thực                  |
| AC-03 | Phát hiện được bàn tay                                        |
| AC-04 | Hiển thị được 21 landmarks                                    |
| AC-05 | Nhận diện được các cử chỉ cơ bản                              |
| AC-06 | Không kích hoạt hành động liên tục do nhận diện không ổn định |
| AC-07 | Vẽ được nét tự do trên canvas                                 |
| AC-08 | Lưu được bản vẽ thành ảnh                                     |
| AC-09 | Bật/tắt được desktop overlay                                  |
| AC-10 | Điều khiển chuột khi Computer Control được bật                |
| AC-11 | Có thể dừng điều khiển an toàn                                |
| AC-12 | Giải phóng camera và tài nguyên khi đóng ứng dụng             |

---

# 3. SYSTEM DESIGN (SD)

## 3.1. Công nghệ sử dụng

| Thành phần           | Công nghệ                | Mục đích                     |
| -------------------- | ------------------------ | ---------------------------- |
| Programming Language | Python 3.11              | Ngôn ngữ chính               |
| Computer Vision      | OpenCV Contrib 4.11.0.86 | Xử lý hình ảnh               |
| Hand Tracking        | MediaPipe 0.10.21        | Phát hiện landmarks          |
| Numerical Processing | NumPy 1.26.4             | Xử lý dữ liệu tọa độ         |
| Desktop GUI          | PySide6                  | Giao diện desktop và overlay |
| Mouse Automation     | PyAutoGUI                | Điều khiển chuột             |
| Testing              | pytest                   | Kiểm thử                     |
| Version Control      | Git                      | Quản lý mã nguồn             |

**Nguyên tắc:** Sử dụng MediaPipe pretrained model để phát hiện bàn tay, không tự huấn luyện mô hình ở giai đoạn đầu.

## 3.2. System Architecture

Hệ thống được chia thành các tầng:

1. **Input Layer:** Nhận hình ảnh từ webcam.
2. **Vision Layer:** Xử lý hình ảnh và nhận diện landmarks.
3. **Recognition Layer:** Phân loại cử chỉ.
4. **Application Layer:** Xử lý nghiệp vụ vẽ và điều khiển.
5. **Presentation Layer:** Hiển thị giao diện và overlay.
6. **System Integration Layer:** Giao tiếp với hệ điều hành.

### Architecture Diagram

```mermaid
flowchart TD
    A[Webcam] --> B[CameraManager]
    B --> C[HandDetector]
    C --> D[Landmark Data]
    D --> E[GestureRecognizer]
    E --> F[GestureStabilizer]
    F --> G[ActionController]

    G --> H[CanvasController]
    G --> I[ComputerController]

    H --> J[VirtualCanvas]
    J --> K[MainWindow / Overlay]

    I --> L[PyAutoGUI]
    K --> M[Desktop UI]
```

## 3.3. Project Structure

```text
AirControl-AI/
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── camera/
│   │   ├── __init__.py
│   │   └── camera_manager.py
│   │
│   ├── hand_tracking/
│   │   ├── __init__.py
│   │   └── hand_detector.py
│   │
│   ├── gesture/
│   │   ├── __init__.py
│   │   ├── gesture_recognizer.py
│   │   └── gesture_stabilizer.py
│   │
│   ├── controller/
│   │   ├── __init__.py
│   │   ├── action_controller.py
│   │   └── computer_controller.py
│   │
│   ├── canvas/
│   │   ├── __init__.py
│   │   ├── virtual_canvas.py
│   │   └── canvas_controller.py
│   │
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── main_window.py
│   │   └── overlay.py
│   │
│   └── utils/
│       ├── __init__.py
│       └── config.py
│
├── assets/
│   ├── icons/
│   └── models/
│
├── tests/
│   ├── test_camera.py
│   ├── test_hand_tracking.py
│   ├── test_gesture.py
│   └── test_canvas.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

Cấu trúc có thể được mở rộng khi triển khai. Không tạo tất cả file ngay từ đầu; chỉ tạo file khi Phase tương ứng bắt đầu.

## 3.4. Nguyên tắc phân chia trách nhiệm

| Module             | Trách nhiệm                     |
| ------------------ | ------------------------------- |
| CameraManager      | Quản lý webcam và frame         |
| HandDetector       | Phát hiện bàn tay và landmarks  |
| GestureRecognizer  | Phân loại cử chỉ                |
| GestureStabilizer  | Kiểm tra độ ổn định             |
| ActionController   | Điều phối hành động             |
| VirtualCanvas      | Quản lý nội dung bản vẽ         |
| CanvasController   | Chuyển cử chỉ thành thao tác vẽ |
| ComputerController | Thực thi thao tác chuột         |
| MainWindow         | Giao diện chính                 |
| Overlay            | Hiển thị lớp phủ desktop        |
| Config             | Quản lý cấu hình                |

Không module nào được tự ý thực hiện nghiệp vụ thuộc trách nhiệm của module khác.

---

# 4. DETAILED DESIGN (DD)

DD mô tả thiết kế chi tiết trước khi triển khai code. Các class, method và dữ liệu dưới đây là thiết kế mục tiêu; tên hoặc chữ ký có thể được điều chỉnh khi kiểm chứng thư viện, nhưng phải cập nhật tài liệu nếu có thay đổi kiến trúc.

## 4.1. Data Design

### 4.1.1. Hand Landmark

Mỗi bàn tay có 21 landmarks.

Mỗi landmark chứa:

| Field | Kiểu dữ liệu | Ý nghĩa          |
| ----- | ------------ | ---------------- |
| id    | int          | Số thứ tự điểm   |
| x     | float        | Tọa độ ngang     |
| y     | float        | Tọa độ dọc       |
| z     | float        | Độ sâu tương đối |

Quy ước:

- Tọa độ x và y được chuẩn hóa trong khoảng 0–1.
- Tọa độ pixel được tính theo kích thước frame khi cần hiển thị.
- z là tọa độ độ sâu tương đối do mô hình cung cấp.

### 4.1.2. Gesture Data

Một kết quả nhận diện cử chỉ cần có:

| Field        | Kiểu dữ liệu | Ý nghĩa                       |
| ------------ | ------------ | ----------------------------- |
| gesture_name | string       | Tên cử chỉ                    |
| confidence   | float        | Độ tin cậy nếu nguồn cung cấp |
| timestamp    | float        | Thời điểm nhận diện           |
| is_stable    | bool         | Cử chỉ đã ổn định hay chưa    |

Nếu thuật toán hình học không cung cấp confidence theo xác suất, không được tự coi một giá trị khoảng cách là xác suất. Có thể sử dụng trạng thái hợp lệ hoặc điểm đánh giá nội bộ riêng.

### 4.1.3. Canvas Data

Một nét vẽ có thể chứa:

| Field     | Kiểu dữ liệu | Ý nghĩa          |
| --------- | ------------ | ---------------- |
| points    | list         | Danh sách tọa độ |
| color     | string       | Màu nét          |
| thickness | int          | Độ dày nét       |
| tool      | string       | Công cụ vẽ       |
| timestamp | float        | Thời điểm tạo    |

Canvas quản lý danh sách các nét vẽ và trạng thái công cụ hiện tại.

## 4.2. Module Design – Camera

**File:** `src/camera/camera_manager.py`

**Class:** `CameraManager`

### Trách nhiệm

- Mở webcam.
- Đọc frame.
- Cấu hình độ phân giải.
- Kiểm tra trạng thái camera.
- Giải phóng tài nguyên.

### Methods

| Method         | Input                       | Output          | Mô tả             |
| -------------- | --------------------------- | --------------- | ----------------- |
| `__init__()`   | camera_index, width, height | None            | Khởi tạo cấu hình |
| `open()`       | None                        | bool            | Mở camera         |
| `read_frame()` | None                        | frame hoặc None | Đọc frame         |
| `is_opened()`  | None                        | bool            | Kiểm tra camera   |
| `release()`    | None                        | None            | Giải phóng camera |

### Processing Flow

```text
Application Start
      |
      v
Create CameraManager
      |
      v
Open Camera
      |
      +---- Failed ----> Raise/Report Camera Error
      |
      v
Read Frame
      |
      +---- Failed ----> Return None / Handle Failure
      |
      v
Return Frame
      |
      v
Release Camera on Shutdown
```

### Error Handling

- Không mở được webcam: thông báo lỗi.
- Không đọc được frame: không truyền dữ liệu lỗi sang module tiếp theo.
- Camera bị ngắt: dừng hoặc thử khởi tạo lại theo chính sách được cấu hình.
- Khi đóng ứng dụng: luôn giải phóng tài nguyên.

## 4.3. Module Design – Hand Tracking

**File:** `src/hand_tracking/hand_detector.py`

**Class:** `HandDetector`

### Trách nhiệm

- Nhận frame từ CameraManager.
- Chuyển đổi định dạng hình ảnh phù hợp với MediaPipe.
- Phát hiện bàn tay.
- Trích xuất 21 landmarks.
- Vẽ landmarks phục vụ debug khi cần.

### Methods

| Method             | Input            | Output           | Mô tả              |
| ------------------ | ---------------- | ---------------- | ------------------ |
| `__init__()`       | detection_config | None             | Khởi tạo MediaPipe |
| `detect()`         | frame            | detection result | Phát hiện bàn tay  |
| `get_landmarks()`  | detection result | list hoặc None   | Lấy landmarks      |
| `draw_landmarks()` | frame, landmarks | frame            | Vẽ điểm và kết nối |
| `close()`          | None             | None             | Đóng detector      |

### Quy tắc xử lý

- Input là frame BGR từ OpenCV.
- Chuyển BGR sang RGB trước khi xử lý bằng MediaPipe.
- Không phát hiện bàn tay: trả về kết quả rỗng.
- Có bàn tay: trích xuất 21 điểm.
- Không thực hiện phân loại cử chỉ tại module này.

## 4.4. Module Design – Gesture Recognition

**File:** `src/gesture/gesture_recognizer.py`

**Class:** `GestureRecognizer`

### Trách nhiệm

Phân tích vị trí tương đối của các landmarks để xác định cử chỉ.

### Methods

| Method                 | Input                | Output         | Mô tả                  |
| ---------------------- | -------------------- | -------------- | ---------------------- |
| `__init__()`           | config               | None           | Khởi tạo ngưỡng        |
| `recognize()`          | landmarks            | gesture result | Nhận diện cử chỉ       |
| `is_finger_extended()` | landmarks, finger_id | bool           | Kiểm tra ngón tay duỗi |
| `calculate_distance()` | point_a, point_b     | float          | Tính khoảng cách       |
| `recognize_pinch()`    | landmarks            | bool           | Kiểm tra pinch         |
| `recognize_fist()`     | landmarks            | bool           | Kiểm tra nắm tay       |

### Nguyên tắc nhận diện

- Sử dụng tọa độ tương đối giữa các landmarks.
- Không phụ thuộc hoàn toàn vào tọa độ pixel tuyệt đối.
- Có xét sự khác biệt giữa các kích thước bàn tay và khoảng cách camera.
- Sử dụng ngưỡng có thể cấu hình.
- Tránh nhận diện đồng thời nhiều cử chỉ mâu thuẫn.

## 4.5. Module Design – Gesture Stability

**File:** `src/gesture/gesture_stabilizer.py`

**Class:** `GestureStabilizer`

### Trách nhiệm

Xác nhận một cử chỉ đã ổn định trước khi cho phép thực hiện hành động.

### Methods

| Method          | Input              | Output         | Mô tả               |
| --------------- | ------------------ | -------------- | ------------------- |
| `__init__()`    | config             | None           | Khởi tạo bộ lọc     |
| `update()`      | gesture, timestamp | stable gesture | Cập nhật trạng thái |
| `reset()`       | None               | None           | Xóa lịch sử         |
| `is_cooldown()` | timestamp          | bool           | Kiểm tra cooldown   |

### Quy tắc

- Duy trì lịch sử cử chỉ trong một cửa sổ frame.
- Cử chỉ phải đạt điều kiện ổn định.
- Một hành động chỉ được kích hoạt một lần trong khoảng cooldown.
- Khi mất bàn tay, trạng thái ổn định phải được reset phù hợp.

## 4.6. Module Design – Action Controller

**File:** `src/controller/action_controller.py`

**Class:** `ActionController`

### Trách nhiệm

Nhận cử chỉ đã ổn định và quyết định hành động tương ứng.

### Methods

| Method               | Input         | Output | Mô tả               |
| -------------------- | ------------- | ------ | ------------------- |
| `__init__()`         | controllers   | None   | Nhận các controller |
| `process_gesture()`  | gesture, mode | None   | Điều phối hành động |
| `set_mode()`         | mode          | None   | Thay đổi chế độ     |
| `stop_all_actions()` | None          | None   | Dừng hành động      |

### Nguyên tắc

ActionController không trực tiếp xử lý tọa độ webcam hoặc gọi API hệ điều hành tùy tiện.

Nó chỉ điều phối:

- CanvasController khi ở chế độ vẽ.
- ComputerController khi ở chế độ điều khiển máy tính.

## 4.7. Module Design – Virtual Canvas

**File:** `src/canvas/virtual_canvas.py`

**Class:** `VirtualCanvas`

### Trách nhiệm

Quản lý dữ liệu bản vẽ và thao tác trên canvas.

### Methods

| Method            | Input         | Output | Mô tả               |
| ----------------- | ------------- | ------ | ------------------- |
| `__init__()`      | width, height | None   | Khởi tạo canvas     |
| `start_stroke()`  | point         | None   | Bắt đầu nét         |
| `add_point()`     | point         | None   | Thêm tọa độ         |
| `end_stroke()`    | None          | None   | Kết thúc nét        |
| `clear()`         | None          | None   | Xóa canvas          |
| `set_color()`     | color         | None   | Đổi màu             |
| `set_thickness()` | thickness     | None   | Đổi độ dày          |
| `render()`        | None          | image  | Tạo hình ảnh canvas |
| `save()`          | file_path     | bool   | Lưu bản vẽ          |

### Quy tắc

- Tách dữ liệu nét vẽ khỏi giao diện.
- Không lưu trực tiếp tọa độ camera vào canvas nếu chưa chuyển đổi hệ tọa độ.
- Có thể mở rộng undo/redo ở phiên bản sau.

## 4.8. Module Design – Canvas Controller

**File:** `src/canvas/canvas_controller.py`

**Class:** `CanvasController`

### Trách nhiệm

Chuyển đổi cử chỉ tay thành thao tác trên VirtualCanvas.

### Methods

| Method              | Input              | Output       | Mô tả            |
| ------------------- | ------------------ | ------------ | ---------------- |
| `__init__()`        | canvas             | None         | Khởi tạo         |
| `process_gesture()` | gesture, landmarks | None         | Xử lý cử chỉ     |
| `map_position()`    | normalized point   | canvas point | Chuyển hệ tọa độ |
| `start_drawing()`   | point              | None         | Bắt đầu vẽ       |
| `stop_drawing()`    | None               | None         | Dừng vẽ          |

### Quy tắc

- Chỉ vẽ khi cử chỉ được xác nhận.
- Khi mất tracking phải kết thúc nét hiện tại.
- Làm mượt tọa độ để hạn chế nét rung.
- Không để thao tác vẽ ảnh hưởng tới ComputerController.

## 4.9. Module Design – Computer Controller

**File:** `src/controller/computer_controller.py`

**Class:** `ComputerController`

### Trách nhiệm

Thực hiện các thao tác điều khiển máy tính.

### Methods

| Method             | Input     | Output | Mô tả           |
| ------------------ | --------- | ------ | --------------- |
| `__init__()`       | config    | None   | Khởi tạo        |
| `enable()`         | None      | None   | Bật điều khiển  |
| `disable()`        | None      | None   | Tắt điều khiển  |
| `move_mouse()`     | x, y      | None   | Di chuyển chuột |
| `mouse_down()`     | None      | None   | Nhấn giữ        |
| `mouse_up()`       | None      | None   | Thả chuột       |
| `scroll()`         | direction | None   | Cuộn            |
| `emergency_stop()` | None      | None   | Dừng khẩn cấp   |

### Quy tắc an toàn

- Mặc định disable.
- Không nhận lệnh khi chưa enable.
- Kiểm tra tọa độ trước khi di chuyển.
- Khi mất tracking phải thả chuột nếu đang giữ.
- Khi disable phải giải phóng mọi trạng thái giữ chuột.
- Có cooldown cho click và scroll.
- Không thực thi hành động nếu dữ liệu đầu vào không hợp lệ.

## 4.10. Module Design – Main Window và Overlay

**Files:**

- `src/ui/main_window.py`
- `src/ui/overlay.py`

### MainWindow

Trách nhiệm:

- Hiển thị giao diện chính.
- Hiển thị camera.
- Hiển thị trạng thái tracking.
- Bật/tắt chế độ vẽ.
- Bật/tắt Computer Control.
- Hiển thị thông báo lỗi.

### Overlay

Trách nhiệm:

- Tạo cửa sổ trong suốt.
- Hiển thị canvas hoặc con trỏ ảo.
- Hỗ trợ chế độ luôn nổi nếu cần.
- Cho phép ẩn hoặc đóng.

Giao diện không trực tiếp thực hiện xử lý nhận diện. Các nghiệp vụ phải được chuyển tới controller tương ứng.

## 4.11. Application Processing Flow

### Luồng tổng thể

```text
Application Start
       |
       v
Initialize Configuration
       |
       v
Initialize Camera
       |
       v
Initialize Hand Detector
       |
       v
Read Camera Frame
       |
       v
Detect Hand
       |
       +---- No Hand ----> Reset Tracking State
       |                         |
       |                         v
       |                    Next Frame
       |
       v
Extract 21 Landmarks
       |
       v
Recognize Gesture
       |
       v
Check Gesture Stability
       |
       v
Action Controller
       |
       +---- Drawing Mode ----> Canvas Controller
       |
       +---- Control Mode ----> Computer Controller
       |
       v
Update UI / Overlay
       |
       v
Next Frame
```

### Luồng kết thúc

```text
User Closes Application
       |
       v
Stop Active Actions
       |
       v
Release Mouse State
       |
       v
Close Hand Detector
       |
       v
Release Camera
       |
       v
Close UI
       |
       v
Application Exit
```

## 4.12. Interface Design – Giao tiếp giữa module

| Module nguồn      | Module nhận         | Dữ liệu truyền                  |
| ----------------- | ------------------- | ------------------------------- |
| CameraManager     | HandDetector        | Frame                           |
| HandDetector      | GestureRecognizer   | Landmarks                       |
| GestureRecognizer | GestureStabilizer   | Gesture result                  |
| GestureStabilizer | ActionController    | Stable gesture                  |
| ActionController  | CanvasController    | Gesture, landmarks              |
| ActionController  | ComputerController  | Gesture, landmarks              |
| CanvasController  | VirtualCanvas       | Canvas coordinates, tool action |
| MainWindow        | Controllers         | User commands                   |
| Overlay           | MainWindow / Canvas | Image hoặc trạng thái hiển thị  |

**Nguyên tắc:** Module chỉ giao tiếp thông qua interface đã xác định, tránh phụ thuộc chéo và import vòng.

## 4.13. Error Handling Design

| Tình huống              | Cách xử lý                                   |
| ----------------------- | -------------------------------------------- |
| Camera không mở được    | Thông báo lỗi và không tiếp tục xử lý frame  |
| Camera mất kết nối      | Dừng xử lý, giải phóng trạng thái điều khiển |
| Không phát hiện bàn tay | Bỏ qua frame và reset trạng thái cần thiết   |
| Landmarks không hợp lệ  | Không phân loại cử chỉ                       |
| Cử chỉ không rõ ràng    | Không thực hiện hành động                    |
| Lỗi khi lưu ảnh         | Thông báo và giữ dữ liệu canvas              |
| Lỗi điều khiển chuột    | Dừng Computer Control và thả chuột           |
| Lỗi giao diện           | Thông báo, đóng tài nguyên an toàn           |

## 4.14. Security & Safety Design

- Camera chỉ được truy cập khi ứng dụng hoạt động.
- Không ghi hình hoặc tải hình ảnh lên cloud mặc định.
- Computer Control phải có trạng thái bật/tắt riêng.
- Không cho phép controller điều khiển hệ thống khi chưa được kích hoạt.
- Khi ứng dụng gặp lỗi phải ưu tiên giải phóng chuột và camera.
- Có thể bổ sung phím tắt dừng khẩn cấp.
- Không thực hiện hành động dựa trên một frame nhận diện đơn lẻ.

---

# 5. DEVELOPMENT PLAN

Dự án được chia thành 6 Phase.

## Phase 1 – Camera & Hand Tracking

**Mục tiêu:** Mở webcam và nhận diện bàn tay.

Công việc:

1. Kiểm tra môi trường Python.
2. Xây dựng CameraManager.
3. Xây dựng HandDetector.
4. Hiển thị hình ảnh webcam.
5. Hiển thị 21 landmarks.
6. Kiểm tra trường hợp không phát hiện bàn tay.

**Deliverables:**

- Camera hoạt động.
- Hand tracking hoạt động.
- Có kết quả landmarks.

**Acceptance Criteria:**

- Mở được camera.
- Hình ảnh hiển thị liên tục.
- Nhận diện được bàn tay.
- Hiển thị đúng 21 landmarks.
- Đóng ứng dụng giải phóng camera.

## Phase 2 – Gesture Recognition

**Mục tiêu:** Nhận diện cử chỉ tay.

Công việc:

1. Xây dựng GestureRecognizer.
2. Tính khoảng cách giữa landmarks.
3. Xác định ngón tay duỗi hoặc gập.
4. Nhận diện các cử chỉ cơ bản.
5. Xây dựng GestureStabilizer.
6. Kiểm thử độ ổn định.

**Deliverables:**

- Nhận diện được các gesture cơ bản.
- Có cơ chế chống kích hoạt nhầm.

## Phase 3 – Virtual Canvas

**Mục tiêu:** Vẽ và viết bằng cử chỉ tay.

Công việc:

1. Xây dựng VirtualCanvas.
2. Xây dựng CanvasController.
3. Chuyển tọa độ landmarks sang canvas.
4. Vẽ nét tự do.
5. Thay đổi màu và kích thước bút.
6. Xóa và lưu bản vẽ.

**Deliverables:**

- Canvas hoạt động.
- Vẽ được bằng tay.
- Lưu được ảnh.

## Phase 4 – Desktop Overlay

**Mục tiêu:** Hiển thị canvas và thông tin tracking trên desktop.

Công việc:

1. Xây dựng MainWindow.
2. Xây dựng Overlay.
3. Tạo cửa sổ trong suốt.
4. Tích hợp VirtualCanvas.
5. Kiểm tra tương tác với ứng dụng khác.

**Deliverables:**

- Giao diện desktop.
- Overlay hoạt động.

## Phase 5 – Computer Control

**Mục tiêu:** Điều khiển chuột bằng cử chỉ.

Công việc:

1. Xây dựng ComputerController.
2. Ánh xạ tọa độ bàn tay sang màn hình.
3. Di chuyển chuột.
4. Click và giữ/thả chuột.
5. Cuộn trang.
6. Bổ sung Safety Control.
7. Kiểm thử các tình huống mất tracking.

**Deliverables:**

- Điều khiển chuột.
- Có cơ chế bật/tắt an toàn.

## Phase 6 – AI Enhancement

**Mục tiêu:** Mở rộng khả năng nhận diện và tương tác.

Công việc:

1. Nhận diện hình học.
2. OCR chữ viết.
3. Mở rộng gesture.
4. Tối ưu độ ổn định.
5. Nghiên cứu nhận diện giọng nói.

**Deliverables:**

- Các tính năng AI mở rộng được tích hợp theo mức độ ưu tiên.

---

# 6. TESTING STRATEGY

## 6.1. Unit Testing

Kiểm thử từng module độc lập:

- CameraManager.
- HandDetector.
- GestureRecognizer.
- GestureStabilizer.
- VirtualCanvas.
- CanvasController.
- ComputerController.

Các module phụ thuộc thiết bị thật cần được tách interface hoặc mock để có thể kiểm thử logic mà không cần webcam.

## 6.2. Integration Testing

Kiểm thử sự phối hợp giữa các module:

- CameraManager → HandDetector.
- HandDetector → GestureRecognizer.
- GestureRecognizer → GestureStabilizer.
- GestureStabilizer → ActionController.
- ActionController → CanvasController.
- ActionController → ComputerController.

## 6.3. System Testing

Kiểm thử toàn bộ ứng dụng:

- Khởi động và đóng ứng dụng.
- Nhận diện cử chỉ trong điều kiện ánh sáng khác nhau.
- Kiểm tra độ trễ và FPS.
- Kiểm tra khi bàn tay rời khỏi camera.
- Kiểm tra bật/tắt điều khiển máy tính.
- Kiểm tra lỗi camera và lỗi lưu ảnh.

## 6.4. Safety Testing

- Computer Control mặc định tắt.
- Không di chuyển chuột khi chế độ điều khiển tắt.
- Không giữ chuột sau khi mất tracking.
- Không thực hiện click liên tục do một cử chỉ kéo dài.
- Dừng được toàn bộ hành động khi kích hoạt emergency stop.

---

# 7. IMPLEMENTATION RULES

## 7.1. Quy tắc phát triển

1. Không triển khai toàn bộ hệ thống cùng lúc.
2. Mỗi Phase phải có mục tiêu và tiêu chí nghiệm thu.
3. Hoàn thiện DD cho Phase trước khi code Phase đó.
4. Mỗi module chỉ đảm nhiệm một nhóm trách nhiệm rõ ràng.
5. Không viết nghiệp vụ trong giao diện.
6. Không gọi trực tiếp API hệ điều hành từ GestureRecognizer.
7. Không để một module phụ thuộc vào quá nhiều module khác.
8. Xử lý tài nguyên bằng cơ chế cleanup rõ ràng.
9. Viết test cho logic quan trọng.
10. Cập nhật tài liệu khi thay đổi thiết kế.

## 7.2. Quy trình triển khai một module

Mỗi module phải tuân thủ:

1. Xác định mục tiêu.
2. Đọc DD liên quan.
3. Xác định input và output.
4. Xác định class và methods.
5. Giải thích thuật toán.
6. Viết code.
7. Kiểm thử độc lập.
8. Tích hợp với module liên quan.
9. Review và cập nhật tài liệu.

## 7.3. Quy tắc quản lý code

- Sử dụng virtual environment `.venv`.
- Khóa phiên bản thư viện trong requirements.txt.
- Không commit `.venv`.
- Không commit file cache.
- Sử dụng Git để quản lý phiên bản.
- Đặt tên class theo PascalCase.
- Đặt tên method và biến theo snake_case.
- Viết docstring cho class và method quan trọng.

---

# 8. ENVIRONMENT CONFIGURATION

## 8.1. Python

Python 3.11.3.

## 8.2. Dependencies

File `requirements.txt`:

```text
numpy==1.26.4
mediapipe==0.10.21
opencv-contrib-python==4.11.0.86
PySide6
PyAutoGUI
pytest
```

Các thư viện bổ sung phải được cài và kiểm tra tương thích trước khi đưa vào requirements.txt.

## 8.3. Git Ignore

```text
.venv/
__pycache__/
*.pyc
.env
.pytest_cache/
```

---

# 9. CURRENT PROJECT STATUS

**Current Phase:** Phase 1 – Camera & Hand Tracking

**Completed / In Progress:**

- Đã tạo thư mục dự án AirControl-AI.
- Đã cài Python 3.11.3.
- Đã tạo virtual environment `.venv`.
- Đã thực hiện cài đặt các thư viện nền tảng.
- Đang hoàn thiện việc kiểm tra tính tương thích môi trường.

**Next Tasks:**

1. Kiểm tra `pip check`.
2. Kiểm tra import OpenCV, MediaPipe và NumPy.
3. Kiểm tra MediaPipe API có sẵn.
4. Hoàn thiện DD chi tiết cho Phase 1.
5. Bắt đầu triển khai CameraManager.
6. Triển khai HandDetector.
7. Kiểm thử webcam và hand tracking.

---

# 10. FUTURE DEVELOPMENT

Sau khi hoàn thành MVP, có thể mở rộng:

- Nhận diện nhiều bàn tay.
- Nhận diện hình vẽ thông minh.
- Nhận diện chữ viết.
- Tùy chỉnh gesture.
- Tùy chỉnh hành động.
- Hỗ trợ voice command.
- Tối ưu hiệu năng.
- Lưu và quản lý bản vẽ.
- Giao diện cấu hình nâng cao.

---

# 11. DEFINITION OF DONE

Một Phase chỉ được coi là hoàn thành khi:

1. Các chức năng thuộc phạm vi Phase đã được triển khai.
2. Code tuân theo thiết kế đã thống nhất.
3. Các module hoạt động độc lập.
4. Các test cần thiết đã chạy thành công.
5. Không còn lỗi nghiêm trọng chưa xử lý.
6. Các tiêu chí nghiệm thu của Phase được đáp ứng.
7. Tài liệu được cập nhật nếu có thay đổi thiết kế.

**Project Completion:** AirControl AI được coi là hoàn thành MVP khi Phase 1 đến Phase 5 đáp ứng các tiêu chí nghiệm thu. Phase 6 là giai đoạn mở rộng AI, không phải điều kiện bắt buộc để hoàn thành MVP.# PROJECT SPECIFICATION

# AIRCONTROL AI

**Document Version:** 1.1  
**Project Name:** AirControl AI  
**Programming Language:** Python 3.11  
**Platform:** Windows Desktop  
**Project Type:** Computer Vision – Hand Gesture Recognition – Desktop Automation  
**Document Status:** Development Specification

---

# 1. GIỚI THIỆU DỰ ÁN

## 1.1. Tổng quan

AirControl AI là ứng dụng desktop sử dụng camera và công nghệ Computer Vision để nhận diện bàn tay, phân tích cử chỉ và chuyển đổi chúng thành các hành động tương ứng trên máy tính.

Người dùng có thể tương tác với máy tính thông qua chuyển động bàn tay mà không cần trực tiếp sử dụng chuột hoặc bàn phím trong một số thao tác.

Ứng dụng cung cấp hai nhóm chức năng chính:

- **Virtual Drawing:** Vẽ, viết và thao tác trên bảng vẽ ảo bằng cử chỉ tay.
- **Computer Control:** Điều khiển chuột và một số thao tác máy tính bằng cử chỉ tay.

Hệ thống xử lý hình ảnh trực tiếp trên máy tính, không yêu cầu tải dữ liệu camera lên máy chủ.

## 1.2. Mục tiêu

- Nhận diện bàn tay thông qua webcam.
- Xác định 21 điểm landmark trên bàn tay.
- Nhận diện các cử chỉ cơ bản.
- Chuyển đổi cử chỉ thành hành động tương ứng.
- Hỗ trợ vẽ và viết trên bảng vẽ ảo.
- Hỗ trợ điều khiển con trỏ chuột.
- Hiển thị giao diện camera và lớp phủ trên desktop.
- Xây dựng kiến trúc module độc lập, dễ mở rộng và kiểm thử.

## 1.3. Phạm vi dự án

### In Scope

1. Camera Management.
2. Hand Tracking.
3. Gesture Recognition.
4. Gesture-based Action Control.
5. Virtual Canvas.
6. Desktop Overlay.
7. Mouse Control.
8. Basic AI Enhancement.

### Out of Scope – phiên bản đầu

- Nhận diện nhiều người dùng đồng thời.
- Nhận diện toàn bộ ngôn ngữ ký hiệu.
- Điều khiển máy tính từ xa.
- Trợ lý AI kết nối LLM trên cloud.
- Điều khiển toàn bộ hệ điều hành bằng giọng nói.
- Huấn luyện mô hình AI riêng từ đầu.

## 1.4. Đối tượng sử dụng

Người dùng máy tính cá nhân có webcam, muốn tương tác với máy tính bằng cử chỉ tay.

---

# 2. SOFTWARE REQUIREMENTS SPECIFICATION (SRS)

## 2.1. Functional Requirements

| ID    | Chức năng           | Mô tả                                     | Mức độ |
| ----- | ------------------- | ----------------------------------------- | ------ |
| FR-01 | Camera Management   | Khởi tạo, đọc và giải phóng webcam        | Must   |
| FR-02 | Hand Detection      | Phát hiện bàn tay trong hình ảnh          | Must   |
| FR-03 | Landmark Detection  | Trích xuất 21 điểm trên bàn tay           | Must   |
| FR-04 | Gesture Recognition | Nhận diện cử chỉ tay cơ bản               | Must   |
| FR-05 | Gesture Stability   | Giảm nhận diện nhầm và kích hoạt liên tục | Must   |
| FR-06 | Virtual Canvas      | Vẽ và viết bằng cử chỉ tay                | Must   |
| FR-07 | Canvas Operations   | Đổi màu, kích thước bút, xóa và lưu ảnh   | Must   |
| FR-08 | Desktop Overlay     | Hiển thị lớp phủ trên desktop             | Should |
| FR-09 | Mouse Control       | Di chuyển và thao tác chuột bằng tay      | Should |
| FR-10 | Scroll Control      | Cuộn trang bằng cử chỉ                    | Should |
| FR-11 | Safety Control      | Bật/tắt chế độ điều khiển máy tính        | Must   |
| FR-12 | AI Enhancement      | Nhận diện hình dạng và hỗ trợ OCR         | Could  |

## 2.2. Mô tả chức năng

### FR-01 – Camera Management

- Mở webcam mặc định.
- Cho phép cấu hình độ phân giải.
- Đọc hình ảnh theo từng frame.
- Kiểm tra trạng thái camera.
- Giải phóng tài nguyên khi ứng dụng đóng.

### FR-02 và FR-03 – Hand Tracking

- Nhận diện tối đa một bàn tay trong phiên bản MVP.
- Phát hiện 21 landmarks.
- Trả về tọa độ x, y, z của từng landmark.
- Hiển thị các điểm và đường nối trên hình ảnh camera.
- Trả về kết quả rỗng nếu không phát hiện bàn tay.

### FR-04 – Gesture Recognition

Các cử chỉ cơ bản:

| Gesture     | Mô tả                     | Mục đích                           |
| ----------- | ------------------------- | ---------------------------------- |
| INDEX_UP    | Chỉ ngón trỏ              | Di chuyển con trỏ hoặc chuẩn bị vẽ |
| PINCH       | Chụm ngón cái và ngón trỏ | Chọn hoặc nhấn                     |
| FIST        | Nắm bàn tay               | Dừng thao tác hoặc xóa theo chế độ |
| OPEN_PALM   | Xòe bàn tay               | Dừng hoặc chuyển chế độ            |
| TWO_FINGERS | Giơ hai ngón tay          | Cuộn hoặc chọn công cụ             |

Việc ánh xạ cử chỉ sang hành động phải được quản lý bởi ActionController, không đặt trực tiếp trong HandDetector.

### FR-05 – Gesture Stability

- Kiểm tra cử chỉ qua nhiều frame.
- Sử dụng ngưỡng thời gian hoặc số frame ổn định.
- Có cơ chế cooldown giữa các lần kích hoạt.
- Tránh một cử chỉ ngắn gây ra nhiều hành động liên tiếp.

### FR-06 và FR-07 – Virtual Canvas

- Vẽ nét tự do.
- Viết chữ bằng tay.
- Vẽ đường thẳng.
- Vẽ hình tròn.
- Vẽ hình trái tim.
- Thay đổi màu bút.
- Thay đổi kích thước bút.
- Xóa nội dung.
- Lưu bản vẽ thành ảnh.

Trong MVP, chữ viết được lưu dưới dạng nét vẽ. Nhận diện chữ viết bằng OCR là chức năng mở rộng.

### FR-08 – Desktop Overlay

- Hiển thị lớp phủ trên màn hình.
- Hỗ trợ nền trong suốt.
- Có thể hiển thị con trỏ hoặc bảng vẽ ảo.
- Không làm mất khả năng thao tác với các ứng dụng khác.
- Có thể ẩn hoặc đóng overlay.

### FR-09 và FR-10 – Computer Control

- Di chuyển chuột theo vị trí ngón trỏ.
- Nhấn chuột bằng cử chỉ PINCH.
- Giữ và thả chuột theo trạng thái cử chỉ.
- Cuộn trang bằng cử chỉ được cấu hình.
- Có cơ chế giới hạn và làm mượt chuyển động.

### FR-11 – Safety Control

- Computer Control mặc định ở trạng thái tắt khi khởi động.
- Người dùng phải chủ động bật chế độ điều khiển.
- Có thao tác dừng khẩn cấp.
- Khi mất tracking, hệ thống phải giải phóng trạng thái giữ chuột.
- Không tự động thực hiện thao tác nguy hiểm khi nhận diện không chắc chắn.

### FR-12 – AI Enhancement

Các tính năng dự kiến:

- Nhận diện hình học để chuyển nét vẽ thành hình cơ bản.
- OCR để nhận diện chữ viết.
- Mở rộng tập cử chỉ.
- Hỗ trợ câu lệnh bằng giọng nói.

## 2.3. Non-Functional Requirements

| ID     | Yêu cầu         | Mô tả                                               |
| ------ | --------------- | --------------------------------------------------- |
| NFR-01 | Performance     | Mục tiêu 20–30 FPS trên cấu hình phù hợp            |
| NFR-02 | Reliability     | Xử lý được tình trạng mất camera hoặc mất tracking  |
| NFR-03 | Maintainability | Tổ chức code theo module độc lập                    |
| NFR-04 | Extensibility   | Có thể bổ sung gesture và action mới                |
| NFR-05 | Privacy         | Xử lý camera local, không upload mặc định           |
| NFR-06 | Usability       | Giao diện dễ hiểu, thao tác rõ ràng                 |
| NFR-07 | Resource Usage  | Ưu tiên chạy CPU, tối ưu cho máy cấu hình phổ thông |

## 2.4. Acceptance Criteria

| ID    | Tiêu chí nghiệm thu                                           |
| ----- | ------------------------------------------------------------- |
| AC-01 | Ứng dụng mở được webcam                                       |
| AC-02 | Hiển thị hình ảnh camera theo thời gian thực                  |
| AC-03 | Phát hiện được bàn tay                                        |
| AC-04 | Hiển thị được 21 landmarks                                    |
| AC-05 | Nhận diện được các cử chỉ cơ bản                              |
| AC-06 | Không kích hoạt hành động liên tục do nhận diện không ổn định |
| AC-07 | Vẽ được nét tự do trên canvas                                 |
| AC-08 | Lưu được bản vẽ thành ảnh                                     |
| AC-09 | Bật/tắt được desktop overlay                                  |
| AC-10 | Điều khiển chuột khi Computer Control được bật                |
| AC-11 | Có thể dừng điều khiển an toàn                                |
| AC-12 | Giải phóng camera và tài nguyên khi đóng ứng dụng             |

---

# 3. SYSTEM DESIGN (SD)

## 3.1. Công nghệ sử dụng

| Thành phần           | Công nghệ                | Mục đích                     |
| -------------------- | ------------------------ | ---------------------------- |
| Programming Language | Python 3.11              | Ngôn ngữ chính               |
| Computer Vision      | OpenCV Contrib 4.11.0.86 | Xử lý hình ảnh               |
| Hand Tracking        | MediaPipe 0.10.21        | Phát hiện landmarks          |
| Numerical Processing | NumPy 1.26.4             | Xử lý dữ liệu tọa độ         |
| Desktop GUI          | PySide6                  | Giao diện desktop và overlay |
| Mouse Automation     | PyAutoGUI                | Điều khiển chuột             |
| Testing              | pytest                   | Kiểm thử                     |
| Version Control      | Git                      | Quản lý mã nguồn             |

**Nguyên tắc:** Sử dụng MediaPipe pretrained model để phát hiện bàn tay, không tự huấn luyện mô hình ở giai đoạn đầu.

## 3.2. System Architecture

Hệ thống được chia thành các tầng:

1. **Input Layer:** Nhận hình ảnh từ webcam.
2. **Vision Layer:** Xử lý hình ảnh và nhận diện landmarks.
3. **Recognition Layer:** Phân loại cử chỉ.
4. **Application Layer:** Xử lý nghiệp vụ vẽ và điều khiển.
5. **Presentation Layer:** Hiển thị giao diện và overlay.
6. **System Integration Layer:** Giao tiếp với hệ điều hành.

### Architecture Diagram

```mermaid
flowchart TD
    A[Webcam] --> B[CameraManager]
    B --> C[HandDetector]
    C --> D[Landmark Data]
    D --> E[GestureRecognizer]
    E --> F[GestureStabilizer]
    F --> G[ActionController]

    G --> H[CanvasController]
    G --> I[ComputerController]

    H --> J[VirtualCanvas]
    J --> K[MainWindow / Overlay]

    I --> L[PyAutoGUI]
    K --> M[Desktop UI]
```

## 3.3. Project Structure

```text
AirControl-AI/
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── camera/
│   │   ├── __init__.py
│   │   └── camera_manager.py
│   │
│   ├── hand_tracking/
│   │   ├── __init__.py
│   │   └── hand_detector.py
│   │
│   ├── gesture/
│   │   ├── __init__.py
│   │   ├── gesture_recognizer.py
│   │   └── gesture_stabilizer.py
│   │
│   ├── controller/
│   │   ├── __init__.py
│   │   ├── action_controller.py
│   │   └── computer_controller.py
│   │
│   ├── canvas/
│   │   ├── __init__.py
│   │   ├── virtual_canvas.py
│   │   └── canvas_controller.py
│   │
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── main_window.py
│   │   └── overlay.py
│   │
│   └── utils/
│       ├── __init__.py
│       └── config.py
│
├── assets/
│   ├── icons/
│   └── models/
│
├── tests/
│   ├── test_camera.py
│   ├── test_hand_tracking.py
│   ├── test_gesture.py
│   └── test_canvas.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

Cấu trúc có thể được mở rộng khi triển khai. Không tạo tất cả file ngay từ đầu; chỉ tạo file khi Phase tương ứng bắt đầu.

## 3.4. Nguyên tắc phân chia trách nhiệm

| Module             | Trách nhiệm                     |
| ------------------ | ------------------------------- |
| CameraManager      | Quản lý webcam và frame         |
| HandDetector       | Phát hiện bàn tay và landmarks  |
| GestureRecognizer  | Phân loại cử chỉ                |
| GestureStabilizer  | Kiểm tra độ ổn định             |
| ActionController   | Điều phối hành động             |
| VirtualCanvas      | Quản lý nội dung bản vẽ         |
| CanvasController   | Chuyển cử chỉ thành thao tác vẽ |
| ComputerController | Thực thi thao tác chuột         |
| MainWindow         | Giao diện chính                 |
| Overlay            | Hiển thị lớp phủ desktop        |
| Config             | Quản lý cấu hình                |

Không module nào được tự ý thực hiện nghiệp vụ thuộc trách nhiệm của module khác.

---

# 4. DETAILED DESIGN (DD)

DD mô tả thiết kế chi tiết trước khi triển khai code. Các class, method và dữ liệu dưới đây là thiết kế mục tiêu; tên hoặc chữ ký có thể được điều chỉnh khi kiểm chứng thư viện, nhưng phải cập nhật tài liệu nếu có thay đổi kiến trúc.

## 4.1. Data Design

### 4.1.1. Hand Landmark

Mỗi bàn tay có 21 landmarks.

Mỗi landmark chứa:

| Field | Kiểu dữ liệu | Ý nghĩa          |
| ----- | ------------ | ---------------- |
| id    | int          | Số thứ tự điểm   |
| x     | float        | Tọa độ ngang     |
| y     | float        | Tọa độ dọc       |
| z     | float        | Độ sâu tương đối |

Quy ước:

- Tọa độ x và y được chuẩn hóa trong khoảng 0–1.
- Tọa độ pixel được tính theo kích thước frame khi cần hiển thị.
- z là tọa độ độ sâu tương đối do mô hình cung cấp.

### 4.1.2. Gesture Data

Một kết quả nhận diện cử chỉ cần có:

| Field        | Kiểu dữ liệu | Ý nghĩa                       |
| ------------ | ------------ | ----------------------------- |
| gesture_name | string       | Tên cử chỉ                    |
| confidence   | float        | Độ tin cậy nếu nguồn cung cấp |
| timestamp    | float        | Thời điểm nhận diện           |
| is_stable    | bool         | Cử chỉ đã ổn định hay chưa    |

Nếu thuật toán hình học không cung cấp confidence theo xác suất, không được tự coi một giá trị khoảng cách là xác suất. Có thể sử dụng trạng thái hợp lệ hoặc điểm đánh giá nội bộ riêng.

### 4.1.3. Canvas Data

Một nét vẽ có thể chứa:

| Field     | Kiểu dữ liệu | Ý nghĩa          |
| --------- | ------------ | ---------------- |
| points    | list         | Danh sách tọa độ |
| color     | string       | Màu nét          |
| thickness | int          | Độ dày nét       |
| tool      | string       | Công cụ vẽ       |
| timestamp | float        | Thời điểm tạo    |

Canvas quản lý danh sách các nét vẽ và trạng thái công cụ hiện tại.

## 4.2. Module Design – Camera

**File:** `src/camera/camera_manager.py`

**Class:** `CameraManager`

### Trách nhiệm

- Mở webcam.
- Đọc frame.
- Cấu hình độ phân giải.
- Kiểm tra trạng thái camera.
- Giải phóng tài nguyên.

### Methods

| Method         | Input                       | Output          | Mô tả             |
| -------------- | --------------------------- | --------------- | ----------------- |
| `__init__()`   | camera_index, width, height | None            | Khởi tạo cấu hình |
| `open()`       | None                        | bool            | Mở camera         |
| `read_frame()` | None                        | frame hoặc None | Đọc frame         |
| `is_opened()`  | None                        | bool            | Kiểm tra camera   |
| `release()`    | None                        | None            | Giải phóng camera |

### Processing Flow

```text
Application Start
      |
      v
Create CameraManager
      |
      v
Open Camera
      |
      +---- Failed ----> Raise/Report Camera Error
      |
      v
Read Frame
      |
      +---- Failed ----> Return None / Handle Failure
      |
      v
Return Frame
      |
      v
Release Camera on Shutdown
```

### Error Handling

- Không mở được webcam: thông báo lỗi.
- Không đọc được frame: không truyền dữ liệu lỗi sang module tiếp theo.
- Camera bị ngắt: dừng hoặc thử khởi tạo lại theo chính sách được cấu hình.
- Khi đóng ứng dụng: luôn giải phóng tài nguyên.

## 4.3. Module Design – Hand Tracking

**File:** `src/hand_tracking/hand_detector.py`

**Class:** `HandDetector`

### Trách nhiệm

- Nhận frame từ CameraManager.
- Chuyển đổi định dạng hình ảnh phù hợp với MediaPipe.
- Phát hiện bàn tay.
- Trích xuất 21 landmarks.
- Vẽ landmarks phục vụ debug khi cần.

### Methods

| Method             | Input            | Output           | Mô tả              |
| ------------------ | ---------------- | ---------------- | ------------------ |
| `__init__()`       | detection_config | None             | Khởi tạo MediaPipe |
| `detect()`         | frame            | detection result | Phát hiện bàn tay  |
| `get_landmarks()`  | detection result | list hoặc None   | Lấy landmarks      |
| `draw_landmarks()` | frame, landmarks | frame            | Vẽ điểm và kết nối |
| `close()`          | None             | None             | Đóng detector      |

### Quy tắc xử lý

- Input là frame BGR từ OpenCV.
- Chuyển BGR sang RGB trước khi xử lý bằng MediaPipe.
- Không phát hiện bàn tay: trả về kết quả rỗng.
- Có bàn tay: trích xuất 21 điểm.
- Không thực hiện phân loại cử chỉ tại module này.

## 4.4. Module Design – Gesture Recognition

**File:** `src/gesture/gesture_recognizer.py`

**Class:** `GestureRecognizer`

### Trách nhiệm

Phân tích vị trí tương đối của các landmarks để xác định cử chỉ.

### Methods

| Method                 | Input                | Output         | Mô tả                  |
| ---------------------- | -------------------- | -------------- | ---------------------- |
| `__init__()`           | config               | None           | Khởi tạo ngưỡng        |
| `recognize()`          | landmarks            | gesture result | Nhận diện cử chỉ       |
| `is_finger_extended()` | landmarks, finger_id | bool           | Kiểm tra ngón tay duỗi |
| `calculate_distance()` | point_a, point_b     | float          | Tính khoảng cách       |
| `recognize_pinch()`    | landmarks            | bool           | Kiểm tra pinch         |
| `recognize_fist()`     | landmarks            | bool           | Kiểm tra nắm tay       |

### Nguyên tắc nhận diện

- Sử dụng tọa độ tương đối giữa các landmarks.
- Không phụ thuộc hoàn toàn vào tọa độ pixel tuyệt đối.
- Có xét sự khác biệt giữa các kích thước bàn tay và khoảng cách camera.
- Sử dụng ngưỡng có thể cấu hình.
- Tránh nhận diện đồng thời nhiều cử chỉ mâu thuẫn.

## 4.5. Module Design – Gesture Stability

**File:** `src/gesture/gesture_stabilizer.py`

**Class:** `GestureStabilizer`

### Trách nhiệm

Xác nhận một cử chỉ đã ổn định trước khi cho phép thực hiện hành động.

### Methods

| Method          | Input              | Output         | Mô tả               |
| --------------- | ------------------ | -------------- | ------------------- |
| `__init__()`    | config             | None           | Khởi tạo bộ lọc     |
| `update()`      | gesture, timestamp | stable gesture | Cập nhật trạng thái |
| `reset()`       | None               | None           | Xóa lịch sử         |
| `is_cooldown()` | timestamp          | bool           | Kiểm tra cooldown   |

### Quy tắc

- Duy trì lịch sử cử chỉ trong một cửa sổ frame.
- Cử chỉ phải đạt điều kiện ổn định.
- Một hành động chỉ được kích hoạt một lần trong khoảng cooldown.
- Khi mất bàn tay, trạng thái ổn định phải được reset phù hợp.

## 4.6. Module Design – Action Controller

**File:** `src/controller/action_controller.py`

**Class:** `ActionController`

### Trách nhiệm

Nhận cử chỉ đã ổn định và quyết định hành động tương ứng.

### Methods

| Method               | Input         | Output | Mô tả               |
| -------------------- | ------------- | ------ | ------------------- |
| `__init__()`         | controllers   | None   | Nhận các controller |
| `process_gesture()`  | gesture, mode | None   | Điều phối hành động |
| `set_mode()`         | mode          | None   | Thay đổi chế độ     |
| `stop_all_actions()` | None          | None   | Dừng hành động      |

### Nguyên tắc

ActionController không trực tiếp xử lý tọa độ webcam hoặc gọi API hệ điều hành tùy tiện.

Nó chỉ điều phối:

- CanvasController khi ở chế độ vẽ.
- ComputerController khi ở chế độ điều khiển máy tính.

## 4.7. Module Design – Virtual Canvas

**File:** `src/canvas/virtual_canvas.py`

**Class:** `VirtualCanvas`

### Trách nhiệm

Quản lý dữ liệu bản vẽ và thao tác trên canvas.

### Methods

| Method            | Input         | Output | Mô tả               |
| ----------------- | ------------- | ------ | ------------------- |
| `__init__()`      | width, height | None   | Khởi tạo canvas     |
| `start_stroke()`  | point         | None   | Bắt đầu nét         |
| `add_point()`     | point         | None   | Thêm tọa độ         |
| `end_stroke()`    | None          | None   | Kết thúc nét        |
| `clear()`         | None          | None   | Xóa canvas          |
| `set_color()`     | color         | None   | Đổi màu             |
| `set_thickness()` | thickness     | None   | Đổi độ dày          |
| `render()`        | None          | image  | Tạo hình ảnh canvas |
| `save()`          | file_path     | bool   | Lưu bản vẽ          |

### Quy tắc

- Tách dữ liệu nét vẽ khỏi giao diện.
- Không lưu trực tiếp tọa độ camera vào canvas nếu chưa chuyển đổi hệ tọa độ.
- Có thể mở rộng undo/redo ở phiên bản sau.

## 4.8. Module Design – Canvas Controller

**File:** `src/canvas/canvas_controller.py`

**Class:** `CanvasController`

### Trách nhiệm

Chuyển đổi cử chỉ tay thành thao tác trên VirtualCanvas.

### Methods

| Method              | Input              | Output       | Mô tả            |
| ------------------- | ------------------ | ------------ | ---------------- |
| `__init__()`        | canvas             | None         | Khởi tạo         |
| `process_gesture()` | gesture, landmarks | None         | Xử lý cử chỉ     |
| `map_position()`    | normalized point   | canvas point | Chuyển hệ tọa độ |
| `start_drawing()`   | point              | None         | Bắt đầu vẽ       |
| `stop_drawing()`    | None               | None         | Dừng vẽ          |

### Quy tắc

- Chỉ vẽ khi cử chỉ được xác nhận.
- Khi mất tracking phải kết thúc nét hiện tại.
- Làm mượt tọa độ để hạn chế nét rung.
- Không để thao tác vẽ ảnh hưởng tới ComputerController.

## 4.9. Module Design – Computer Controller

**File:** `src/controller/computer_controller.py`

**Class:** `ComputerController`

### Trách nhiệm

Thực hiện các thao tác điều khiển máy tính.

### Methods

| Method             | Input     | Output | Mô tả           |
| ------------------ | --------- | ------ | --------------- |
| `__init__()`       | config    | None   | Khởi tạo        |
| `enable()`         | None      | None   | Bật điều khiển  |
| `disable()`        | None      | None   | Tắt điều khiển  |
| `move_mouse()`     | x, y      | None   | Di chuyển chuột |
| `mouse_down()`     | None      | None   | Nhấn giữ        |
| `mouse_up()`       | None      | None   | Thả chuột       |
| `scroll()`         | direction | None   | Cuộn            |
| `emergency_stop()` | None      | None   | Dừng khẩn cấp   |

### Quy tắc an toàn

- Mặc định disable.
- Không nhận lệnh khi chưa enable.
- Kiểm tra tọa độ trước khi di chuyển.
- Khi mất tracking phải thả chuột nếu đang giữ.
- Khi disable phải giải phóng mọi trạng thái giữ chuột.
- Có cooldown cho click và scroll.
- Không thực thi hành động nếu dữ liệu đầu vào không hợp lệ.

## 4.10. Module Design – Main Window và Overlay

**Files:**

- `src/ui/main_window.py`
- `src/ui/overlay.py`

### MainWindow

Trách nhiệm:

- Hiển thị giao diện chính.
- Hiển thị camera.
- Hiển thị trạng thái tracking.
- Bật/tắt chế độ vẽ.
- Bật/tắt Computer Control.
- Hiển thị thông báo lỗi.

### Overlay

Trách nhiệm:

- Tạo cửa sổ trong suốt.
- Hiển thị canvas hoặc con trỏ ảo.
- Hỗ trợ chế độ luôn nổi nếu cần.
- Cho phép ẩn hoặc đóng.

Giao diện không trực tiếp thực hiện xử lý nhận diện. Các nghiệp vụ phải được chuyển tới controller tương ứng.

## 4.11. Application Processing Flow

### Luồng tổng thể

```text
Application Start
       |
       v
Initialize Configuration
       |
       v
Initialize Camera
       |
       v
Initialize Hand Detector
       |
       v
Read Camera Frame
       |
       v
Detect Hand
       |
       +---- No Hand ----> Reset Tracking State
       |                         |
       |                         v
       |                    Next Frame
       |
       v
Extract 21 Landmarks
       |
       v
Recognize Gesture
       |
       v
Check Gesture Stability
       |
       v
Action Controller
       |
       +---- Drawing Mode ----> Canvas Controller
       |
       +---- Control Mode ----> Computer Controller
       |
       v
Update UI / Overlay
       |
       v
Next Frame
```

### Luồng kết thúc

```text
User Closes Application
       |
       v
Stop Active Actions
       |
       v
Release Mouse State
       |
       v
Close Hand Detector
       |
       v
Release Camera
       |
       v
Close UI
       |
       v
Application Exit
```

## 4.12. Interface Design – Giao tiếp giữa module

| Module nguồn      | Module nhận         | Dữ liệu truyền                  |
| ----------------- | ------------------- | ------------------------------- |
| CameraManager     | HandDetector        | Frame                           |
| HandDetector      | GestureRecognizer   | Landmarks                       |
| GestureRecognizer | GestureStabilizer   | Gesture result                  |
| GestureStabilizer | ActionController    | Stable gesture                  |
| ActionController  | CanvasController    | Gesture, landmarks              |
| ActionController  | ComputerController  | Gesture, landmarks              |
| CanvasController  | VirtualCanvas       | Canvas coordinates, tool action |
| MainWindow        | Controllers         | User commands                   |
| Overlay           | MainWindow / Canvas | Image hoặc trạng thái hiển thị  |

**Nguyên tắc:** Module chỉ giao tiếp thông qua interface đã xác định, tránh phụ thuộc chéo và import vòng.

## 4.13. Error Handling Design

| Tình huống              | Cách xử lý                                   |
| ----------------------- | -------------------------------------------- |
| Camera không mở được    | Thông báo lỗi và không tiếp tục xử lý frame  |
| Camera mất kết nối      | Dừng xử lý, giải phóng trạng thái điều khiển |
| Không phát hiện bàn tay | Bỏ qua frame và reset trạng thái cần thiết   |
| Landmarks không hợp lệ  | Không phân loại cử chỉ                       |
| Cử chỉ không rõ ràng    | Không thực hiện hành động                    |
| Lỗi khi lưu ảnh         | Thông báo và giữ dữ liệu canvas              |
| Lỗi điều khiển chuột    | Dừng Computer Control và thả chuột           |
| Lỗi giao diện           | Thông báo, đóng tài nguyên an toàn           |

## 4.14. Security & Safety Design

- Camera chỉ được truy cập khi ứng dụng hoạt động.
- Không ghi hình hoặc tải hình ảnh lên cloud mặc định.
- Computer Control phải có trạng thái bật/tắt riêng.
- Không cho phép controller điều khiển hệ thống khi chưa được kích hoạt.
- Khi ứng dụng gặp lỗi phải ưu tiên giải phóng chuột và camera.
- Có thể bổ sung phím tắt dừng khẩn cấp.
- Không thực hiện hành động dựa trên một frame nhận diện đơn lẻ.

---

# 5. DEVELOPMENT PLAN

Dự án được chia thành 6 Phase.

## Phase 1 – Camera & Hand Tracking

**Mục tiêu:** Mở webcam và nhận diện bàn tay.

Công việc:

1. Kiểm tra môi trường Python.
2. Xây dựng CameraManager.
3. Xây dựng HandDetector.
4. Hiển thị hình ảnh webcam.
5. Hiển thị 21 landmarks.
6. Kiểm tra trường hợp không phát hiện bàn tay.

**Deliverables:**

- Camera hoạt động.
- Hand tracking hoạt động.
- Có kết quả landmarks.

**Acceptance Criteria:**

- Mở được camera.
- Hình ảnh hiển thị liên tục.
- Nhận diện được bàn tay.
- Hiển thị đúng 21 landmarks.
- Đóng ứng dụng giải phóng camera.

## Phase 2 – Gesture Recognition

**Mục tiêu:** Nhận diện cử chỉ tay.

Công việc:

1. Xây dựng GestureRecognizer.
2. Tính khoảng cách giữa landmarks.
3. Xác định ngón tay duỗi hoặc gập.
4. Nhận diện các cử chỉ cơ bản.
5. Xây dựng GestureStabilizer.
6. Kiểm thử độ ổn định.

**Deliverables:**

- Nhận diện được các gesture cơ bản.
- Có cơ chế chống kích hoạt nhầm.

## Phase 3 – Virtual Canvas

**Mục tiêu:** Vẽ và viết bằng cử chỉ tay.

Công việc:

1. Xây dựng VirtualCanvas.
2. Xây dựng CanvasController.
3. Chuyển tọa độ landmarks sang canvas.
4. Vẽ nét tự do.
5. Thay đổi màu và kích thước bút.
6. Xóa và lưu bản vẽ.

**Deliverables:**

- Canvas hoạt động.
- Vẽ được bằng tay.
- Lưu được ảnh.

## Phase 4 – Desktop Overlay

**Mục tiêu:** Hiển thị canvas và thông tin tracking trên desktop.

Công việc:

1. Xây dựng MainWindow.
2. Xây dựng Overlay.
3. Tạo cửa sổ trong suốt.
4. Tích hợp VirtualCanvas.
5. Kiểm tra tương tác với ứng dụng khác.

**Deliverables:**

- Giao diện desktop.
- Overlay hoạt động.

## Phase 5 – Computer Control

**Mục tiêu:** Điều khiển chuột bằng cử chỉ.

Công việc:

1. Xây dựng ComputerController.
2. Ánh xạ tọa độ bàn tay sang màn hình.
3. Di chuyển chuột.
4. Click và giữ/thả chuột.
5. Cuộn trang.
6. Bổ sung Safety Control.
7. Kiểm thử các tình huống mất tracking.

**Deliverables:**

- Điều khiển chuột.
- Có cơ chế bật/tắt an toàn.

## Phase 6 – AI Enhancement

**Mục tiêu:** Mở rộng khả năng nhận diện và tương tác.

Công việc:

1. Nhận diện hình học.
2. OCR chữ viết.
3. Mở rộng gesture.
4. Tối ưu độ ổn định.
5. Nghiên cứu nhận diện giọng nói.

**Deliverables:**

- Các tính năng AI mở rộng được tích hợp theo mức độ ưu tiên.

---

# 6. TESTING STRATEGY

## 6.1. Unit Testing

Kiểm thử từng module độc lập:

- CameraManager.
- HandDetector.
- GestureRecognizer.
- GestureStabilizer.
- VirtualCanvas.
- CanvasController.
- ComputerController.

Các module phụ thuộc thiết bị thật cần được tách interface hoặc mock để có thể kiểm thử logic mà không cần webcam.

## 6.2. Integration Testing

Kiểm thử sự phối hợp giữa các module:

- CameraManager → HandDetector.
- HandDetector → GestureRecognizer.
- GestureRecognizer → GestureStabilizer.
- GestureStabilizer → ActionController.
- ActionController → CanvasController.
- ActionController → ComputerController.

## 6.3. System Testing

Kiểm thử toàn bộ ứng dụng:

- Khởi động và đóng ứng dụng.
- Nhận diện cử chỉ trong điều kiện ánh sáng khác nhau.
- Kiểm tra độ trễ và FPS.
- Kiểm tra khi bàn tay rời khỏi camera.
- Kiểm tra bật/tắt điều khiển máy tính.
- Kiểm tra lỗi camera và lỗi lưu ảnh.

## 6.4. Safety Testing

- Computer Control mặc định tắt.
- Không di chuyển chuột khi chế độ điều khiển tắt.
- Không giữ chuột sau khi mất tracking.
- Không thực hiện click liên tục do một cử chỉ kéo dài.
- Dừng được toàn bộ hành động khi kích hoạt emergency stop.

---

# 7. IMPLEMENTATION RULES

## 7.1. Quy tắc phát triển

1. Không triển khai toàn bộ hệ thống cùng lúc.
2. Mỗi Phase phải có mục tiêu và tiêu chí nghiệm thu.
3. Hoàn thiện DD cho Phase trước khi code Phase đó.
4. Mỗi module chỉ đảm nhiệm một nhóm trách nhiệm rõ ràng.
5. Không viết nghiệp vụ trong giao diện.
6. Không gọi trực tiếp API hệ điều hành từ GestureRecognizer.
7. Không để một module phụ thuộc vào quá nhiều module khác.
8. Xử lý tài nguyên bằng cơ chế cleanup rõ ràng.
9. Viết test cho logic quan trọng.
10. Cập nhật tài liệu khi thay đổi thiết kế.

## 7.2. Quy trình triển khai một module

Mỗi module phải tuân thủ:

1. Xác định mục tiêu.
2. Đọc DD liên quan.
3. Xác định input và output.
4. Xác định class và methods.
5. Giải thích thuật toán.
6. Viết code.
7. Kiểm thử độc lập.
8. Tích hợp với module liên quan.
9. Review và cập nhật tài liệu.

## 7.3. Quy tắc quản lý code

- Sử dụng virtual environment `.venv`.
- Khóa phiên bản thư viện trong requirements.txt.
- Không commit `.venv`.
- Không commit file cache.
- Sử dụng Git để quản lý phiên bản.
- Đặt tên class theo PascalCase.
- Đặt tên method và biến theo snake_case.
- Viết docstring cho class và method quan trọng.

---

# 8. ENVIRONMENT CONFIGURATION

## 8.1. Python

Python 3.11.3.

## 8.2. Dependencies

File `requirements.txt`:

```text
numpy==1.26.4
mediapipe==0.10.21
opencv-contrib-python==4.11.0.86
PySide6
PyAutoGUI
pytest
```

Các thư viện bổ sung phải được cài và kiểm tra tương thích trước khi đưa vào requirements.txt.

## 8.3. Git Ignore

```text
.venv/
__pycache__/
*.pyc
.env
.pytest_cache/
```

---

# 9. CURRENT PROJECT STATUS

**Current Phase:** Phase 1 – Camera & Hand Tracking

**Completed / In Progress:**

- Đã tạo thư mục dự án AirControl-AI.
- Đã cài Python 3.11.3.
- Đã tạo virtual environment `.venv`.
- Đã thực hiện cài đặt các thư viện nền tảng.
- Đang hoàn thiện việc kiểm tra tính tương thích môi trường.

**Next Tasks:**

1. Kiểm tra `pip check`.
2. Kiểm tra import OpenCV, MediaPipe và NumPy.
3. Kiểm tra MediaPipe API có sẵn.
4. Hoàn thiện DD chi tiết cho Phase 1.
5. Bắt đầu triển khai CameraManager.
6. Triển khai HandDetector.
7. Kiểm thử webcam và hand tracking.

---

# 10. FUTURE DEVELOPMENT

Sau khi hoàn thành MVP, có thể mở rộng:

- Nhận diện nhiều bàn tay.
- Nhận diện hình vẽ thông minh.
- Nhận diện chữ viết.
- Tùy chỉnh gesture.
- Tùy chỉnh hành động.
- Hỗ trợ voice command.
- Tối ưu hiệu năng.
- Lưu và quản lý bản vẽ.
- Giao diện cấu hình nâng cao.

---

# 11. DEFINITION OF DONE

Một Phase chỉ được coi là hoàn thành khi:

1. Các chức năng thuộc phạm vi Phase đã được triển khai.
2. Code tuân theo thiết kế đã thống nhất.
3. Các module hoạt động độc lập.
4. Các test cần thiết đã chạy thành công.
5. Không còn lỗi nghiêm trọng chưa xử lý.
6. Các tiêu chí nghiệm thu của Phase được đáp ứng.
7. Tài liệu được cập nhật nếu có thay đổi thiết kế.

**Project Completion:** AirControl AI được coi là hoàn thành MVP khi Phase 1 đến Phase 5 đáp ứng các tiêu chí nghiệm thu. Phase 6 là giai đoạn mở rộng AI, không phải điều kiện bắt buộc để hoàn thành MVP.
