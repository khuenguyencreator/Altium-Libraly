# Altium Library by KhueNguyenCreator

Thư viện linh kiện miễn phí cho **Altium Designer**, gồm các linh kiện hay dùng ở Việt Nam: điện trở, tụ, IC, header, jumper, module, connector…

- **1886 symbol** (schematic, 19 file `.SchLib`) và **880 footprint** (PCB, 13 file `.PcbLib`) chuẩn hoá đặt tên theo **KLC** (`SOIC-8_3.9x4.9mm_P1.27mm`, `R_0805_2012Metric`, `PinHeader_1x04_P2.54mm_Vertical`…)
- **100% linh kiện vật lý có mô hình 3D STEP nhúng sẵn** (864/880 footprint — 98,2% toàn thư viện; 16 footprint còn lại là lỗ vít, điểm đo SMD, cầu hàn, fiducial và anten mạch in)
- **Hỗ trợ tra cứu song ngữ 3 chiều trên cả 19 thư viện:** tìm kiếm trong bảng *Components* của Altium bằng **tiếng Anh** (`fuse`, `varistor`, `can`), **tiếng Việt có dấu** (`cầu chì`, `chống sét`) hoặc **tiếng Việt không dấu khi tắt Unikey** (`cau chi`, `chong set`, `lo vit`, `Chiet Ap Don 10K`, `Tu Tantalum 47nF 50V 20% DIP5.08`) đều lọc ra ngay lập tức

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
| IC | 362 | 220 | Nguồn (78xx/79xx, AMS1117, HT7333, LM2596, XL4015/6009, MC34063, TL494, SG3525, UC3842, DW01A), MCU (STM32F1/F3/F4/G0, ESP32/S3/C3, RP2040, AVR/ATtiny, PIC16, 8051), giao tiếp (CH340, CP2102N, FT232, MAX485, CAN TJA1050/SN65HVD230, W5500, LAN8720), LED/IO (TM1637/38, MAX7219, PCF8574, MCP23017), 74HCxx, Op-Amp/Audio, L293D/TB6612/IR2110, Opto (PC817/814, 6N137, MOC3021/63), cảm biến (SHT30, BME280)… |
| Connector | 110 | 126 | Domino đủ số chân (KF301, KF142, EDG 5.08, HT3.96, KF7.62), giắc pin LiPo (XT30, XT60), JST SH 1.0 (Qwiic) / ZH 1.5 / PH 2.0 / XH 2.5, PicoBlade, FPC, USB Type-C (6P/16P/24P), IDC/SWD, RJ45, audio, TOSLINK |
| PinHeader | 88 | 88 | Hàng rào chân đực / cái 2.54mm, 1 và 2 hàng, cắm thẳng / cong & dán SMD |
| LED | 82 | 62 | LED đơn (0603–3528, 3mm, 5mm), LED hồng ngoại (IR), LED 2 màu, RGB, WS2812B / SK6812, LED thanh 10 đoạn, LED 7 đoạn (Anode & Cathode chung) |
| Component | 79 | 113 | Thạch anh & bộ dao động chủ động OSC (3225/5032), cầu chì / PTC / GDT / đế 5x20, đế pin (CR1220, CR2032, 18650, 9V), còi, mic, LDR, IR, DHT11/22, relay cơ & bán dẫn SSR (G3MB-202P), anten, MicroSD, USB, lỗ vít M2–M4, Test Point, Solder Jumper, Fiducial |
| Diode | 54 | 33 | Diode chỉnh lưu, xung nhanh (1N4148, BAV99), Schottky đơn & kép (SS14–SS54, BAT54/C/A/S), Zener (THT & SOD-123/323), TVS 1 & 2 chiều (SMAJ/SMBJ/SMCJ, SM712 RS485), ESD (SOT-23 / USBLC6), cầu diode 1A–35A |
| Capacitor | 43 | 80 | Tụ MLCC (0201–1812), gốm cắm, tụ xoay, tụ Film hộp (P5–P15mm), tụ an toàn AC (X2, Y1/Y2), siêu tụ điện 5.5V (Supercapacitor), nhôm SMD (B–H), hoá cắm (D3–D30mm), tantalum (A–D, THT) |
| Inductor | 41 | 26 | Cuộn cảm chip (0402–1210), Ferrite Bead (0402–1206), cuộn nguồn SMD bọc từ, cuộn cắm vạch / trụ / xuyến, cuộn lọc nhiễu chung (Common-Mode Choke) |
| Resistor | 39 | 38 | Điện trở SMD (0201–2512), trở Shunt 2512, trở cắm 1/4W–50W, trở băng (4x0402, 4x0603, SIP-7/9), chiết áp / trimmer (3296, RM065, SMD 3x3mm), NTC (SMD & cắm), Varistor MOV (07D/10D/14D) |
| Transistor | 38 | 9 | BJT NPN/PNP (C1815/A1015, S8050/8550, 2N3904/3906, BC817/807, BD139/140, TIP41C/42C/122), MOSFET đơn & kép (SOT-23, TSSOP-8 FS8205A, SOIC-8, TO-252, TO-263, TO-220, TO-247), IGBT, SCR, Triac |
| Module | 36 | 36 | LCD, OLED, TFT, Arduino, ESP32 / ESP8266, Bluepill, NanoPi, DFPlayer, driver bước A4988 / DRV8825, LoRa Ra-02, GPS NEO-6M, 4G LTE SIMCom A7680C, nguồn DC-DC & AC-DC Hi-Link HLK-5M05 / HLK-PM01 / HLK-10M05, Bluetooth |
| Switch | 31 | — | Nút nhấn SMD & cắm (thẳng / ngang), công tắc gạt SPDT/DPDT, công tắc hành trình, Rocker, DIP switch 1–8 bit, Rotary Encoder EC11, Keypad 3x4 / 4x4 (footprint ở `Component.PcbLib`) |
| Header | 30 | 38 | Header có rãnh khóa 2.54 / 3.96 (JST XH 2P–12P, JST VH 2P–12P, Header 2.54 ngang) |
| Terminal | 11 | 11 | USB Type-A đứng, khe SIM, jack RCA (AV), jack audio 6.35mm, F-Type, RJ45 có biến áp, kẹp dây loa |

