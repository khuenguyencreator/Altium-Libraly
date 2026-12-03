# Altium Library by KhueNguyenCreator

Thư viện linh kiện miễn phí cho **Altium Designer**, gồm các linh kiện hay dùng ở Việt Nam: điện trở, tụ, IC, header, jumper, module, connector…

- **1755 symbol** (schematic, 19 file `.SchLib`) và **815 footprint** (PCB, 13 file `.PcbLib`) chuẩn hoá đặt tên theo **KLC** (`SOIC-8_3.9x4.9mm_P1.27mm`, `R_0805_2012Metric`, `PinHeader_1x04_P2.54mm_Vertical`…)
- **100% linh kiện vật lý có mô hình 3D STEP nhúng sẵn** (799/815 footprint — 98% toàn thư viện; 16 footprint còn lại là lỗ vít, điểm đo SMD, cầu hàn, fiducial và anten mạch in)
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
| IC | 273 | 180 | IC nguồn (78xx/79xx, AMS1117, LM2596/2576, MT3608…), MCU (STM32, STM8, ESP32/8266, AVR, 8051), giao tiếp (CH340, CP2102N, FT232, MAX485, LAN8720), Op-Amp, ADC/DAC, cách ly… |
| Connector | 105 | 121 | Domino / terminal block đủ số chân (KF301, KF142, EDG 5.08, HT3.96, KF7.62), JST PH/XH/ZH, PicoBlade, FPC, USB Type-C (6P/16P/24P), IDC/SWD, RJ45, audio, TOSLINK |
| PinHeader | 88 | 88 | Hàng rào chân đực / cái 2.54mm, 1 và 2 hàng, cắm thẳng / cong & dán SMD |
| LED | 81 | 61 | LED đơn (0603–3528, 3mm, 5mm), LED hồng ngoại (IR), LED 2 màu, RGB, WS2812B / SK6812, LED thanh 10 đoạn, LED 7 đoạn (Anode & Cathode chung) |
| Component | 73 | 108 | Thạch anh, cầu chì / PTC / đế 5x20, đế pin (CR1220, CR2032, 18650, 9V), còi THT/SMD, mic, LDR, IR, relay, anten, MicroSD, USB, lỗ vít M2–M4, Test Point, Solder Jumper, Fiducial |
| Diode | 48 | 33 | Diode chỉnh lưu, xung nhanh, Schottky, Zener (THT & SOD-123/323), TVS 1 & 2 chiều (SMAJ/SMBJ/SMCJ), ESD (SOT-23 / USBLC6), cầu diode 1A–35A |
| Capacitor | 42 | 79 | Tụ MLCC (0201–1812), gốm cắm, tụ xoay, tụ Film hộp (P5–P15mm), tụ an toàn lọc nguồn AC (X2, Y1/Y2), tụ nhôm SMD (B–H), hoá cắm (D3–D30mm), tantalum (A–D, THT) |
| Inductor | 41 | 26 | Cuộn cảm chip (0402–1210), Ferrite Bead (0402–1206), cuộn nguồn SMD bọc từ, cuộn cắm vạch / trụ / xuyến, cuộn lọc nhiễu chung (Common-Mode Choke) |
| Resistor | 37 | 36 | Điện trở SMD (0201–2512), trở Shunt 2512, trở cắm 1/4W–50W, trở băng, chiết áp / trimmer, NTC (SMD & cắm), Varistor chống sét MOV (07D/10D/14D) |
| Switch | 31 | — | Nút nhấn SMD & cắm (thẳng / ngang), công tắc gạt SPDT/DPDT, công tắc hành trình, Rocker, DIP switch 1–8 bit, Rotary Encoder EC11, Keypad 3x4 / 4x4 (footprint ở `Component.PcbLib`) |
| Header | 30 | 38 | Header có rãnh khóa 2.54 / 3.96 (JST XH 2P–12P, JST VH 2P–12P, Header 2.54 ngang) |
| Transistor | 28 | 7 | BJT NPN/PNP (TO-92, SOT-23 BEC/ECB), MOSFET kênh N & P (SOT-23, SOIC-8, TO-252, TO-263, TO-220, TO-247), IGBT, SCR (Thyristor), Triac (TO-92, TO-252, TO-220) |
| Module | 27 | 27 | LCD, OLED, TFT, Arduino, ESP32 / ESP8266, Bluepill, NanoPi, DFPlayer, nguồn DC-DC & AC-DC Hi-Link HLK-5M05, RF / Bluetooth |
| Terminal | 11 | 11 | USB Type-A đứng, khe SIM, jack RCA (AV), jack audio 6.35mm, F-Type, RJ45 có biến áp, kẹp dây loa |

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

A free **Altium Designer** component library: 1755 schematic symbols (19 `.SchLib` files) and 815 PCB footprints (13 `.PcbLib` files, KLC naming convention, 98% / 100% of physical packages with embedded 3D STEP models), focused on parts commonly used in Vietnam. English-named libraries (`IC`, `Connector`, `PinHeader`, `LED`, `Component`, `Diode`, `Capacitor`, `Inductor`, `Resistor`, `Switch`, `Header`, `Transistor`, `Module`, `Terminal`) provide a complete standalone English component set, while value-specific Vietnamese-named parts are separated into `DienTro`, `TuDien`, `CuonCam`, `LinhKien`, and `NutNhan`.

**Install:** download [`Altium_Lib_by_KhueNguyenCreator.IntLib`](https://github.com/khuenguyencreator/Altium-Libraly/releases/latest/download/Altium_Lib_by_KhueNguyenCreator.IntLib) from Releases, then in Altium open **Components panel → ≡ → File-based Libraries Preferences → Installed → Install…** and select the file.
