# Executable Physics Ontology

## 1. Giới thiệu: Executable Physics Ontology là gì?

**Ontology (Bản thể luận)** là phương pháp biểu diễn tri thức có cấu trúc chuẩn quốc tế (RDF/OWL), trong đó các khái niệm (*Classes*), mối quan hệ (*Properties*) và các thực thể cụ thể (*Instances*) được định nghĩa tường minh để máy tính có thể đọc và hiểu được.

**Executable Ontology (Bản thể luận có thể thực thi)** là bước tiến đột phá: không dừng lại ở việc lưu trữ kiến thức tĩnh hay phân loại quan hệ, mà còn tích hợp **năng lực tính toán và lập luận suy luận tự động** dựa trên các quy luật vật lý.

Trong hệ thống này, **28 tiên đề vật lý phổ thông (Physics Axioms)** được khai thác từ gần **5.000 bài toán vật lý** (bao gồm cả bài toán văn bản và bài toán sơ đồ mạch điện). Các tiên đề được chuẩn hóa dưới dạng ontology RDF/OWL (`physics_ontology.ttl`) và đặc tả cấu trúc (`formal_axiom_specification.yaml`). Bộ máy thực thi Python (`ontology_executor.py`) đọc ontology, trích xuất công thức, hằng số vật lý và tiền điều kiện để **tự động tính toán chuyển đổi trạng thái** $\text{State}_t \xrightarrow{\text{Axiom}} \text{State}_{t+1}$ với độ chính xác số học tuyệt đối (100% Deterministic, loại bỏ hoàn toàn ảo giác tính toán của LLM).

---

### Điểm khác biệt cốt lõi

| Tiêu chí | Ontology thông thường (Static) | Executable Physics Ontology (Dự án này) |
| :--- | :--- | :--- |
| **Bản chất** | Cơ sở tri thức tĩnh (Knowledge Base) | Hệ thống tri thức ký hiệu có thể thực thi (Executable Symbolic System) |
| **Khả năng tính toán** | Không có (chỉ tra cứu SPARQL / quan hệ) | Nhận đầu vào số $\to$ kiểm tra tiền điều kiện $\to$ **tự động tính toán định lượng** |
| **Xử lý đơn vị & Hằng số** | Mô tả nhãn đơn vị tĩnh | Tự động chuẩn hóa tiền tố ($\mu\text{F}, \text{pC}, \text{mT}, \text{cm} \to \text{SI}$), tích hợp hằng số vật lý ($k, \varepsilon_0, \mu_0, g, \pi$) |
| **Ứng dụng** | Phân loại dữ liệu, tìm kiếm ngữ nghĩa | **Giải bài toán vật lý đa thể thức (Neuro-symbolic Multi-Agent Solver)** |

---

## 2. Sơ đồ Luồng Dữ liệu & Kiến trúc Hệ thống (Data Pipeline)

```
Physics_Dataset/ (4.961 bài toán)
  ├── Physics_dataset_no_image.csv   (1.356 bài văn bản + CoT + đáp án + đơn vị)
  └── Physics_dataset_with_image.csv (3.605 bài có ảnh sơ đồ mạch + CoT + đáp án)
         │
         ▼
[build_full_ontology.py] / [generate_inventory.py]  (Bộ khai phá & Khớp mẫu công thức)
         │
         ├──→ physics_formula_mentions.csv          (9.727+ lượt trích xuất công thức)
         ├──→ physics_law_inventory.csv             (33 luật/công thức chuẩn hóa)
         ├──→ executable_axiom_spec.csv             (28 tiên đề đặc tả chi tiết)
         ├──→ formal_axiom_inventory.csv            (Bảng kiểm kê tiên đề)
         ├──→ formal_axiom_specification.yaml       (Đặc tả tiên đề dạng YAML chuẩn)
         │
         ▼
[physics_ontology.ttl]                              ← SẢN PHẨM CỐT LÕI (OWL/RDF Turtle)
  ├── 76 Turtle Statements
  ├── 5 Physical Constants (k, epsilon0, mu0, g, pi)
  ├── 28 Physics Axioms & Operators (AX_001 → AX_028)
         │
         ▼
[ontology_executor.py]                              (Bộ máy thực thi suy luận trạng thái)
         │
         ├──→ ontology_test_cases.json              (28 bộ test case tự động)
         └──→ ontology_validation_report.md         (Báo cáo kiểm thử: 28/28 PASS - 100%)
```

---

## 3. Danh mục 28 Tiên đề Vật lý (28 Physics Axioms Catalog)

Hệ thống bao phủ đầy đủ các phân môn Vật lý phổ thông và Đại cương:

