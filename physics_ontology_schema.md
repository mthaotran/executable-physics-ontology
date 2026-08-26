# Thiết kế Schema Ontology Vật lý (Physics Ontology Schema Design)

Tài liệu này định nghĩa cấu trúc Schema Bản thể luận Vật lý (OWL/RDF Ontology) có thể thực thi cho **28 tiên đề vật lý** (`AX_001` đến `AX_028`) được chuẩn hóa từ 4.961 câu hỏi trong dataset vật lý đa thể thức.

---

## 1. Các Lớp Cốt Lõi (Core OWL Classes)

Ontology định nghĩa các lớp nền tảng theo chuẩn OWL 2 để mô tả hệ thống tri thức vật lý và cơ chế suy luận số học:

*   **`phys:PhysicsEntity` (Thực thể Vật lý)**: Lớp cha cho tất cả các đối tượng vật lý cụ thể (ví dụ: Điện tích điểm, Tụ điện, Ống dây, Mạch điện, Dụng cụ đo).
*   **`phys:PhysicalQuantity` (Đại lượng Vật lý)**: Các thuộc tính định lượng đo lường được của thực thể (ví dụ: Lực, Cường độ điện trường, Hiệu điện thế, Dòng điện, Sai số).
*   **`phys:Unit` (Đơn vị đo lường)**: Hệ thống đơn vị đo lường chuẩn SI (Newton, Volt/mét, Farad, Henry, Ohm, Ampe, Joule, Hertz, radian).
*   **`phys:PhysicalConstant` (Hằng số Vật lý)**: Các hằng số vật lý toàn cục dùng chung trong tính toán ($k, \varepsilon_0, \mu_0, g, \pi$).
*   **`phys:PhysicsAxiom` (Tiên đề Vật lý)**: Định nghĩa luật vật lý, tiền điều kiện hợp lệ và phương trình liên hệ toán học.
*   **`phys:Operator` (Bộ vận hành tính toán)**: Cơ chế thực thi hàm tính toán tất định (Deterministic Solver) tương ứng với từng tiên đề.
*   **`phys:State` (Trạng thái hệ vật lý)**: Tập hợp các sự kiện vật lý đã biết tại một bước suy luận $t$.
*   **`phys:PhysicalFact` (Sự kiện Vật lý)**: Khẳng định hoặc giá trị định lượng gán cho thực thể (ví dụ: $\text{Fact}(q_1, 2\cdot 10^{-6}\text{ C})$).

---

## 2. Phân loại Khái niệm Thực thể theo Phân môn (Subclasses of PhysicsEntity)

Các thực thể vật lý được phân loại theo các nhánh chuyên môn:

### 2.1 Tĩnh điện học (Electrostatics)
*   `phys:DienTichDiem` (Point Charge - $q, q_1, q_2$)
*   `phys:DiaTronTichDien` (Charged Circular Disk)
*   `phys:TuDienPhang` (Parallel Plate Capacitor)
*   `phys:TuDien` (Capacitor)
*   `phys:DienTruongDeu` (Uniform Electric Field)
*   `phys:ConLacTichDien` (Charged Pendulum)

### 2.2 Điện từ học (Electromagnetism)
*   `phys:OngDayHinhTru` (Solenoid)
*   `phys:CuonCam` (Inductor)
*   `phys:TuTruongDeu` (Uniform Magnetic Field)

### 2.3 Mạch điện & Dao động (Electric Circuits & Oscillations)
*   `phys:DienTro` (Resistor)
*   `phys:NguonDien` (Power Source / Battery)
*   `phys:MachRLC` (RLC Circuit)
*   `phys:PhanTuMach` (Circuit Element)

### 2.4 Động học & Cơ học (Kinematics & Mechanics)
*   `phys:HatMangDien` (Charged Particle)
*   `phys:VatChuyenDong` (Moving Body)

### 2.5 Vật lý Thực nghiệm & Đo lường (Experimental Physics & Measurement)
*   `phys:DungCuDo` (Measuring Instrument)
*   `phys:PhepDo` (Measurement Process)
*   `phys:MauDoLapLai` (Repeated Sample Set)

---

## 3. Thuộc tính Quan hệ (Object Properties)

Các thuộc tính đối tượng định nghĩa mối liên kết ngữ nghĩa giữa các thực thể và cơ chế tính toán:

*   **`phys:usesConstant`**: Liên kết một tiên đề với hằng số vật lý toàn cục.
    *   *Domain*: `phys:PhysicsAxiom` $\to$ *Range*: `phys:PhysicalConstant`
*   **`phys:executedBy`**: Chỉ định bộ vận hành tính toán (Operator) thực thi tiên đề.
    *   *Domain*: `phys:PhysicsAxiom` $\to$ *Range*: `phys:Operator`
