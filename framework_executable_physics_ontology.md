# THIẾT KẾ KIẾN TRÚC HỆ THỐNG GIẢI BÀI TOÁN VẬT LÝ ĐA THỂ THỨC
## Dựa trên Executable Physics Ontology và Kiến trúc Multi-Agent

---

## 1. Tổng quan Kiến trúc Hệ thống (System Architecture)

Hệ thống được thiết kế theo hướng tiếp cận **Neuro-symbolic AI**, kết hợp khả năng cảm thụ tri giác của học sâu (Deep Learning) với khả năng lập luận logic chặt chẽ của hệ thống ký hiệu tri thức (Symbolic AI). 

Mục tiêu chính là tiếp nhận đồng thời **Ảnh sơ đồ mạch điện** và **Đề bài dưới dạng văn bản**, sau đó tự động suy luận để đưa ra lời giải chính xác định lượng, đồng thời khắc phục triệt để hiện tượng ảo giác (hallucination) và sai sót tính toán của các mô hình ngôn ngữ lớn (LLM) truyền thống.

### Sơ đồ Luồng xử lý (End-to-End Pipeline)

```mermaid
graph TD
    A["Ảnh Sơ đồ Mạch điện"] -->|YOLOv8 Object Detection| B["Image Graph <br> (Nút: Linh kiện, Cạnh: Dây nối)"]
    C["Đề bài dạng Văn bản"] -->|LLM NLP Extraction| D["Text Graph <br> (Giá trị đã biết & Đại lượng cần tìm)"]
    
    B --> E["Graph Fusion Engine (Bộ hợp nhất)"]
    D --> E
    
    E -->|Hợp nhất| F["Unified Physics Reasoning Graph"]
    G[("Executable Physics Ontology <br> (Tri thức & Axioms)")] <-->|Truy vấn Tri thức| H["Multi-Agent System"]
    
    F <-->|Duyệt & Cập nhật| H
    
    subgraph H ["Multi-Agent System (Hệ thống đa Agent)"]
        H1["Reasoning Agent (Thảo) <br> - Phân rã Subgraph <br> - Khớp & Kích hoạt Axioms <br> - Tính toán giá trị mới"] -->|Đề xuất kết quả| H2["Verification Agent (Như) <br> - Kiểm chứng luật Vật lý <br> (Kirchhoff, Bảo toàn năng lượng)"]
        H2 -->|Yêu cầu tính lại nếu sai| H1
    end
    
    H -->|Tìm ra đại lượng mục tiêu| I["Kết quả & Lời giải từng bước chi tiết"]
```

---

## 2. Thiết kế Cấu trúc Bản thể luận (Ontology Structure)

Bản thể luận đóng vai trò là cấu trúc tri thức chuẩn hóa để máy tính hiểu được các linh kiện và thuộc tính vật lý của mạch điện.

### Phân cấp Lớp (Class Hierarchy)

```mermaid
classDiagram
    Component <|-- Resistor
    Component <|-- Bulb
    Component <|-- PowerSource
    Component <|-- Switch
    Component <|-- Meter
    Meter <|-- Ammeter
    Meter <|-- Voltmeter
    
    class Component {
        +String label
        +Boolean isOperational
    }
    class Resistor {
        +Float resistance
    }
    class Bulb {
        +Float resistance
        +Float ratedPower
        +Float ratedVoltage
    }
    class PowerSource {
        +Float voltage
        +Float internalResistance
    }
    class Switch {
        +String state ("open" | "closed")
    }
    class Meter {
        +Float reading
    }
```

### Các Mối quan hệ và Thuộc tính chính
*   `connected_to(c1, c2)`: Mối quan hệ kết nối vật lý (dây dẫn) giữa linh kiện $c_1$ và $c_2$.
*   `in_series(c1, c2)`: Mối quan hệ mắc nối tiếp giữa hai phần tử.
*   `in_parallel(c1, c2)`: Mối quan hệ mắc song song giữa hai nhánh mạch.
*   `hasValue(Property, Float)`: Gán giá trị định lượng kèm đơn vị cho một thuộc tính cụ thể của linh kiện (ví dụ: cường độ dòng điện $I$, hiệu điện thế $U$, điện trở $R$).

---

## 3. Quy trình Suy luận Đồ thị (Graph-based Reasoning)

Quy trình suy luận được thực hiện tuần tự qua mô hình làm giàu đồ thị lặp (Iterative Graph Enrichment):

```mermaid
sequenceDiagram
    participant U as Unified Graph (Đồ thị thống nhất)
    participant RA as Reasoning Agent (Thảo)
    participant O as Physics Ontology (Tri thức)
    participant VA as Verification Agent (Như)
    
    loop Cho đến khi tìm được đại lượng đích
        RA->>U: Đọc trạng thái đồ thị hiện tại (State t)
        RA->>O: Truy vấn danh sách Tiên đề (Axioms & Preconditions)
        Note over RA, O: Khớp cấu trúc mạch (Axiom Matching)
        RA->>RA: Áp dụng công thức và tính toán giá trị mới (ví dụ: R_tđ hoặc I = U/R)
        RA->>VA: Gửi giá trị mới kèm công thức đề xuất
        Note over VA: Đối chiếu Kirchhoff & Bảo toàn năng lượng
        alt Hợp lệ vật lý
            VA->>RA: Chấp thuận (Approve)
            RA->>U: Tạo nút/cạnh mới bổ sung giá trị mới (State t+1)
        else Không hợp lệ
            VA->>RA: Từ chối (Reject) & Yêu cầu tính lại
        end
    end
    RA->>U: Xuất chuỗi lời giải hoàn chỉnh
```