| Axiom ID | Tên Tiên đề (Axiom Name) | Phân môn (Domain) | Công thức toán học (Equation) | Đại lượng đầu ra | Đơn vị SI |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **AX_001** | Định luật Coulomb | Tĩnh điện học | $F = k \cdot \frac{\|q_1 q_2\|}{r^2}$ | Lực điện tĩnh ($F$) | $\text{N}$ |
| **AX_002** | Cường độ điện trường điện tích điểm | Tĩnh điện học | $E = k \cdot \frac{\|q\|}{r^2}$ | Cường độ điện trường ($E$) | $\text{V/m}$ |
| **AX_003** | Liên hệ lực điện và điện trường | Tĩnh điện học | $F = \|q\| \cdot E$ | Lực điện trường ($F$) | $\text{N}$ |
| **AX_004** | Điện trường trên trục đĩa tròn tích điện | Tĩnh điện học | $E_z = \frac{\sigma}{2\varepsilon_0}\left(1 - \frac{z}{\sqrt{z^2 + R^2}}\right)$ | Điện trường trục $z$ ($E_z$) | $\text{V/m}$ |
| **AX_005** | Định nghĩa điện dung | Tĩnh điện học | $Q = C \cdot U$ | Điện tích tụ ($Q$) | $\text{C}$ |
| **AX_006** | Điện dung tụ điện phẳng | Tĩnh điện học | $C = \frac{\varepsilon \varepsilon_0 S}{d}$ | Điện dung ($C$) | $\text{F}$ |
| **AX_007** | Năng lượng điện trường trong tụ | Tĩnh điện học | $W = \frac{1}{2} C U^2$ | Năng lượng điện trường ($W$) | $\text{J}$ |
| **AX_008** | Liên hệ hiệu điện thế & điện trường đều | Tĩnh điện học | $U = E \cdot d$ | Hiệu điện thế ($U$) | $\text{V}$ |
| **AX_009** | Cảm ứng từ trong lòng ống dây | Điện từ học | $B = \mu_0 \cdot \frac{N}{l} \cdot I$ | Cảm ứng từ ($B$) | $\text{T}$ |
| **AX_010** | Độ tự cảm của ống dây | Điện từ học | $L = \mu_0 \cdot \frac{N^2 S}{l}$ | Độ tự cảm ($L$) | $\text{H}$ |
| **AX_011** | Năng lượng từ trường cuộn cảm | Điện từ học | $W = \frac{1}{2} L I^2$ | Năng lượng từ trường ($W$) | $\text{J}$ |
| **AX_012** | Mật độ năng lượng từ trường | Điện từ học | $w = \frac{B^2}{2\mu_0}$ | Mật độ năng lượng ($w$) | $\text{J/m}^3$ |
| **AX_013** | Điều kiện cộng hưởng điện RLC | Mạch xoay chiều | $f = \frac{1}{2\pi\sqrt{LC}}$ | Tần số cộng hưởng ($f$) | $\text{Hz}$ |
| **AX_014** | Sai số dụng cụ đo | Vật lý thực nghiệm | $\Delta = 0.5 \cdot \text{ĐCNN}$ | Sai số dụng cụ ($\Delta$) | *Tương ứng* |
| **AX_015** | Sai số tương đối | Vật lý thực nghiệm | $\delta = \frac{\Delta}{\bar{x}} \cdot 100\%$ | Sai số tương đối ($\delta$) | $\%$ |
| **AX_016** | Lan truyền sai số phép nhân/chia | Vật lý thực nghiệm | $\frac{\Delta z}{z} = \frac{\Delta x}{x} + \frac{\Delta y}{y}$ | Sai số tương đối tổng | $1$ |
| **AX_017** | Lan truyền sai số phép cộng/trừ | Vật lý thực nghiệm | $\Delta z = \Delta x + \Delta y$ | Sai số tuyệt đối tổng | *Tương ứng* |
| **AX_018** | Giá trị trung bình số học | Vật lý thực nghiệm | $\bar{x} = \frac{1}{N}\sum x_i$ | Giá trị trung bình ($\bar{x}$) | *Tương ứng* |
| **AX_019** | Gia tốc điện tích trong điện trường | Tĩnh điện học | $a = \frac{qE}{m}$ | Gia tốc ($a$) | $\text{m/s}^2$ |
| **AX_020** | Phương trình chuyển động biến đổi đều | Động học | $v = \sqrt{v_0^2 + 2as}$ | Vận tốc cuối ($v$) | $\text{m/s}$ |
| **AX_021** | Cân bằng điện tích trong trọng trường | Tĩnh điện học | $\|q\| = \frac{mg}{E}$ | Độ lớn điện tích ($\|q\|$) | $\text{C}$ |
| **AX_022** | Sự lệch con lắc tích điện | Tĩnh điện học | $\alpha = \arctan\left(\frac{\|q\|E}{mg}\right)$ | Góc lệch con lắc ($\alpha$) | $\text{rad}$ |
| **AX_023** | Định luật Ohm | Mạch một chiều / XC | $I = \frac{U}{R}$ | Cường độ dòng điện ($I$) | $\text{A}$ |
| **AX_024** | Công suất điện | Mạch một chiều / XC | $P = U \cdot I$ | Công suất tiêu thụ ($P$) | $\text{W}$ |
| **AX_025** | Nguyên lý chồng chất lực | Tĩnh điện học | $\vec{F}_3 = \vec{F}_{13} + \vec{F}_{23}$ | Hợp lực tĩnh điện | $\text{N}$ |
| **AX_026** | Đổi đơn vị tiền tố chuẩn | Đo lường / Đơn vị | $x_{SI} = x_{raw} \cdot \text{scale}$ | Đại lượng chuẩn SI | $\text{SI}$ |
| **AX_027** | Vị trí điện tích thẳng hàng | Hình học tĩnh điện | $r_{12} = r_{13} + r_{23}$ | Khoảng cách tổng | $\text{m}$ |
| **AX_028** | Chồng chất vectơ cùng phương | Vectơ lực / trường | $R = A + B \text{ hoặc } \|A - B\|$ | Vectơ tổng hợp | *Tương ứng* |

