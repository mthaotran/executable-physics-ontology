
## 1. Mục Đích

Xây dựng lớp tri thức vật lý, gồm:

- schema ontology
- luật và axiom
- ràng buộc kiểm tra
- context runtime
- ví dụ dữ liệu
- bộ ca kiểm thử

Mục tiêu là tạo ra một lớp tri thức có thể dùng trực tiếp cho suy luận vật lý và kiểm soát tính hợp lệ.

## 2. Các Thành Phần Chính

| Thành phần | File | Vai trò |
|---|---|---|
| Ontology schema | `ontology/electromagnetism_ontology.ttl` | Định nghĩa lớp, thuộc tính, quan hệ và cấu trúc tri thức lõi |
| Axiom catalog | `ontology/electromagnetism_axiom_catalog.yaml` | Danh mục luật vật lý, miền áp dụng, điều kiện và công thức |
| Runtime context | `context/electromagnetism_context.jsonld` | Chuẩn hóa ánh xạ dữ liệu runtime vào ontology |
| Constraint spec | `constraints/electromagnetism_constraints.shacl` | Kiểm tra hợp lệ về topology, unit, dimension và quan hệ |
| Runtime examples | `examples/runtime_examples.json` | Ví dụ dữ liệu đầu vào và graph runtime |
| Validation cases | `tests/validation_cases.json` | Cases kiểm thử để đánh giá mức độ đúng của ontology |

## 3. Hệ Thống Tài Liệu Kỹ Thuật (Documentation)


| Tài liệu | Thông tin | Vai trò cốt lõi |
|---|---|---|
| Kiến Trúc Ontology | `docs/ontology_design.md` | Bản vẽ kỹ thuật giải thích cách thiết kế các Class, Properties và Topology cốt lõi. |
| Báo Cáo Đo Lường | `docs/knowledge_coverage.md` | Đánh giá mức độ bao phủ và tương thích của hệ thống hiện hành so với khung kiến thức Vật Lý Giáo Dục. |
| Hướng Dẫn Mapping | `docs/dictionary_mapping_guide.md` | Tài liệu diễn giải cơ chế JSON-LD Mapping được vận hành nhằm đồng bộ cơ sở dữ liệu Đầu ra-Đầu vào. |

## 4. Cách Các Thành Phần của Ontology

### 3.1 Schema nền tảng

`ontology/electromagnetism_ontology.ttl` là trung tâm của ontology.  
File này định nghĩa:

- thực thể vật lý
- phần tử mạch
- đại lượng vật lý
- luật vật lý
- quan hệ nền tảng giữa các thực thể

Mọi artefact khác đều phải bám theo schema này.

### 3.2 Axiom catalog cung cấp tri thức suy luận

`ontology/electromagnetism_axiom_catalog.yaml` đóng vai trò danh mục luật để hệ thống biết:

- luật nào được phép dùng
- luật nào áp dụng cho miền nào
- điều kiện nào phải thỏa trước khi suy diễn
- đầu ra kỳ vọng của luật

### 3.3 Context chuẩn hóa dữ liệu runtime

`context/electromagnetism_context.jsonld` là lớp ánh xạ giữa dữ liệu thực tế và ontology.

Nó giúp các dữ liệu sinh ra từ hệ thống khác:

- dùng cùng tên khái niệm
- dùng cùng định danh ngữ nghĩa
- map ổn định vào schema ontology

### 3.4 Constraints kiểm tra tính hợp lệ

`constraints/electromagnetism_constraints.shacl` dùng để chặn các tri thức sai hoặc không nhất quán.

Ví dụ:

- phần tử mạch phải có đủ terminal
- đại lượng phải có đơn vị
- quan hệ topology phải hợp lệ
- dữ liệu suy ra phải phù hợp với cấu trúc ontology

### 3.5 Examples và tests dùng để xác nhận hành vi

`examples/runtime_examples.json` là dữ liệu mẫu để minh họa cách graph runtime đi vào hệ thống.  
`tests/validation_cases.json` là các case kiểm thử để kiểm tra ontology có được mô hình hóa đúng hay không.

## 5. Luồng Làm Việc

```text
Schema ontology
    ↓
Axiom catalog
    ↓
Runtime context
    ↓
Runtime graph / facts
    ↓
Constraint checking
    ↓
Validated knowledge graph
    ↓
Reasoning
```

## 6. Diễn Giải Theo Từng Bước

1. `electromagnetism_ontology.ttl` định nghĩa khung tri thức.
2. `electromagnetism_axiom_catalog.yaml` chỉ rõ luật nào có thể dùng để suy luận.
3. `electromagnetism_context.jsonld` chuẩn hóa dữ liệu đầu vào thành các khái niệm nhất quán.
4. `electromagnetism_constraints.shacl` kiểm tra dữ liệu và tri thức trước khi suy luận.
5. `runtime_examples.json` cho thấy dữ liệu sẽ đi qua hệ thống như thế nào.
6. `validation_cases.json` kiểm tra mức độ đầy đủ và đúng đắn của thiết kế.

## 7. Sơ Đồ Phối Hợp

```mermaid
flowchart LR
  A["ontology/electromagnetism_ontology.ttl<br/>Schema ontology lõi"]
  B["ontology/electromagnetism_axiom_catalog.yaml<br/>Danh mục luật và axiom"]
  C["context/electromagnetism_context.jsonld<br/>JSON-LD runtime context"]
  D["constraints/electromagnetism_constraints.shacl<br/>Ràng buộc hợp lệ"]
  E["examples/runtime_examples.json<br/>Dữ liệu minh họa"]
  F["tests/validation_cases.json<br/>Case kiểm thử"]
  G["Validated Physics Graph<br/>Đồ thị đã kiểm tra"]
  H["Reasoning Engine<br/>Suy luận vật lý"]

  A --> C
  A --> B
  A --> D
  C --> G
  B --> G
  D --> G
  E --> G
  F --> D
  G --> H
```

### Diễn giải ngắn

1. `electromagnetism_ontology.ttl` là nền tảng khái niệm.
2. `electromagnetism_axiom_catalog.yaml` mô tả luật được phép dùng khi suy luận.
3. `electromagnetism_context.jsonld` chuẩn hóa dữ liệu runtime theo schema.
4. `electromagnetism_constraints.shacl` kiểm tra tính hợp lệ trước khi suy luận.
5. `examples/runtime_examples.json` và `tests/validation_cases.json` dùng để minh họa và kiểm thử.
6. Đầu ra cuối cùng là đồ thị đã kiểm tra, sẵn sàng cho reasoning engine.

## 8. Hướng Dẫn Cài Đặt & Chạy Kiểm Thử

Để đảm bảo hệ thống Ontology và các quy tắc SHACL hoạt động chính xác trước khi áp dụng vào việc giải toán, bạn cần chạy bộ script kiểm thử.

**Yêu cầu môi trường:** Python 3.9 trở lên.

**Cài đặt các gói thư viện phụ thuộc:**
```shell
pip install rdflib pyshacl pyyaml
```

**Lệnh thực thi kiểm thử:**
Chạy script tự động kiểm tra từ thư mục gốc của dự án:
```shell
python scripts/run_tests.py
```

**Kết quả mong đợi:**
Hệ thống sẽ nạp dữ liệu từ tệp `tests/validation_cases.json`, đối chiếu với Ontology (`.ttl`) và xác thực bằng bộ khung `electromagnetism_constraints.shacl`. 
Các kịch bản sẽ in ra Terminal, trong đó các trạng thái hợp lệ nhận kết quả `Conforms: True` và ngược lại báo vi phạm Constraints.