### Thư viện tiếng Việt (dùng chung footprint ở các file `.PcbLib` trên)

| Thư viện | Symbol | Nội dung |
|---|---:|---|
| DienTro | 575 | Điện trở dán / cắm theo giá trị cụ thể, trở băng, biến trở tinh chỉnh, chiết áp đơn / đôi, trở nhiệt NTC |
| TuDien | 228 | Tụ dán 0402–1206, tụ gốm, tụ hoá, tụ nhôm, tụ tantalum, tụ xoay theo giá trị cụ thể |
| LinhKien | 29 | Thạch anh (2P, 3P, 4P 2520/3225/5032), cầu chì, đế cầu chì 5x20, đế pin, pin, anten, còi, khay SIM, mắt thu IR, quang trở, nguồn Hi-Link |
| CuonCam | 6 | Cuộn cảm dán / cắm và cuộn lọc nhiễu chung UU9.8 đặt tên tiếng Việt |
| NutNhan | 4 | Nút nhấn dán (3x6, 6x6) và cắm (6x6, 12x12) đặt tên tiếng Việt |

## Gói 4 (2026) · Linh kiện nhúng, AI/IoT, nguồn USB-PD và cảm biến

| Nhóm | Mã mới |
|---|---|
| Vi điều khiển | `CH32V003F4P6`, `CH32V003J4M6`, `CH32X035G8U6`, `STM32G431CBU6`, `STM32H743VIT6` |
| Mô-đun RF | `ESP32-C6-WROOM-1-N8`, `ESP32-C3-MINI-1`, `ESP32-S3-MINI-1` |
| Nguồn và đo công suất | `CH224K`, `IP5306`, `TP5100`, `MP1584EN`, `TPS5430DDA`, `INA219AIDCNR`, `INA226AIDGSR` |
| Âm thanh và cảm biến | `MAX98357AETE+T`, `INMP441`, `ICM-42688-P`, `VL53L0X`, `AHT20`, `ADS1115IDGSR`, `HX711` |
| LED | `WS2812B-2020` |

Gói 4 bổ sung **23 symbol và 22 footprint**. `INA226AIDGSR` và `ADS1115IDGSR` dùng chung footprint VSSOP-10. `TP4056`, `MT3608` và `MPU-6050` đã có trong thư viện. Mỗi symbol mới có mô tả tiếng Anh, tiếng Việt có dấu, tiếng Việt không dấu và tham số `Datasheet`.