---

## 4. Cấu trúc Thư mục Dự án (Project Structure)

```
physics_workspace/
├── README.md                                   # Tài liệu tổng quan kiến trúc & hướng dẫn
├── physics_ontology_schema.md                  # Tài liệu đặc tả Schema OWL/RDF và mô hình dữ liệu
├── walkthrough_ontology_execution.md           # Hướng dẫn chi tiết cơ chế thực thi suy luận trạng thái
├── framework_executable_physics_ontology.md    # Thiết kế kiến trúc Neuro-symbolic & Multi-Agent
├── TASK_SPECIFICATION_EXECUTABLE_ONTOLOGY.md   # Bản đặc tả nhiệm vụ chuẩn cho Agent
│
├── physics_ontology.ttl                        # File Bản thể luận cốt lõi (OWL/RDF Turtle)
├── formal_axiom_specification.yaml             # Khai báo cấu trúc tiên đề dạng YAML
├── executable_axiom_spec.csv                   # Bảng chi tiết 28 tiên đề, ràng buộc & câu hỏi nguồn
├── formal_axiom_inventory.csv                  # Bảng kiểm kê mã định danh tiên đề
├── physics_law_inventory.csv                   # Bảng phân loại 33 luật vật lý
├── physics_formula_mentions.csv                # 9.727+ lượt trích xuất công thức từ dataset
│
├── ontology_executor.py                        # Bộ máy thực thi suy luận ký hiệu (Symbolic Executor)
├── build_full_ontology.py                      # Script tự động tái tạo toàn bộ Ontology & artifacts
├── generate_inventory.py                       # Script phân tích & trích xuất công thức từ CSV
│
├── ontology_test_cases.json                    # Bộ 28 test cases kiểm thử định lượng
├── ontology_validation_report.md               # Báo cáo kiểm thử tự động (28/28 PASSED)
│
├── Physics_Dataset/                            # Thư mục Dataset nghiên cứu
│   ├── Physics_dataset_no_image.csv            # 1.356 bài toán văn bản thuần
│   ├── Physics_dataset_with_image.csv          # 3.605 bài toán có sơ đồ mạch điện
│   └── Image.zip                               # Tệp nén toàn bộ hình ảnh sơ đồ
└── Image/                                      # 339+ tệp ảnh sơ đồ mạch điện (.png, .jpg)
```

---

## 5. Hướng dẫn Chạy Kiểm thử & Tái tạo Ontology

### 5.1 Chạy kiểm thử tự động bộ máy thực thi
Kiểm tra tính hợp lệ của toàn bộ 76 mệnh đề Turtle và chạy giải 28 bài toán mẫu:
```bash
python3 ontology_executor.py
```
**Kết quả mong đợi:**
```text
Checked 76 Turtle statements; 28/28 tests passed
```

### 5.2 Tái tạo toàn bộ Ontology từ Dataset
Tự động quét lại 4.961 câu hỏi từ 2 bộ dataset, cập nhật danh mục công thức và xây dựng lại file ontology:
```bash
python3 build_full_ontology.py
```

---

## 6. Hằng số Vật lý Toàn cục (Global Constants)

Các hằng số vật lý được định nghĩa thống nhất trong `physics_ontology.ttl` và `ontology_executor.py`:
- **Hằng số Coulomb**: $k = 9.0 \times 10^9 \text{ N}\cdot\text{m}^2/\text{C}^2$
- **Hằng số điện môi chân không**: $\varepsilon_0 = 8.85 \times 10^{-12} \text{ F/m}$
- **Độ từ thẩm chân không**: $\mu_0 = 4\pi \times 10^{-7} \approx 1.256637 \times 10^{-6} \text{ T}\cdot\text{m/A}$
- **Gia tốc trọng trường tiêu chuẩn**: $g = 9.80665 \text{ m/s}^2$
- **Số Pi**: $\pi \approx 3.141592653589793$
