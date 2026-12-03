# Altium Library by KhueNguyenCreator

Thư viện linh kiện miễn phí cho **Altium Designer**, gồm các linh kiện hay dùng ở Việt Nam: điện trở, tụ, IC, header, jumper, module, connector…

- **1624 symbol** (schematic, 19 file `.SchLib`) và **757 footprint** (PCB, 13 file `.PcbLib`) chuẩn hoá đặt tên theo **KLC** (`SOIC-8_3.9x4.9mm_P1.27mm`, `R_0805_2012Metric`, `PinHeader_1x04_P2.54mm_Vertical`…)
- **90% footprint có mô hình 3D** (678/757)
- Tách rõ nhóm thư viện tiếng Anh (`Resistor`, `Capacitor`, `Inductor`, `Component`, `Switch`, `IC`…) và nhóm thư viện đặt tên tiếng Việt không dấu theo giá trị cụ thể (`DienTro`, `TuDien`, `CuonCam`, `LinhKien`, `NutNhan`) để dễ tìm, ví dụ `Tu tantalum 47nF 50V 20% DIP5.08`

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

### Thư viện tiếng Anh

| Thư viện | Symbol | Footprint | Nội dung |
|---|---:|---:|---|
| IC | 307 | 179 | IC nguồn, vi điều khiển, IC giao tiếp, audio codec, cảm biến… |
| PinHeader | 82 | 81 | Hàng rào chân đực / cái 2.54mm, 1 và 2 hàng, thẳng / cong (Pin Header & Pin Socket) |
| Connector | 74 | 118 | Connector FPC, audio, quang học (TOSLINK), USB Type-C, MX3.0, terminal block |
| LED | 58 | 56 | LED đơn (0603–3528, 3mm, 5mm), LED 2 màu, RGB, LED 7 đoạn |
| Component | 42 | 81 | Thạch anh, cầu chì / đế cầu chì, đế pin, còi, quang trở, relay, anten, USB, thẻ nhớ |
| Inductor | 34 | 24 | Cuộn cảm SMD / cắm, ferrite bead, cuộn lọc nhiễu chung (common-mode choke) |
| Diode | 28 | 31 | Diode chỉnh lưu, Schottky, zener, diode cầu, TVS |
| Capacitor | 27 | 72 | Tụ không phân cực (0201–1812, gốm cắm, xoay) và tụ phân cực (nhôm SMD B–H, hoá cắm, tantalum A–D) |
| Header | 26 | 38 | Header 2.54 / 3.96 (JST XH, VH, header có rãnh) |
| Switch | 26 | — | Nút nhấn SMD & cắm (6x6, 12x12), công tắc, DIP switch 1–8 bit, keypad 3x4 / 4x4 (footprint ở `Component.PcbLib`) |
| Module | 24 | 27 | LCD, OLED, Arduino, ESP32 / ESP8266, Bluepill, module nguồn, RF / Bluetooth |
| Resistor | 24 | 32 | Điện trở SMD (0201–2512), trở cắm 1/4W–10W, trở băng, biến trở / chiết áp, NTC |
| Transistor | 21 | 7 | BJT (NPN/PNP), MOSFET (SOT-23 `2N7002/AO3400/AO3401`, TO-252/263/220), triac |
| Terminal | 11 | 11 | USB, khe SIM, jack audio, kẹp loa |

### Thư viện tiếng Việt (dùng chung footprint ở các file `.PcbLib` trên)

| Thư viện | Symbol | Nội dung |
|---|---:|---|
| DienTro | 575 | Điện trở dán / cắm theo giá trị cụ thể, trở băng, biến trở, chiết áp, trở nhiệt, varistor |
| TuDien | 228 | Tụ dán 0402–1206, tụ gốm, tụ hoá, tụ nhôm, tụ tantalum, tụ xoay theo giá trị cụ thể |
| LinhKien | 27 | Thạch anh, cầu chì, đế cầu chì, đế pin, pin, anten, còi, khay SIM, mắt thu IR, quang trở, nguồn Hi-Link |
| CuonCam | 6 | Cuộn cảm đặt tên tiếng Việt |
| NutNhan | 4 | Nút nhấn đặt tên tiếng Việt |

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

A free **Altium Designer** component library: 1624 schematic symbols (19 `.SchLib` files) and 757 PCB footprints (13 `.PcbLib` files, KLC naming convention, 90% with 3D models), focused on parts commonly used in Vietnam. English-named libraries (`IC`, `PinHeader`, `Connector`, `Resistor`, `Capacitor`, `Switch`, `Transistor`, `LED`, etc.) provide a complete standalone English component set, while value-specific Vietnamese-named parts are separated into `DienTro`, `TuDien`, `CuonCam`, `LinhKien`, and `NutNhan`.

**Install:** download [`Altium_Lib_by_KhueNguyenCreator.IntLib`](https://github.com/khuenguyencreator/Altium-Libraly/releases/latest/download/Altium_Lib_by_KhueNguyenCreator.IntLib) from Releases, then in Altium open **Components panel → ≡ → File-based Libraries Preferences → Installed → Install…** and select the file.
