# Altium Library by KhueNguyenCreator

Thư viện linh kiện miễn phí cho **Altium Designer**, gồm các linh kiện hay dùng ở Việt Nam: **1886 symbol** (19 file `.SchLib`) và **880 footprint** (13 file `.PcbLib`). Tên footprint theo chuẩn **KLC**. Mọi linh kiện vật lý đều có mô hình 3D STEP nhúng sẵn.

## Tải về

File thư viện đã đóng gói sẵn (`.IntLib`, khoảng 116 MB) nằm ở mục **Releases**:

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

## Sử dụng

### Tìm linh kiện

Trong bảng **Components**, chọn thư viện `Altium_Lib_by_KhueNguyenCreator.IntLib` (hoặc **All**), rồi gõ vào ô tìm kiếm. Có thể tìm theo:

| Cách tìm | Ví dụ |
|---|---|
| Mã linh kiện | `AMS1117`, `ESP32-S3`, `STM32F103`, `W25Q128` |
| Tiếng Anh | `fuse`, `varistor`, `crystal`, `buzzer` |
| Tiếng Việt có dấu | `cầu chì`, `chống sét`, `thạch anh`, `còi` |
| Tiếng Việt không dấu (tắt Unikey) | `cau chi`, `chong set`, `lo vit`, `chiet ap don 10K` |
| Tên footprint | `SOIC-8`, `0805`, `TO-220`, `PinHeader_1x04` |

### Đặt linh kiện

- Kéo linh kiện từ bảng Components vào schematic, hoặc nhấp đúp để đặt.
- Footprint và mô hình 3D đã được gắn sẵn. Khi **Update PCB**, linh kiện mang theo footprint tương ứng.
- Trên PCB, nhấn phím **3** để xem 3D, phím **2** để quay về 2D.

### Đọc tên footprint (KLC)

```
SOIC-8_3.9x4.9mm_P1.27mm          vỏ SOIC 8 chân, thân 3.9 × 4.9 mm, bước chân 1.27 mm
R_0805_2012Metric                 điện trở cỡ 0805 (2.0 × 1.2 mm)
PinHeader_1x04_P2.54mm_Vertical   hàng rào 1 hàng 4 chân, bước 2.54 mm, cắm thẳng
```

### Chọn thư viện tiếng Anh hay tiếng Việt

- **Thư viện tiếng Anh**: mỗi symbol là một loại linh kiện chung (ví dụ điện trở 0805). Bạn tự điền giá trị trong thuộc tính **Comment** / **Value**.
- **Thư viện tiếng Việt**: mỗi symbol đã có sẵn giá trị cụ thể (ví dụ điện trở 0805 10K). Đặt vào là có giá trị, không cần sửa.

Cả hai nhóm dùng chung footprint ở các file `.PcbLib`.

## Cây thư viện

