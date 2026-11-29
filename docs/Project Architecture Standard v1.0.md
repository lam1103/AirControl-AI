# PROJECT ARCHITECTURE STANDARD

**Version:** 1.0  
**Status:** Approved Baseline  
**Architecture:** Modular Clean Architecture  
**Documentation Level:** Standard  
**Code Quality:** Professional  
**Primary Language:** Python  
**Purpose:** Standardize architecture, development, testing, documentation, and delivery across personal software projects.

---

# PART I. GENERAL PROJECT STANDARD

## 1. Mục tiêu

Project Architecture Standard (PAS) là bộ quy tắc chung để tổ chức và phát triển các dự án phần mềm.

Mục tiêu:

1. Giữ cấu trúc source code nhất quán giữa các dự án.
2. Giảm sự phụ thuộc không cần thiết giữa các module.
3. Giúp người phát triển hiểu lại dự án sau một thời gian dài.
4. Hỗ trợ kiểm thử, bảo trì và mở rộng.
5. Chuẩn hóa tài liệu kỹ thuật và quy trình Git.
6. Tạo ra các dự án có thể đóng gói, bàn giao và phân phối.

PAS không bắt buộc mọi dự án phải có cùng một cấu trúc thư mục. Mỗi dự án được phép điều chỉnh theo công nghệ và quy mô, nhưng phải giữ các nguyên tắc kiến trúc cốt lõi.

## 2. Nguyên tắc kiến trúc

### 2.1. Modular Architecture

Ứng dụng được chia thành các module theo chức năng hoặc miền nghiệp vụ.

Mỗi module phải:

- Có trách nhiệm rõ ràng.
- Hạn chế phụ thuộc vào module khác.
- Có giao diện giao tiếp được xác định.
- Có thể kiểm thử độc lập ở mức phù hợp.

Không tạo module chỉ để chia nhỏ file một cách hình thức.

### 2.2. Clean Architecture

Áp dụng nguyên tắc Dependency Rule:

**Các thành phần bên trong không được phụ thuộc trực tiếp vào chi tiết triển khai bên ngoài.**

Thứ tự phụ thuộc mong muốn:

- Domain không phụ thuộc Application, Infrastructure hoặc Presentation.
- Application được phụ thuộc Domain.
- Infrastructure triển khai các interface mà Domain hoặc Application định nghĩa.
- Presentation giao tiếp với Application thông qua các interface hoặc use case phù hợp.
- Main/Composition Root chịu trách nhiệm khởi tạo và kết nối các thành phần.

Không để Domain import trực tiếp framework, database driver, thiết bị hoặc thư viện AI.

### 2.3. Separation of Concerns

Mỗi thành phần chỉ xử lý một nhóm trách nhiệm.

Ví dụ:

- Nhận hình ảnh từ camera không đồng nghĩa với nhận diện bàn tay.
- Nhận diện cử chỉ không đồng nghĩa với thực thi hành động.
- Xử lý nghiệp vụ không đồng nghĩa với hiển thị giao diện.

### 2.4. KISS và YAGNI

- KISS: Ưu tiên giải pháp đơn giản, dễ hiểu.
- YAGNI: Không triển khai abstraction hoặc tính năng chưa có nhu cầu thực tế.
- Không tạo quá nhiều interface, factory, manager hoặc service nếu chưa có lý do rõ ràng.

### 2.5. Testability

Thiết kế để có thể kiểm thử mà không nhất thiết phải sử dụng thiết bị thật hoặc khởi chạy toàn bộ ứng dụng.

Ví dụ:

- Có thể kiểm thử nhận diện cử chỉ bằng dữ liệu landmarks giả lập.
- Có thể kiểm thử điều khiển chuột bằng mock.
- Có thể kiểm thử xử lý hình ảnh bằng frame mẫu.

## 3. Kiến trúc mặc định

Tên kiến trúc tiêu chuẩn:

**Modular Clean Architecture (Pragmatic)**