---

## 4. Phân vai Hệ thống Multi-Agent

Hệ thống phân rã bài toán lập luận phức tạp bằng cách chia vai trò cho hai Agent chuyên biệt để giám sát lẫn nhau:

### 4.1. Reasoning Agent (Người thực thi - Thảo phụ trách chính)
*   **Phân tích cấu trúc:** Quét `Unified Physics Graph` để nhận diện cấu trúc mạch. Phân rã các mạch điện phức tạp thành các cụm đơn giản hơn (nối tiếp hoặc song song cục bộ).
*   **Khớp Tiên đề (Axiom Matching):** Đối chiếu các thông số đã biết của cụm mạch với điều kiện cần (`preconditions`) của tiên đề.
*   **Giải thuật số học:** Thực thi tính toán giá trị dựa trên công thức toán học (`equation`) được định nghĩa trong Ontology.
*   **Sinh mã nguồn chứng minh (Proof Generation):** Ghi nhận từng bước áp dụng định luật để tạo lời giải chi tiết.

### 4.2. Verification Agent (Người kiểm định - Như phụ trách chính)
*   **Kiểm định định luật dòng nút (Kirchhoff's Current Law):** Xác thực tổng dòng điện đi vào một nút phải bằng tổng dòng điện đi ra khỏi nút đó:
    $$\sum I_{in} = \sum I_{out}$$
*   **Kiểm định định luật điện áp vòng (Kirchhoff's Voltage Law):** Xác thực tổng hiệu điện thế dọc theo một vòng kín phải bằng 0.
*   **Bảo toàn năng lượng:** Xác thực tổng công suất tiêu thụ trên các điện trở/bóng đèn bằng tổng công suất nguồn điện phát ra:
    $$P_{nguồn} = \sum P_{tiêu\_thụ}$$
*   **Ràng buộc vật lý cơ bản:** Kiểm tra và loại bỏ các kết quả vô lý (ví dụ: điện trở âm, cường độ dòng điện âm, hoặc giá trị vượt ngưỡng an toàn của linh kiện).

---

## 5. Thiết kế hiện thực hóa kỹ thuật (Technical Implementation)

Dưới đây là đặc tả kỹ thuật cách triển khai mã hóa tiên đề và bộ engine thực thi bằng Python.

### 5.1. Ví dụ mã hóa định luật Ohm trong file RDF/Turtle (`physics_ontology.ttl`)
```turtle
@prefix phys: <http://example.org/physics#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Định nghĩa Tiên đề Định luật Ohm
phys:AX_012 a phys:PhysicsAxiom ;
    phys:axiomId "AX_012" ;
    phys:label "Định luật Ohm cho đoạn mạch" ;
    phys:equation "I = U / R" ;
    phys:appliesTo phys:Resistor ;
    phys:hasPrecondition phys:Precond_Ohm .

# Định nghĩa Điều kiện cần
phys:Precond_Ohm a phys:Precondition ;
    phys:requiresQuantity phys:HieuDienThe, phys:DienTro .
```

### 5.2. Hiện thực hóa Bộ giải toán khớp Đồ thị (Python Concept code)
Dưới đây là cấu trúc mã nguồn Python minh họa thuật toán duyệt đồ thị và kích hoạt suy luận dựa trên ontology:

```python
import networkx as nx

class OntologyReasoner:
    def __init__(self, ontology_rules):
        self.rules = ontology_rules  # Chứa các công thức như: {'AX_012': 'U / R'}

    def match_and_solve(self, graph: nx.Graph):
        """
        Duyệt qua các nút trong Đồ thị mạch điện để khớp và áp dụng các Tiên đề.
        """
        updated = False
        
        for node, data in graph.nodes(data=True):
            # Khớp Định luật Ohm (AX_012)
            # Yêu cầu: Có R và U, cần tìm I
            if data.get('type') == 'Resistor':
                R = data.get('resistance')
                U = data.get('voltage')
                I = data.get('current')
                
                if R is not None and U is not None and I is None:
                    # Kích hoạt Tiên đề AX_012
                    calculated_I = U / R
                    
                    # Đề xuất giá trị mới sang Verification Agent để duyệt
                    if self.verify_fact(node, 'current', calculated_I, graph):
                        graph.nodes[node]['current'] = calculated_I
                        print(f"[Axiom AX_012 Fired] Tính được dòng điện I trên {node} = {calculated_I} A")
                        updated = True
                        
        return updated

    def verify_fact(self, node, quantity, value, graph):
        """
        Verification Agent (Như): Kiểm tra tính hợp lệ vật lý trước khi cập nhật đồ thị.
        """
        # Kiểm tra giá trị âm vật lý
        if value < 0:
            print(f"[Verification Failed] Giá trị {quantity} của {node} bị âm ({value})")
            return False
            
        # Kiểm tra định luật bảo toàn năng lượng (Ví dụ đơn giản)
        # Có thể bổ sung thêm kiểm định Kirchhoff tại đây
        return True

# Khởi tạo đồ thị Unified Graph minh họa
unified_graph = nx.Graph()
# Nút R1 đại diện cho Resistor 1 có R=10 Ohm, U=12V, I chưa biết
unified_graph.add_node("R1", type="Resistor", resistance=10.0, voltage=12.0, current=None)

# Chạy thực thi suy luận
rules = {'AX_012': 'U / R'}
reasoner = OntologyReasoner(rules)
reasoner.match_and_solve(unified_graph)
```