Các footprint mới có STEP nhúng có màu. Mô hình mô-đun RF lấy từ Espressif. Một số land pattern và mô hình vỏ tiêu chuẩn dùng dữ liệu KiCad. [Espressif KiCad Libraries](https://github.com/espressif/kicad-libraries) · [KiCad Libraries](https://www.kicad.org/libraries/)

`validate_library` báo 0 lỗi trên 6 thư viện đã cập nhật. Trong 38 cảnh báo, 35 đã có từ trước và 3 phát sinh từ các vùng hàn GND dùng chung số chân theo land pattern của Espressif, tương ứng chân 29, 49 và 61. Script kiểm định đọc lại symbol, footprint và STEP nhúng, rồi dựng ảnh 2560 × 1440. [scripts/verify_goi4.py](scripts/verify_goi4.py)

## Gói 5 (2026) · Cách ly công nghiệp, driver động cơ, BMS và bộ nhớ/RTC

| Nhóm | Mã mới |
|---|---|
| Giao tiếp cách ly và đệm dòng | `ISO1050DUBR`, `ADM2483BRWZ`, `ADUM1201ARZ`, `ISO7741DWR`, `ULN2803ADWR`, `TLP281-4` |
| Driver động cơ và MOSFET | `TMC2209-LA`, `DRV8833PWPR`, `DRV8871DDAR`, `UCC27524DR` |
| Nguồn và BMS | `SY8089AAAC`, `AP2112K-3.3TRG1`, `TLV75533PDBVR`, `TPS63020DSJR`, `BQ7692003PWR` |
| Flash, EEPROM, RTC và MCU | `W25Q128JVSIQ`, `AT24C256C-SSHL-T`, `DS3231SN`, `PCF8563T`, `RP2350A` |
| Mô-đun AC/DC | `HLK-PM01`, `HLK-10M05` |

Gói 5 bổ sung **22 symbol, 17 footprint KLC và 17 mô hình STEP màu nhúng**. Các symbol chia sẻ footprint khi dùng cùng land pattern. `IR2104S` và `MCP4725A0T-E/CH` đã có trong kho. `STM32F407VET6` đã được khai báo là mã thay thế trong mục `IC_STM32F407VGT6`. Các mã đặt hàng `W25Q128JVSIQ`, `DS3231SN` và `ULN2803ADWR` có mục riêng để tra cứu theo mã hãng.

Pinout và land pattern dựa trên datasheet. Hi-Link dùng bản vẽ cơ khí V2.8 cho `HLK-PM01` và V1.8 cho `HLK-10M05`. STEP của hai mô-đun thể hiện hình học từ mặt PCB trở lên. Kích thước lỗ và vị trí chân xuyên lỗ được lưu trong footprint. [Hi-Link 3 W V2.8](https://hilinkpower.com/Uploads/ProductClass/rj1rtkksoadx5.pdf) · [Hi-Link 10 W V1.8](https://hilinkpower.com/Uploads/ProductClass/73r68cwgo926k.pdf)

`validate_library` báo **0 lỗi, 0 cảnh báo mới** trên bốn thư viện cập nhật. Cả 17 STEP có màu và `Zmin ≥ 0`. Mô tả của symbol, footprint và liên kết footprint có đủ tiếng Anh, tiếng Việt có dấu và tiếng Việt không dấu, tối đa 256 ký tự. Script kiểm định đọc lại dữ liệu và vẽ ảnh 2560 × 1440. [scripts/verify_goi5.py](scripts/verify_goi5.py)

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

A free **Altium Designer** component library: 1886 schematic symbols (19 `.SchLib` files with bilingual EN/VI search descriptions) and 880 PCB footprints (13 `.PcbLib` files, KLC naming convention, 864/880 footprints (98.2%) and 100% of physical packages with embedded STEP models), focused on parts commonly used in Vietnam. English-named libraries (`IC`, `Connector`, `PinHeader`, `LED`, `Component`, `Diode`, `Capacitor`, `Inductor`, `Resistor`, `Transistor`, `Module`, `Switch`, `Header`, `Terminal`) provide a complete standalone English component set, while value-specific Vietnamese-named parts are separated into `DienTro`, `TuDien`, `CuonCam`, `LinhKien`, and `NutNhan`.

**Install:** download [`Altium_Lib_by_KhueNguyenCreator.IntLib`](https://github.com/khuenguyencreator/Altium-Libraly/releases/latest/download/Altium_Lib_by_KhueNguyenCreator.IntLib) from Releases, then in Altium open **Components panel → ≡ → File-based Libraries Preferences → Installed → Install…** and select the file.