Bốn tầng chính:

| Layer          | Trách nhiệm                                               |
| -------------- | --------------------------------------------------------- |
| Domain         | Mô hình dữ liệu, quy tắc nghiệp vụ và abstraction cốt lõi |
| Application    | Use case, điều phối nghiệp vụ và DTO                      |
| Infrastructure | Kết nối thư viện, thiết bị, file, database và API         |
| Presentation   | UI, CLI, API hoặc các giao diện tương tác                 |

Thành phần hỗ trợ:

- Shared: Chỉ chứa thành phần dùng chung thực sự cần thiết.
- Bootstrap/Composition Root: Khởi tạo dependency và chạy ứng dụng.
- Tests: Kiểm thử theo từng tầng và luồng tích hợp.

Không bắt buộc dự án nhỏ phải triển khai đầy đủ mọi tầng. Tuy nhiên, ranh giới trách nhiệm phải được giữ rõ ràng.

---

# PART II. STANDARD PROJECT STRUCTURE

## 4. Cấu trúc thư mục mặc định cho Python

```text
project-name/
│
├── src/
│   └── project_name/
│       ├── __init__.py
│       ├── main.py
│       │
│       ├── domain/
│       │   ├── __init__.py
│       │   ├── models/
│       │   ├── interfaces/
│       │   ├── services/
│       │   └── exceptions/
│       │
│       ├── application/
│       │   ├── __init__.py
│       │   ├── use_cases/
│       │   ├── services/
│       │   └── dto/
│       │
│       ├── infrastructure/
│       │   ├── __init__.py
│       │   ├── adapters/
│       │   ├── external_services/
│       │   ├── storage/
│       │   └── config/
│       │
│       ├── presentation/
│       │   ├── __init__.py
│       │   ├── ui/
│       │   ├── views/
│       │   └── controllers/
│       │
│       └── shared/
│           ├── __init__.py
│           ├── constants.py
│           └── logging/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── e2e/
│
├── assets/
├── docs/
├── scripts/
├── .github/
│   └── workflows/
│
├── pyproject.toml
├── README.md
├── CHANGELOG.md
├── LICENSE
├── .gitignore
└── .env.example
```

Đây là cấu trúc tham chiếu, không phải danh sách thư mục bắt buộc phải tạo ngay.

## 5. Quy tắc tổ chức source code

### 5.1. Quy tắc đặt tên

| Thành phần     | Quy tắc          | Ví dụ                |
| -------------- | ---------------- | -------------------- |
| Package        | snake_case       | hand_tracking        |
| Module         | snake_case       | hand_detector.py     |
| Class          | PascalCase       | HandDetector         |
| Function       | snake_case       | detect_hand()        |
| Variable       | snake_case       | hand_landmarks       |
| Constant       | UPPER_SNAKE_CASE | MAX_HANDS            |
| Private member | Prefix `_`       | \_calculate_distance |

Tên phải mô tả đúng trách nhiệm. Tránh các tên chung chung như `Manager`, `Helper`, `Common` nếu không giải thích được phạm vi của chúng.

### 5.2. Quy tắc phân chia file

- Một file nên tập trung vào một trách nhiệm chính.
- Không giới hạn số dòng một cách máy móc.
- Khi một file có nhiều nhóm logic độc lập, xem xét tách module.
- Không tách file chỉ vì file hiện tại dài hơn một con số tùy ý.
- Tránh circular imports.
- Tránh import ngược giữa các tầng.

### 5.3. Quy tắc Dependency Injection

- Không khởi tạo tùy tiện các dependency bên trong nghiệp vụ cốt lõi.
- Truyền dependency qua constructor hoặc phương thức khởi tạo phù hợp.
- Khởi tạo dependency ở Composition Root.
- Dùng interface/protocol khi cần thay thế implementation hoặc mock trong kiểm thử.

Ví dụ:

```python
class ProcessFrameUseCase:
    def __init__(self, hand_detector):
        self._hand_detector = hand_detector
```

Không cần tạo interface cho mọi class. Chỉ tạo khi có ranh giới cần bảo vệ.

---

# PART III. DOCUMENTATION STANDARD

## 6. Bộ tài liệu tiêu chuẩn

Mỗi dự án cần có các tài liệu sau:

| Tài liệu            | Nội dung                                    | Mức độ                           |
| ------------------- | ------------------------------------------- | -------------------------------- |
| README.md           | Tổng quan, cài đặt, chạy ứng dụng           | Bắt buộc                         |
| PROJECT_OVERVIEW.md | Mục tiêu, công nghệ, kiến trúc, luồng chính | Bắt buộc                         |
| SRS.md              | Yêu cầu chức năng và phi chức năng          | Theo quy mô                      |
| SDD.md              | Thiết kế kiến trúc và các module            | Bắt buộc                         |
| DD.md               | Thiết kế chi tiết class, method, interface  | Khi cần                          |
| TEST_PLAN.md        | Chiến lược và phạm vi kiểm thử              | Bắt buộc                         |
| USER_GUIDE.md       | Hướng dẫn người sử dụng                     | Khi có UI hoặc sản phẩm bàn giao |
| CHANGELOG.md        | Lịch sử thay đổi theo phiên bản             | Bắt buộc                         |

### 6.1. README.md

Phải trả lời được:

1. Dự án là gì?
2. Giải quyết vấn đề gì?
3. Sử dụng công nghệ nào?
4. Cài đặt ra sao?
5. Chạy như thế nào?
6. Cấu trúc project ra sao?
7. Những chức năng nào đã hoàn thành?

### 6.2. PROJECT_OVERVIEW.md

Tài liệu tổng quan ngắn, dành cho người mới tiếp cận dự án.

Nội dung:

- Project purpose.
- Scope.
- Technology stack.
- Architecture overview.
- Main modules.
- Main application flow.
- Important design decisions.
- Current development status.

### 6.3. SDD.md

Mô tả:

- Architecture style.
- Architecture diagram.
- Layer responsibilities.
- Module responsibilities.
- Dependency rules.
- Data flow.
- External integrations.
- Error handling strategy.
- Security considerations.

### 6.4. DD.md

Mô tả chi tiết những thành phần quan trọng:

- Class responsibilities.
- Attributes.
- Methods.
- Method inputs and outputs.
- Interfaces and contracts.
- Processing algorithms.
- State transitions.
- Exception behavior.

Không cần viết DD cho mọi file nhỏ. Ưu tiên những thành phần chứa nghiệp vụ quan trọng hoặc có nhiều tương tác.

### 6.5. Quy tắc cập nhật tài liệu

- Thay đổi kiến trúc phải cập nhật SDD.
- Thay đổi API hoặc interface quan trọng phải cập nhật DD.
- Thay đổi chức năng phải cập nhật SRS hoặc tài liệu tính năng tương ứng.
- Thay đổi cách cài đặt hoặc chạy phải cập nhật README.
- Mỗi release phải có ghi chú thay đổi.

Tài liệu không được mô tả chức năng chưa tồn tại như thể đã hoàn thành.

---

# PART IV. PROFESSIONAL CODE QUALITY

## 7. Coding standards

### 7.1. Type hints

- Khuyến khích type hints cho function và method.
- Định nghĩa kiểu dữ liệu cho các interface quan trọng.
- Sử dụng dataclass hoặc kiểu dữ liệu phù hợp khi cần mô hình hóa dữ liệu.
- Không lạm dụng type phức tạp nếu làm code khó đọc.

Ví dụ:

```python
def calculate_distance(
    point_a: tuple[float, float],
    point_b: tuple[float, float]
) -> float:
    ...
```

### 7.2. Documentation strings

Các class, function và method quan trọng cần docstring mô tả:

- Mục đích.
- Input.
- Output.
- Exception có thể phát sinh.
- Side effects nếu có.