*   **`phys:hasPrecondition`**: Ràng buộc điều kiện vật lý cần thỏa mãn để tiên đề kích hoạt.
    *   *Domain*: `phys:PhysicsAxiom` $\to$ *Range*: `phys:PhysicalFact`
*   **`phys:appliesTo`**: Thực thể vật lý mà tiên đề tác động.
    *   *Domain*: `phys:PhysicsAxiom` $\to$ *Range*: `phys:PhysicsEntity`
*   **`phys:produces`**: Đại lượng vật lý mới được sinh ra sau tính toán.
    *   *Domain*: `phys:PhysicsAxiom` $\to$ *Range*: `phys:PhysicalQuantity`
*   **`phys:requiresInput`**: Danh sách đại lượng đầu vào cần thiết.
    *   *Domain*: `phys:Operator` $\to$ *Range*: `phys:PhysicalQuantity`
*   **`phys:transforms`**: Quá trình chuyển dịch trạng thái hệ $\text{State}_t \to \text{State}_{t+1}$.
    *   *Domain*: `phys:Operator` $\to$ *Range*: `phys:State`

---

## 4. Thuộc tính Dữ liệu (Datatype Properties)

*   **`phys:axiomId`**: Mã định danh duy nhất của tiên đề (`xsd:string`, ví dụ: `"AX_001"`).
*   **`phys:knowledgeId`**: Tên hàm/quy tắc tri thức trong solver (`xsd:string`, ví dụ: `"dinh_luat_coulomb"`).
*   **`phys:equation`**: Biểu thức công thức toán học (`xsd:string`, ví dụ: `"F = k * |q1 * q2| / r^2"`).
*   **`phys:precondition`**: Biểu thức logic tiền điều kiện kiểm tra miền xác định (`xsd:string`, ví dụ: `"r > 0"`).
*   **`phys:sourceQuestionIds`**: Danh sách mã câu hỏi trong dataset đã kiểm chứng tiên đề này (`xsd:string`).
*   **`phys:hasValue`**: Giá trị số thực chính xác của hằng số hoặc đại lượng (`xsd:double`).
*   **`phys:outputUnit`**: Đơn vị đo lường chuẩn SI đầu ra (`xsd:string`).

---

## 5. Hằng số Vật lý Toàn cục (Global Constants Specification)

| URI Thể hiện | Ký hiệu | Giá trị số thực (`hasValue`) | Đơn vị | Ý nghĩa vật lý |
| :--- | :--- | :--- | :--- | :--- |
| `phys:k` | $k$ | `9.0e9` | $\text{N}\cdot\text{m}^2/\text{C}^2$ | Hằng số lực Coulomb |
| `phys:epsilon0` | $\varepsilon_0$ | `8.85e-12` | $\text{F/m}$ | Hằng số điện môi chân không |
| `phys:mu0` | $\mu_0$ | `1.2566370614359173e-06` ($4\pi\cdot 10^{-7}$) | $\text{T}\cdot\text{m/A}$ | Độ từ thẩm chân không |
| `phys:g` | $g$ | `9.80665` | $\text{m/s}^2$ | Gia tốc trọng trường chuẩn |
| `phys:pi` | $\pi$ | `3.141592653589793` | $1$ | Hằng số hình học Archimedes |

---

## 6. Bảng Đặc tả Chi tiết 28 Tiên đề Vật lý (28 Axioms Detailed Contracts)

