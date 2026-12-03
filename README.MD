# Altium Library by KhueNguyenCreator

Thư viện linh kiện miễn phí cho **Altium Designer**, gồm các linh kiện hay dùng ở Việt Nam: điện trở, tụ, IC, header, jumper, module, connector…

- **1503 symbol** (schematic) và **731 footprint** (PCB) chia trong 14 thư viện
- **91% footprint có mô hình 3D**
- Điện trở, tụ điện, header… đặt tên tiếng Việt không dấu cho dễ tìm, ví dụ `Tu tantalum 47nF 50V 20% DIP5.08`, `Header 10P 2.54 Duc Thang`

## Tải về

File thư viện đã đóng gói sẵn (`.IntLib`, khoảng 106 MB) nằm ở mục **Releases**:

**[⬇ Tải Altium_Lib_by_KhueNguyenCreator.IntLib](https://github.com/khuenguyencreator/Altium-Libraly/releases/latest/download/Altium_Lib_by_KhueNguyenCreator.IntLib)** · [Xem tất cả phiên bản](https://github.com/khuenguyencreator/Altium-Libraly/releases)

> File `.IntLib` lớn hơn 100 MB, vượt giới hạn của GitHub cho một file trong repo, nên không có trong thư mục code. Bạn tải ở Releases như link trên, không cần clone repo.

## Cài đặt vào Altium Designer

1. Tải file `Altium_Lib_by_KhueNguyenCreator.IntLib` ở trên, lưu vào **một thư mục cố định** (ví dụ `D:\Altium_Library\`). Sau khi cài, đừng xoá hay di chuyển file này.
2. Mở Altium Designer, mở bảng **Components** (menu **View → Panels → Components**).
3. Bấm nút **≡** ở góc trên bên phải bảng Components, chọn **File-based Libraries Preferences…**
   - Altium bản cũ (AD 19 trở xuống): nhấn phím tắt **D** rồi **B** để mở bảng Libraries, bấm **Libraries…**
4. Sang tab **Installed**, bấm **Install…** và chọn file `.IntLib` vừa tải.
5. Bấm **Close**. Thư viện hiện trong danh sách của bảng Components, dùng như bình thường.

**Cập nhật phiên bản mới:** tải file `.IntLib` mới ở Releases, chép đè lên file cũ (đóng Altium trước), rồi mở lại Altium.

## Danh sách thư viện

| Thư viện | Symbol | Footprint | Nội dung |
|---|---:|---:|---|
| Resistor | 575 | 29 | Điện trở dán / cắm, trở băng, biến trở, chiết áp, trở nhiệt, varistor |
| Capacitor | 228 | 69 | Tụ dán 0402–1206, tụ gốm, tụ hoá, tụ nhôm, tụ tantalum, tụ xoay |
| IC | 298 | 179 | IC nguồn, vi điều khiển, IC giao tiếp, cảm biến dòng… |
| Jump | 82 | 81 | Jumper / hàng rào 1 và 2 hàng, đực / cái, thẳng / cong |
| Connector | 67 | 112 | Connector FPC, audio, terminal block |
| Component | 56 | 58 | Thạch anh, nút nhấn, công tắc, cầu chì, relay, đế pin, anten, USB, thẻ nhớ, còi, mắt thu IR |
| Led | 52 | 54 | LED đơn, LED 2 màu, LED 7 đoạn |
| Inductor | 29 | 22 | Cuộn cảm, ferrite |
| Diode | 27 | 30 | Diode chỉnh lưu, Schottky, zener, diode cầu, TVS |
| Header | 26 | 38 | Header 2.54 / 3.96 |
| Module | 22 | 24 | LCD, OLED, Arduino, ESP32 / ESP8266, Bluepill, module nguồn, RF / Bluetooth |
| TranFet | 15 | 7 | Transistor, MOSFET, triac |
| General | 15 | 17 | Điện trở / tụ / cuộn cảm dán chung theo kích thước (0201–1210) |
| Terminal | 11 | 11 | USB, khe SIM, jack audio, kẹp loa |

## Tự build từ mã nguồn

Nếu muốn sửa hoặc thêm linh kiện:

1. Clone repo: `git clone https://github.com/khuenguyencreator/Altium-Libraly.git`
2. Mở file `Altium_Lib_by_KhueNguyenCreator.LibPkg` bằng Altium Designer.
3. Sửa các file `.SchLib` / `.PcbLib` cần thiết.
4. Chuột phải vào project → **Compile Integrated Library**. File `.IntLib` được tạo trong thư mục `Project Outputs for Altium_Lib_by_KhueNguyenCreator`.

## Hướng dẫn chi tiết

Hướng dẫn sử dụng Altium từ cơ bản: [Học Altium từ A tới Z cho sinh viên](https://khuenguyencreator.com/hoc-altium-tu-a-toi-z-cho-sinh-vien/)

Gặp lỗi hoặc muốn góp ý linh kiện mới: mở [Issue](https://github.com/khuenguyencreator/Altium-Libraly/issues).

---

## English

A free **Altium Designer** component library: 1503 schematic symbols and 731 PCB footprints (91% with 3D models), focused on parts commonly used in Vietnam. Passive parts use Vietnamese names without diacritics (`Tu` = capacitor, `Dien tro` / `Bien tro` = resistor / potentiometer, `Thach anh` = crystal, `Duc` / `Cai` = male / female).

**Install:** download [`Altium_Lib_by_KhueNguyenCreator.IntLib`](https://github.com/khuenguyencreator/Altium-Libraly/releases/latest/download/Altium_Lib_by_KhueNguyenCreator.IntLib) from Releases, then in Altium open **Components panel → ≡ → File-based Libraries Preferences → Installed → Install…** and select the file.
