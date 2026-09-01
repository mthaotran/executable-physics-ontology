# Hướng Dẫn Mapping Ontology & Từ Điển Khái Niệm (Dictionary Mapping Guide)

Tài liệu này đặc tả các thuật ngữ và định dạng dữ liệu chuẩn được sử dụng trong hệ thống Executable Physics Ontology (Module C).
Mục đích: Cung cấp quy chuẩn cho các phân hệ tiền xử lý (như module xử lý ảnh - Computer Vision, module xử lý ngôn ngữ - NLP) trong quá trình kết xuất dữ liệu và đồng bộ định dạng sang hệ thống tri thức.

## 1. Cơ Chế Chuyển Đổi Dữ Liệu (JSON-LD Mapping)

Hệ thống sử dụng cơ chế JSON-LD để phân giải các thực thể và thuộc tính. Để đồng bộ dữ liệu từ các phân hệ bên ngoài vào Ontology, dữ liệu đầu ra dạng JSON phải trỏ đến file Context của hệ thống, hoặc các cặp khóa - giá trị tùy biến phải được định nghĩa trong `context/electromagnetism_context.jsonld`.

**Cú pháp khai báo ánh xạ (Mapping):**
```json
{
  "Custom_Key": "ex:Standard_Ontology_Key"
}
```

**Ví dụ:** Khi module AI trích xuất thực thể với danh pháp không chuẩn như `"cai_dien_tro_1"` tương đương với `"Resistor"`, và trường dữ liệu `"chi_so"` tương đương giá trị đo lường `"numericValue"`, cấu trúc mapping được yêu cầu như sau:
```json
{
  "cai_dien_tro_1": "ex:Resistor",
  "chi_so": "ex:numericValue"
}
```
Thông qua quá trình đối chiếu `electromagnetism_context.jsonld`, hệ thống sẽ tự động phân giải cấu trúc dữ liệu trên thành các thành phần tiêu chuẩn của mạng định tuyến RDF.

---

## 2. Danh Sách Các Định Danh Lớp (Class Identifiers) Hợp Lệ

Dưới đây là Bảng danh sách các thực thể (Entities) hợp lệ, đóng vai trò là `type` trong cấu trúc JSON. Mọi đối tượng vật lý phải được tham chiếu qua một trong các nguyên mẫu sau:

### 2.1 Thành Phần Mạch Điện (Circuit Elements)
*   **`Resistor`**: Điện trở
*   **`Capacitor`**: Tụ điện
*   **`Inductor`**: Cuộn cảm
*   **`Battery`**: Nguồn điện / Pin
*   **`Wire`**: Dây dẫn
*   **`Switch`**: Công tắc
*   **`Diode`**: Đi ốt 
*   **`LED`**: Điểm sáng LED (Light Emitting Diode)

### 2.2 Thiết Bị Đo Lường (Measurement Devices)
*   **`Ammeter`**: Ampe kế
*   **`Voltmeter`**: Vôn kế
*   **`Galvanometer`**: Điện kế

### 2.3 Khái Niệm Vật Lý Đặc Ướt (Physical Quantities)
*   **`Charge`**: Điện tích
*   **`Force`** / **`MagneticForce`**: Lực / Lực điện từ
*   **`Voltage`** / **`PotentialDifference`**: Hiệu điện thế
*   **`Current`**: Cường độ dòng điện
*   **`Resistance`**: Điện trở (đại lượng tính toán)
*   **`Capacitance`**: Điện dung
*   **`Inductance`**: Độ tự cảm
*   **`MagneticField`**: Từ trường
*   **`MagneticFlux`**: Từ thông
*   **`Frequency`**: Tần số

---

## 3. Danh Sách Các Thuộc Tính (Properties) Chuẩn

Các trường dữ liệu (Fields) bắt buộc hoặc tùy chọn dùng để định tuyến cấu hình topo mạch hoặc miêu tả giá trị định lượng cho thực thể:

### 3.1 Thuộc Tính Định Lượng (Quantitative Properties)
*   **`numericValue`**: Giá trị độ lớn (Yêu cầu định dạng số Decimal).
*   **`unit`**: Đơn vị tính hợp lệ của đại lượng (vd: `"V"`, `"A"`, `"ohm"`, `"Wb"`).
*   **`dimension`**: Thứ nguyên vật lý (Đọc từ bộ luật Axiom).
*   **`confidenceScore`**: Mức độ tin cậy của thuật toán trích xuất đối với thực thể (Yêu cầu khoảng giá trị `[0, 1]`).

### 3.2 Thuộc Tính Định Tuyến Cấu Cấu Trúc Đồ Thị (Topological Relations)
*   **`inSeriesWith`**: Quan hệ mắc nối tiếp (Target Node nối tiếp với Object Node).
*   **`inParallelWith`**: Quan hệ mắc song song.
*   **`hasTerminal`**: Cấu trúc điểm đệm của thành phần mạch tử (Circuit Element). Mặc định chuẩn cấu hình không vượt quá 2 cực đối với thành phần song cực tiêu chuẩn.
*   **`connectedToNode`**: Tham chiếu cấu trúc giao điểm (Node).
*   **`measuresQuantity`**: Con trỏ thuộc tính dành cho thiết bị đo đạc, liên kết trực tiếp tới Đại lượng Vật lý (PhysicalQuantity) đang được giám sát (vd: `Current`).

---

## 4. Tệp tin JSON-LD Mẫu (Standard Payload Example)

Một định dạng Tải trọng dữ liệu (Payload) tiêu chuẩn đại diện cho đồ thị mạch cấp hai gồm Nguồn điện được kết nối nối tiếp với Mạch điện trở. Cấu trúc không yêu cầu JSON-LD Override cục bộ do không sử dụng thẻ khóa thứ cấp:

```json
{
  "@context": "https://example.org/context/electromagnetism_context.jsonld",
  "entities": [
    { 
      "id": "e1", 
      "type": "Battery", 
      "numericValue": 9, 
      "unit": "V" 
    },
    { 
      "id": "e2", 
      "type": "Resistor", 
      "numericValue": 100, 
      "unit": "ohm" 
    }
  ],
  "relations": [
    { "subject": "e1", "predicate": "inSeriesWith", "object": "e2" }
  ]
}
```