Không viết docstring chỉ để diễn giải lại tên hàm.

### 7.3. Error handling

- Không sử dụng `except Exception: pass`.
- Không che giấu lỗi bằng giá trị mặc định không hợp lý.
- Phân biệt lỗi nghiệp vụ, lỗi thiết bị và lỗi tích hợp.
- Cung cấp thông báo đủ rõ để xử lý.
- Dùng exception cụ thể khi có thể.

### 7.4. Configuration

- Không hardcode thông số có khả năng thay đổi theo môi trường.
- Phân biệt cấu hình mặc định và cấu hình người dùng.
- Không lưu secret trong source code.
- Cung cấp `.env.example` khi sử dụng biến môi trường.

## 8. Code formatting và linting

Công cụ Python mặc định:

| Công cụ        | Nhiệm vụ                      |
| -------------- | ----------------------------- |
| Ruff           | Lint và kiểm tra quy tắc code |
| Ruff Formatter | Format source code            |
| mypy           | Static type checking          |
| pytest         | Testing                       |
| pytest-cov     | Đo test coverage              |

Cấu hình phải được thống nhất trong `pyproject.toml`.

Nguyên tắc:

- Code phải vượt qua lint.
- Code phải được format nhất quán.
- Type checking áp dụng cho những module được chỉ định.
- Không dùng việc đạt 100% coverage làm mục tiêu hình thức.
- Ưu tiên test logic quan trọng và các trường hợp lỗi.

## 9. Logging và monitoring

- Sử dụng Python logging thay vì `print()` cho log ứng dụng.
- Phân biệt DEBUG, INFO, WARNING, ERROR và CRITICAL.
- Không ghi mật khẩu, token hoặc dữ liệu riêng tư.
- Log các lỗi quan trọng và thông tin vận hành cần thiết.
- Tránh log quá nhiều trong vòng lặp xử lý thời gian thực.

## 10. Testing standard

### Unit Test

Kiểm tra một thành phần độc lập.

Ví dụ:

- Tính khoảng cách giữa landmarks.
- Nhận diện trạng thái ngón tay.
- Nhận diện gesture.
- Ánh xạ tọa độ.
- Quy tắc xử lý trạng thái.

### Integration Test

Kiểm tra sự phối hợp giữa các module.

Ví dụ:

- Camera frame kết hợp hand detector.
- Hand landmarks kết hợp gesture recognizer.
- Gesture kết hợp action controller.

### End-to-End Test

Kiểm tra luồng ứng dụng hoàn chỉnh.

Ví dụ:

- Mở ứng dụng.
- Khởi động camera.
- Nhận diện cử chỉ.
- Thực hiện hành động tương ứng.

### Quy tắc

- Test phải có tên mô tả hành vi.
- Test phải độc lập và có thể chạy lặp lại.
- Mock thiết bị và API bên ngoài khi phù hợp.
- Không để unit test yêu cầu webcam thật.
- Kiểm thử cả trường hợp hợp lệ, không hợp lệ và lỗi.
- Không coi việc ứng dụng chạy được là bằng chứng đầy đủ về chất lượng.

---

# PART V. GIT AND VERSION MANAGEMENT

## 11. Git conventions

### 11.1. Branch naming

```text
main
develop
feature/<feature-name>
fix/<issue-name>
refactor/<module-name>
docs/<document-name>
test/<test-name>
```

Dự án cá nhân nhỏ có thể làm việc trực tiếp với main nếu quy trình đơn giản, nhưng phải đảm bảo commit rõ ràng và có thể khôi phục.

### 11.2. Commit convention

Format:

```text
<type>(<scope>): <description>
```

Các type:

- feat: Thêm chức năng.
- fix: Sửa lỗi.
- refactor: Tái cấu trúc.
- test: Thêm hoặc sửa kiểm thử.
- docs: Cập nhật tài liệu.
- chore: Công việc cấu hình và bảo trì.
- build: Thay đổi hệ thống build hoặc dependency.
- ci: Thay đổi CI/CD.