| Axiom ID | Knowledge Rule ID | Equation | Precondition | Inputs | Output [Unit] |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `AX_001` | `dinh_luat_coulomb` | $F = k \cdot \|q_1 q_2\| / r^2$ | $r > 0$ | $q_1, q_2, r$ | $F$ [N] |
| `AX_002` | `cuong_do_dien_truong_dien_tich_diem` | $E = k \cdot \|q\| / r^2$ | $r > 0$ | $q, r$ | $E$ [V/m] |
| `AX_003` | `lien_he_luc_dien_va_cuong_do_dien_truong` | $F = \|q\| \cdot E$ | $E \ge 0$ | $q, E$ | $F$ [N] |
| `AX_004` | `dien_truong_truc_dia_tron` | $E_z = \frac{\sigma}{2\varepsilon_0}\left(1 - \frac{z}{\sqrt{z^2 + R^2}}\right)$ | $R > 0 \land z \ge 0$ | $\sigma, z, R$ | $E_z$ [V/m] |
| `AX_005` | `dinh_nghia_dien_dung` | $Q = C \cdot U$ | $C \ge 0$ | $C, U$ | $Q$ [C] |
| `AX_006` | `dien_dung_tu_dien_phang` | $C = \varepsilon \varepsilon_0 S / d$ | $\varepsilon > 0 \land S > 0 \land d > 0$ | $\varepsilon, S, d$ | $C$ [F] |
| `AX_007` | `nang_luong_dien_truong_tu_dien` | $W = 0.5 \cdot C \cdot U^2$ | $C \ge 0$ | $C, U$ | $W$ [J] |
| `AX_008` | `lien_he_hieu_dien_the_va_dien_truong_deu` | $U = E \cdot d$ | $d \ge 0$ | $E, d$ | $U$ [V] |
| `AX_009` | `cam_ung_tu_ong_day` | $B = \mu_0 \cdot (N / l) \cdot I$ | $N > 0 \land l > 0$ | $N, l, I$ | $B$ [T] |
| `AX_010` | `do_tu_cam_ong_day` | $L = \mu_0 \cdot N^2 S / l$ | $N > 0 \land S > 0 \land l > 0$ | $N, S, l$ | $L$ [H] |
| `AX_011` | `nang_luong_tu_truong_cuon_cam` | $W = 0.5 \cdot L \cdot I^2$ | $L \ge 0$ | $L, I$ | $W$ [J] |
| `AX_012` | `mat_do_nang_luong_tu_truong` | $w = B^2 / (2\mu_0)$ | $\mu_0 > 0$ | $B$ | $w$ [J/m$^3$] |
| `AX_013` | `dieu_kien_cong_huong_dien_rlc` | $f = 1 / (2\pi\sqrt{LC})$ | $L > 0 \land C > 0$ | $L, C$ | $f$ [Hz] |
| `AX_014` | `sai_so_dung_cu_do` | $\Delta = 0.5 \cdot \text{DCNN}$ | $\text{DCNN} \ge 0$ | $\text{DCNN}$ | $\Delta$ [same] |
| `AX_015` | `sai_so_tuong_doi` | $\delta = (\Delta / \bar{x}) \cdot 100$ | $\Delta \ge 0 \land \bar{x} \ne 0$ | $\Delta, \bar{x}$ | $\delta$ [%] |
| `AX_016` | `lan_truyen_sai_so_nhan_chia` | $\Delta z / z = \Delta x / x + \Delta y / y$ | $x \ne 0 \land y \ne 0$ | $\Delta x, x, \Delta y, y$ | $\text{rel\_err}$ [1] |
| `AX_017` | `lan_truyen_sai_so_cong_tru` | $\Delta z = \Delta x + \Delta y$ | $\Delta x \ge 0 \land \Delta y \ge 0$ | $\Delta x, \Delta y$ | $\Delta z$ [same] |
| `AX_018` | `gia_tri_trung_binh_so_hoc` | $\bar{x} = \sum x_i / N$ | $\text{len}(x_i) > 0$ | $x_i[]$ | $\bar{x}$ [same] |
| `AX_019` | `gia_toc_dien_tich_trong_dien_truong` | $a = q \cdot E / m$ | $m > 0$ | $q, E, m$ | $a$ [m/s$^2$] |
| `AX_020` | `phuong_trinh_chuyen_dong_bien_doi_deu` | $v = \sqrt{v_0^2 + 2as}$ | $v_0^2 + 2as \ge 0$ | $v_0, a, s$ | $v$ [m/s] |
| `AX_021` | `can_bang_dien_tich_trong_dien_truong_va_trong_truong` | $\|q\| = m \cdot g / E$ | $m \ge 0 \land E > 0$ | $m, E$ | $q_{abs}$ [C] |
| `AX_022` | `lech_con_lac_tich_dien_trong_dien_truong` | $\alpha = \arctan(\|q\|E / (mg))$ | $m > 0$ | $q, E, m$ | $\alpha$ [rad] |
| `AX_023` | `dinh_luat_ohm` | $I = U / R$ | $R > 0$ | $U, R$ | $I$ [A] |
| `AX_024` | `cong_suat_dien` | $P = U \cdot I$ | $U \ge 0 \land I \ge 0$ | $U, I$ | $P$ [W] |
| `AX_025` | `nguyen_ly_chong_chat` | $\vec{F}_3 = \vec{F}_{13} + \vec{F}_{23}$ | collinear | $F_{13}, F_{23}$ | $F_{res}$ [N] |
| `AX_026` | `doi_don_vi` | $x_{conv} = x_{raw} \cdot \text{scale}$ | $\text{scale} > 0$ | $x_{raw}, \text{scale}$ | $x_{conv}$ [SI] |
| `AX_027` | `vi_tri_cac_dien_tich_thang_hang` | $r_{12} = r_{13} + r_{23}$ | $r_{13} \ge 0 \land r_{23} \ge 0$ | $r_{13}, r_{23}$ | $r_{12}$ [m] |
| `AX_028` | `chong_chat_vecto_cung_phuong` | $R = A + \text{dir} \cdot B$ | $\text{dir} \in \{-1, 1\}$ | $A, B, \text{dir}$ | $R$ [same] |