```
Altium_Lib_by_KhueNguyenCreator.IntLib
│
├── Thư viện tiếng Anh                         symbol / footprint
│   ├── IC ......................................... 362 / 220
│   │   ├── Nguồn: 78xx/79xx, AMS1117, HT7333, LM2596, XL4015, MP1584, TPS5430, TPS63020, CH224K (USB-PD)
│   │   ├── Sạc & BMS: TP4056, TP5100, IP5306, DW01A, BQ76920
│   │   ├── MCU: STM32 F1/F3/F4/G0/G4/H7, ESP32/S3/C3, RP2040, RP2350, CH32V003, AVR, PIC16, 8051
│   │   ├── Giao tiếp: CH340, CP2102N, FT232, MAX485, ADM2483, TJA1050, ISO1050, W5500, LAN8720
│   │   ├── Cách ly & opto: PC817, 6N137, MOC3021, TLP281, ADuM1201, ISO7741
│   │   ├── Driver: L293D, TB6612, DRV8833, DRV8871, TMC2209, IR2110, UCC27524, ULN2803
│   │   ├── Bộ nhớ & RTC: W25Q128, AT24C256, DS3231, PCF8563
│   │   ├── LED/IO: TM1637/38, MAX7219, PCF8574, MCP23017, 74HCxx
│   │   └── Cảm biến & audio: SHT30, BME280, AHT20, ICM-42688, VL53L0X, INA219/226, ADS1115, HX711, MAX98357A, INMP441
│   ├── Connector .................................. 110 / 126
│   │   └── Domino (KF301, KF142, EDG 5.08…), XT30/XT60, JST SH/ZH/PH/XH, PicoBlade, FPC, USB Type-C, IDC/SWD, RJ45, audio
│   ├── PinHeader ................................... 88 / 88
│   │   └── Hàng rào đực / cái 2.54 mm, 1–2 hàng, thẳng / cong / SMD
│   ├── LED ......................................... 82 / 62
│   │   └── LED đơn (0603–3528, 3 mm, 5 mm), IR, 2 màu, RGB, WS2812B / SK6812, LED thanh, LED 7 đoạn
│   ├── Component ................................... 79 / 113
│   │   └── Thạch anh, OSC, cầu chì, PTC, GDT, đế pin, còi, mic, LDR, DHT11/22, relay, SSR, anten, MicroSD, lỗ vít, Test Point, Fiducial
│   ├── Diode ....................................... 54 / 33
│   │   └── Chỉnh lưu, 1N4148, Schottky, Zener, TVS (SMAJ/SMBJ/SMCJ), ESD (USBLC6), cầu diode
│   ├── Capacitor ................................... 43 / 80
│   │   └── MLCC 0201–1812, gốm, Film, tụ an toàn X2/Y, siêu tụ, nhôm SMD, hoá cắm, tantalum
│   ├── Inductor .................................... 41 / 26
│   │   └── Chip 0402–1210, Ferrite Bead, cuộn nguồn SMD, cuộn cắm, Common-Mode Choke
│   ├── Resistor .................................... 39 / 38
│   │   └── SMD 0201–2512, Shunt, trở cắm, trở băng, chiết áp / trimmer, NTC, Varistor
│   ├── Transistor .................................. 38 / 9
│   │   └── BJT (C1815, S8050, 2N3904, BD139, TIP41C…), MOSFET, IGBT, SCR, Triac
│   ├── Module ...................................... 36 / 36
│   │   └── LCD, OLED, TFT, Arduino, ESP32/ESP8266, Bluepill, DFPlayer, A4988/DRV8825, LoRa, GPS, 4G, Hi-Link
│   ├── Switch ...................................... 31 / —   (footprint ở Component.PcbLib)
│   │   └── Nút nhấn, công tắc gạt, hành trình, Rocker, DIP switch, Encoder EC11, Keypad
│   ├── Header ...................................... 30 / 38
│   │   └── JST XH / VH 2P–12P, Header 2.54 ngang
│   └── Terminal .................................... 11 / 11
│       └── USB-A, khe SIM, RCA, jack 6.35 mm, F-Type, RJ45 có biến áp, kẹp dây loa
│
└── Thư viện tiếng Việt (có giá trị sẵn)          symbol
    ├── DienTro ......................................... 575
    ├── TuDien .......................................... 228
    ├── LinhKien ......................................... 29
    ├── CuonCam ........................................... 6
    └── NutNhan ........................................... 4
```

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

A free **Altium Designer** component library: 1886 schematic symbols and 880 PCB footprints (KLC naming, embedded 3D STEP models for every physical part), focused on parts commonly used in Vietnam. Search the Components panel by part number, English keyword, or Vietnamese (with or without diacritics).

**Install:** download [`Altium_Lib_by_KhueNguyenCreator.IntLib`](https://github.com/khuenguyencreator/Altium-Libraly/releases/latest/download/Altium_Lib_by_KhueNguyenCreator.IntLib) from Releases, then in Altium open **Components panel → ≡ → File-based Libraries Preferences → Installed → Install…** and select the file.