Ví dụ:

```text
feat(hand-tracking): implement landmark detection
fix(camera): handle camera disconnection
test(gesture): add pinch recognition tests
docs(readme): update installation instructions
refactor(controller): separate action execution
```

### 11.3. Release management

Áp dụng Semantic Versioning:

```text
MAJOR.MINOR.PATCH
```

Ví dụ:

- 1.0.0: Bản phát hành đầu tiên ổn định.
- 1.1.0: Thêm chức năng tương thích.
- 1.1.1: Sửa lỗi.
- 2.0.0: Thay đổi lớn có thể gây mất tương thích.

Mỗi release cần có:

- Version.
- Changelog.
- Hướng dẫn cài đặt tương ứng.
- Danh sách tính năng.
- Known limitations.
- Kiểm thử tối thiểu.

---

# PART VI. PACKAGING AND DELIVERY

## 12. Dependency management

Đối với Python:

- Sử dụng `pyproject.toml` làm cấu hình dự án và công cụ.
- Có thể duy trì `requirements.txt` để thuận tiện cài đặt môi trường.
- Khóa phiên bản dependency cho bản phát hành.
- Không commit virtual environment.
- Không cài dependency tùy tiện ngoài môi trường dự án.

Phân biệt:

- Runtime dependencies: Cần để ứng dụng chạy.
- Development dependencies: Cần để phát triển và kiểm thử.

## 13. Security and privacy

- Không commit `.env`, API key, password hoặc token.
- Không thu thập dữ liệu người dùng ngoài phạm vi cần thiết.
- Kiểm tra nguồn gốc và giấy phép model, dataset và thư viện.
- Không phân phối tài nguyên có bản quyền khi chưa có quyền.
- Với ứng dụng điều khiển máy tính, cần có cơ chế dừng và giới hạn hành động an toàn.
- Không thực thi lệnh hệ thống từ dữ liệu không đáng tin cậy.

## 14. CI standard

Mỗi dự án Professional nên có GitHub Actions hoặc hệ thống CI tương đương.

Pipeline Python cơ bản:

1. Checkout source.
2. Setup Python.
3. Install dependencies.
4. Run Ruff.
5. Run type checking.
6. Run pytest.
7. Generate coverage report.

Không bắt buộc triển khai CI ngay trong ngày đầu, nhưng phải có trước khi phát hành bản ổn định.

## 15. Product delivery checklist

Trước khi bàn giao hoặc phân phối một dự án:

- [ ] Source code đầy đủ.
- [ ] Cấu trúc thư mục rõ ràng.
- [ ] README có hướng dẫn cài đặt.
- [ ] Tài liệu kiến trúc được cập nhật.
- [ ] Dependency được xác định.
- [ ] Có test cho logic quan trọng.
- [ ] Lint và format đạt yêu cầu.
- [ ] Không chứa secret.
- [ ] Không chứa file cache hoặc môi trường ảo.
- [ ] License và quyền sử dụng tài nguyên rõ ràng.
- [ ] Có ảnh hoặc video demo.
- [ ] Có danh sách giới hạn và lỗi đã biết.
- [ ] Có version và changelog.

---

# PART VII. APPLYING THE STANDARD TO AIRCONTROL AI

## 16. Project profile

**Project name:** AirControl AI

**Project type:** Python Desktop Application / Computer Vision

**Architecture:** Modular Clean Architecture

**Documentation:** Standard

**Code Quality:** Professional

**Primary purpose:** Sử dụng camera và nhận diện cử chỉ bàn tay để điều khiển các hành động trên máy tính, bao gồm vẽ ảo và điều khiển chuột.

### Technology stack

| Thành phần           | Công nghệ      |
| -------------------- | -------------- |
| Programming language | Python 3.11    |
| Computer Vision      | OpenCV Contrib |
| Hand Tracking        | MediaPipe      |
| Numerical Processing | NumPy          |
| Desktop UI           | PySide6        |
| Computer Control     | PyAutoGUI      |
| Testing              | pytest         |
| Linting/Formatting   | Ruff           |
| Type Checking        | mypy           |
| Version Control      | Git / GitHub   |

Các phiên bản dependency cần được xác minh trong môi trường thực tế trước khi chốt bản release.

## 17. AirControl AI folder structure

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
│       │   │   ├── hand.py
│       │   │   └── gesture.py
│       │   ├── interfaces/
│       │   │   ├── camera_interface.py
│       │   │   └── hand_detector_interface.py
│       │   ├── services/
│       │   │   └── gesture_rules.py
│       │   └── exceptions/
│       │
│       ├── application/
│       │   ├── __init__.py
│       │   ├── use_cases/
│       │   │   ├── process_frame.py
│       │   │   ├── recognize_gesture.py
│       │   │   └── execute_action.py
│       │   ├── services/
│       │   │   └── gesture_service.py
│       │   └── dto/
│       │
│       ├── infrastructure/
│       │   ├── __init__.py
│       │   ├── camera/
│       │   │   └── opencv_camera.py
│       │   ├── vision/
│       │   │   └── mediapipe_detector.py
│       │   └── input/
│       │       └── pyautogui_controller.py
│       │
│       ├── presentation/
│       │   ├── __init__.py
│       │   ├── windows/
│       │   │   └── main_window.py
│       │   ├── widgets/
│       │   │   └── camera_view.py
│       │   └── overlay/
│       │       └── overlay.py
│       │
│       └── shared/
│           ├── __init__.py
│           ├── config.py
│           └── logging/
│
├── tests/
│   ├── unit/
│   │   ├── domain/
│   │   └── application/
│   ├── integration/
│   │   ├── camera/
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
│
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

Đây là cấu trúc mục tiêu. Chỉ tạo package và file khi bắt đầu triển khai module tương ứng.

## 18. Responsibility mapping

| Thành phần                                | Trách nhiệm                                 |
| ----------------------------------------- | ------------------------------------------- |
| `domain/models/hand.py`                   | Mô hình dữ liệu bàn tay và landmarks        |
| `domain/models/gesture.py`                | Định nghĩa gesture và trạng thái            |
| `domain/interfaces/`                      | Contract cho camera và hand detector        |
| `domain/services/gesture_rules.py`        | Quy tắc nhận diện độc lập thư viện          |
| `application/use_cases/`                  | Các quy trình xử lý chính                   |
| `application/services/gesture_service.py` | Điều phối việc nhận diện và ổn định gesture |
| `infrastructure/camera/`                  | Đọc frame từ webcam bằng OpenCV             |
| `infrastructure/vision/`                  | Phát hiện bàn tay bằng MediaPipe            |
| `infrastructure/input/`                   | Thực thi chuột và bàn phím                  |
| `presentation/`                           | UI và overlay                               |
| `shared/`                                 | Cấu hình, logging và thành phần dùng chung  |

### 18.1. Quy tắc riêng cho AirControl AI

- MediaPipe chỉ xuất hiện trong implementation thuộc Infrastructure.
- OpenCV được dùng cho camera và xử lý ảnh ở Infrastructure.
- PyAutoGUI không được gọi trực tiếp từ Domain hoặc Presentation.
- Gesture recognition phải có thể kiểm thử bằng dữ liệu landmarks giả lập.
- Action execution phải được kiểm soát bởi Application.
- UI không tự xử lý thuật toán nhận diện cử chỉ.
- Virtual Canvas là thành phần xử lý nghiệp vụ vẽ; phần hiển thị canvas thuộc Presentation.
- Camera phải được giải phóng khi ứng dụng kết thúc.
- Các hành động chuột phải có cơ chế dừng an toàn.
- Không để xử lý camera hoặc AI làm treo giao diện.

## 19. AirControl AI processing flow

```text
Webcam
   |
   v
OpenCV Camera Adapter
   |
   v
Process Frame Use Case
   |
   v
MediaPipe Hand Detector
   |
   v
Hand Data / Landmarks
   |
   v
Gesture Recognition
   |
   v
Gesture Stabilization
   |
   v
Action Decision
   |
   +------------------+
   |                  |
   v                  v
Virtual Canvas    Computer Control
   |                  |
   v                  v
Canvas Display     Mouse / Keyboard
```

Đây là luồng logic tổng quát. Chi tiết giao tiếp giữa các module sẽ được mô tả trong SDD và DD.

## 20. AirControl AI implementation phases

| Phase | Nội dung                           | Kết quả                  |
| ----- | ---------------------------------- | ------------------------ |
| 1     | Environment, camera, hand tracking | Webcam và landmarks      |
| 2     | Gesture recognition                | Nhận diện cử chỉ ổn định |
| 3     | Virtual canvas                     | Vẽ bằng cử chỉ           |
| 4     | Desktop UI và overlay              | Giao diện ứng dụng       |
| 5     | Computer control                   | Điều khiển chuột an toàn |
| 6     | Integration, testing, packaging    | MVP hoàn chỉnh           |

Không chuyển sang phase tiếp theo khi chức năng cốt lõi của phase hiện tại chưa có kiểm thử và tiêu chí nghiệm thu.

## 21. AirControl AI Definition of Done

Một chức năng được xem là hoàn thành khi:

- [ ] Đúng phạm vi yêu cầu.
- [ ] Được đặt trong module phù hợp.
- [ ] Không vi phạm Dependency Rule.
- [ ] Có type hints ở các interface quan trọng.
- [ ] Có xử lý lỗi phù hợp.
- [ ] Có unit test hoặc integration test tương ứng.
- [ ] Ruff không phát hiện lỗi chưa xử lý.
- [ ] Tài liệu liên quan được cập nhật.
- [ ] Có commit mô tả đúng thay đổi.

MVP được xem là hoàn thành khi toàn bộ luồng chức năng chính hoạt động, các yêu cầu nghiệm thu được đáp ứng và có hướng dẫn cài đặt, chạy ứng dụng.

---

# PART VIII. STANDARD GOVERNANCE

## 22. Quy tắc áp dụng cho dự án sau này

Khi bắt đầu một project mới:

1. Xác định mục tiêu và phạm vi.
2. Xác định loại ứng dụng và công nghệ.
3. Chọn kiến trúc phù hợp dựa trên PAS.
4. Xác định module và dependency.
5. Tạo PROJECT_OVERVIEW và SDD.
6. Chốt cấu trúc thư mục.
7. Thiết lập môi trường, lint, format và test.
8. Triển khai theo từng module.
9. Kiểm thử và cập nhật tài liệu song song.
10. Chuẩn bị release và bàn giao.

### Architecture Review

Trước khi thêm module mới, cần trả lời:

- Module này có trách nhiệm gì?
- Vì sao không đặt trong module hiện tại?
- Nó phụ thuộc vào thành phần nào?
- Có làm vi phạm Dependency Rule không?
- Có thể kiểm thử độc lập không?
- Có thực sự cần thiết ở thời điểm này không?

Nếu chưa trả lời được, chưa nên tạo module mới.

## 23. Quy tắc thay đổi tiêu chuẩn

PAS là tiêu chuẩn nền tảng, không phải bộ quy tắc bất biến.

Khi có thay đổi:

- Ghi rõ lý do.
- Đánh giá ảnh hưởng đến các dự án đang áp dụng.
- Cập nhật version.
- Không thay đổi kiến trúc chỉ vì một pattern đang phổ biến.
- Không hy sinh khả năng đọc hiểu để đổi lấy sự trừu tượng hóa không cần thiết.

**Version 1.0 – Baseline established.**
