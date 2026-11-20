#!/usr/bin/env python3
"""Dựng file P&L Kỳ 1 (lean) cho IEC Dialogues. Đơn vị: đồng (VND)."""
import datetime as dt
import sys

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

OUT = sys.argv[1]

FONT = "Arial"
BLUE = Font(name=FONT, color="0000FF")
BLACK = Font(name=FONT, color="000000")
GREEN = Font(name=FONT, color="008000")
BOLD = Font(name=FONT, bold=True)
TITLE = Font(name=FONT, bold=True, size=13)
HDR = Font(name=FONT, bold=True, color="FFFFFF")
HDR_FILL = PatternFill("solid", fgColor="1F3864")
SEC_FILL = PatternFill("solid", fgColor="D9E1F2")
KEY_FILL = PatternFill("solid", fgColor="FFFF00")
TOT_FILL = PatternFill("solid", fgColor="F2F2F2")
THIN = Side(style="thin", color="BFBFBF")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")
VND = '#,##0;(#,##0);"-"'
PCT = '0.0%;(0.0%);"-"'
NUM = '#,##0.0;(#,##0.0);"-"'
INT = '#,##0;(#,##0);"-"'
DATE = "dd/mm/yyyy"

wb = Workbook()


def style_range(ws, rng, font=None, fill=None, fmt=None, border=BOX, align=None):
    for row in ws[rng]:
        for c in row:
            if font:
                c.font = font
            if fill:
                c.fill = fill
            if fmt:
                c.number_format = fmt
            if border:
                c.border = border
            if align:
                c.alignment = align


def header(ws, row, labels):
    for i, lab in enumerate(labels, start=1):
        c = ws.cell(row=row, column=i, value=lab)
        c.font = HDR
        c.fill = HDR_FILL
        c.alignment = Alignment(wrap_text=True, vertical="center")
        c.border = BOX


def widths(ws, ws_widths):
    for i, w in enumerate(ws_widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w


# ---------------------------------------------------------------- HUONG_DAN
ws0 = wb.active
ws0.title = "HUONG_DAN"
lines = [
    ("IEC Dialogues Kỳ 1 · P&L lean và dòng tiền · bản 1 · 20/11/2026", TITLE),
    ("Đơn vị tiền: đồng (VND). Giá chưa gồm thuế GTGT, trừ khi ghi khác.", BLACK),
    ("", BLACK),
    ("CÁCH DÙNG", BOLD),
    ("1. Chỉ sửa ô chữ XANH DƯƠNG (số nhập tay). Ô nền VÀNG là giả định chính cần anh xác nhận.", BLACK),
    ("2. Ô chữ đen là công thức; ô chữ xanh lá lấy số từ sheet khác. Không gõ đè lên hai loại này.", BLACK),
    ("3. Quy mô (số khách, số bàn), doanh thu, thuế suất, dự phòng: sheet GIA_DINH.", BLACK),
    ("4. Đơn giá, số lượng từng hạng mục, ngày chi, hệ số phương án Gọn: sheet CHI_TIET.", BLACK),
    ("5. Xem kết quả: PL (P&L), KICH_BAN (độ nhạy), DONG_TIEN (tiền vào ra theo ngày), HIEN_VAT (đóng góp ngoài P&L).", BLACK),
    ("", BLACK),
    ("NHÃN TRẠNG THÁI SỐ LIỆU (cột 'Trạng thái' ở CHI_TIET)", BOLD),
    ("[ĐTN] đã thống nhất (lời anh hoặc QĐ) · [DK] dữ kiện có nguồn · [GĐ] giả định, cần báo giá hoặc xác nhận · [ĐX] đề xuất lean của BEA", BLACK),
    ("", BLACK),
    ("CĂN CỨ", BOLD),
    ("Lời anh 20/11/2026: doanh thu Gentech 50 tr + OneAI 5 tr (bàn startup); SIHUB + sân khấu + âm thanh + ánh sáng 7–10 tr cho cả 2 ngày; có thù lao diễn giả; Benson Hunt tài trợ quà cho diễn giả và khách (hiện vật), không gồm thù lao.", BLACK),
    ("QD-IEC-DIALOGUES-001 v3 (giá gói, chưa VAT) · -008 (ký và thanh toán trước 25/11) · -010 (agenda, giờ có mặt, networking 17:00–18:00) · -012 (vai trò đối tác, SIHUB, diễn giả, phương án A backdrop).", BLACK),
    ("Kế hoạch phối hợp SIHUB 16/11 (lầu 2 Day 1; lầu 8 Day 2) · Script Day 1 bản 1.4, Day 2 bản 1.2 · Hợp đồng tài trợ Gentech v4 (20/11, chưa ký) · NHAT_KY 16/11: Day 2 ghi 3 bàn.", BLACK),
    ("Financial Plan Kỳ 1 v0.4 (04/10): giá tham khảo thị trường TP.HCM dùng làm mốc so sánh và tính phần tiết kiệm.", BLACK),
    ("", BLACK),
    ("CHƯA TÍNH (xem sheet PL, mục Ghi nhớ, và file 02 mục 13)", BOLD),
    ("Phí quản lý Viện trên doanh thu (đang để 0%) · Thuế TNDN trên thặng dư · Lương nhân sự IEC · Khấu trừ VAT đầu vào.", BLACK),
]
for i, (txt, f) in enumerate(lines, start=1):
    c = ws0.cell(row=i, column=1, value=txt)
    c.font = f
    c.alignment = Alignment(wrap_text=True, vertical="top")
ws0.column_dimensions["A"].width = 140
legend_row = len(lines) + 2
ws0.cell(row=legend_row, column=1, value="Ví dụ ô nhập: 10,000,000").font = BLUE
ws0.cell(row=legend_row + 1, column=1, value="Ví dụ giả định chính: 0.0%").font = BLUE
ws0.cell(row=legend_row + 1, column=1).fill = KEY_FILL

# ---------------------------------------------------------------- GIA_DINH
ws1 = wb.create_sheet("GIA_DINH")
ws1["A1"] = "GIẢ ĐỊNH ĐẦU VÀO"
ws1["A1"].font = TITLE
header(ws1, 3, ["Mã", "Giả định", "Giá trị", "Đơn vị", "Trạng thái", "Nguồn / ghi chú"])
G = {}  # key -> cell address on GIA_DINH
rows = [
    ("SEC", "DOANH THU (chưa VAT)"),
    ("rev_gentech", "Gentech (GenbookAI) · gói Đồng hành trọn kỳ", 50_000_000, "đ", "[ĐTN]",
     "Lời anh 20/11; QD-001 v3; HĐ tài trợ Gentech v4 ngày 20/11, CHƯA KÝ, hạn thanh toán 25/11", True),
    ("rev_oneai", "OneAI · Suất startup (bàn Demo Day 1)", 5_000_000, "đ", "[ĐTN]",
     "Lời anh 20/11 (trả lời câu hỏi BEA); giá Suất startup theo QD-001 v3. Chưa thấy hợp đồng trên Drive", True),
    ("SEC", "THUẾ, PHÍ, DỰ PHÒNG"),
    ("vat", "Thuế suất GTGT trên tiền tài trợ", 0.10, "%", "[GĐ]",
     "Giá gói ghi 'chưa VAT' (QD-001 v3). Cách ghi VAT và tư cách IEC khi nhận doanh thu còn MỞ (Financial Plan v0.4 §12 #9)", False),
    ("vien_fee", "Phí quản lý Viện trích trên doanh thu", 0.0, "%", "[GĐ]",
     "Chưa có dữ liệu. Nếu Viện trích, kết quả giảm tương ứng (xem KICH_BAN)", True),
    ("contingency", "Dự phòng trên chi phí trực tiếp", 0.10, "%", "[ĐX]",
     "Commercial Plan v0.3 dùng D = 10% × C", True),
    ("pit", "Thuế TNCN khấu trừ trên thù lao từ 2 tr/lần", 0.10, "%", "[DK]",
     "Khấu trừ 10% với khoản chi cho cá nhân không ký HĐLĐ từ 2.000.000 đ/lần; nằm trong thù lao gộp, không làm tăng chi phí", False),
    ("SEC", "QUY MÔ DAY 1 · 02/12 · lầu 2 SIHUB"),
    ("d1_dn", "Doanh nghiệp tham dự mục tiêu", 100, "DN", "[ĐTN]", "QD-IEC-DIALOGUES-003", False),
    ("d1_ppl_per_dn", "Số người mỗi doanh nghiệp", 1.2, "người/DN", "[GĐ]", "QD-003: mỗi DN cử 1–2 người", False),
    ("d1_show", "Tỉ lệ người đăng ký có mặt", 0.80, "%", "[GĐ]",
     "Sự kiện miễn phí thường 60–80%. Dùng 80% để không thiếu đồ ăn uống", True),
    ("d1_guests_vip", "Diễn giả, người điều phối, đối tác, khách mời", 15, "người",
     "[GĐ]", "5 diễn giả và điều phối; Gentech 3; OneAI 2; SIHUB 2; SVF, SCTV 3", False),
    ("d1_iec", "Nhân sự IEC tại chỗ", 5, "người", "[ĐX]",
     "Trưởng chương trình, MC, vận hành vote/slide, hậu cần, điều phối khu Demo", False),
    ("d1_ctv", "Cộng tác viên (sinh viên) Day 1", 6, "người", "[ĐX]",
     "3 check-in và phát quà; 2 hỗ trợ QR trong hội trường; 1 chụp ảnh", False),
    ("SEC", "QUY MÔ DAY 2 · 16/12 · lầu 8 SIHUB"),
    ("d2_tables", "Số bàn mentoring", 3, "bàn", "[ĐTN]", "NHAT_KY 16/11: anh chốt Day 2 ghi 3 bàn; Đề xuất 2.2 trang 9", True),
    ("d2_dn_per_table", "Doanh nghiệp mỗi bàn (tính mức trần)", 8, "DN/bàn", "[DK]", "Script Day 2 bản 1.2: 6–8 DN mỗi bàn", False),
    ("d2_guests_vip", "Đối tác, khách mời Day 2", 5, "người", "[GĐ]", "Gentech 2; SIHUB 2; SVF 1", False),
    ("d2_iec_other", "Nhân sự IEC ngoài facilitator", 2, "người", "[ĐX]", "Trưởng chương trình; hậu cần và check-in", False),
    ("d2_ctv", "Cộng tác viên Day 2", 3, "người", "[ĐX]", "2 check-in, hướng dẫn; 1 chụp ảnh", False),
    ("SEC", "SỐ TÍNH TOÁN (công thức, không sửa)"),
    ("d1_reg_ppl", "Người đăng ký Day 1", "=ROUND({d1_dn}*{d1_ppl_per_dn},0)", "người", "", "", False),
    ("d1_att_ppl", "Khách doanh nghiệp có mặt Day 1", "=ROUND({d1_reg_ppl}*{d1_show},0)", "người", "", "", False),
    ("d1_att_dn", "Doanh nghiệp có mặt Day 1", "=ROUND({d1_dn}*{d1_show},0)", "DN", "", "", False),
    ("d1_pax", "Suất ăn uống Day 1 (khách + diễn giả, đối tác + đội)",
     "={d1_att_ppl}+{d1_guests_vip}+{d1_iec}+{d1_ctv}", "suất", "", "", False),
    ("d2_dn", "Doanh nghiệp Day 2", "={d2_tables}*{d2_dn_per_table}", "DN", "", "", False),
    ("d2_pax", "Suất ăn uống Day 2", "={d2_dn}+{d2_tables}*2+{d2_guests_vip}+{d2_iec_other}+{d2_ctv}", "suất", "",
     "DN + mỗi bàn 1 Lead Mentor, 1 facilitator IEC + khách + đội", False),
    ("SEC", "MỐC TIỀN VÀO"),
    ("date_pay", "Hạn ký và thanh toán của nhà tài trợ", dt.date(2026, 11, 25), "ngày", "[ĐTN]", "QD-IEC-DIALOGUES-008", False),
    ("date_vat", "Hạn nộp thuế GTGT kỳ tháng 11", dt.date(2026, 12, 21), "ngày", "[GĐ]",
     "Kê khai theo tháng, hạn ngày 20 tháng sau (20/12/2026 là Chủ Nhật, lùi sang 21/12). Cần kế toán Viện xác nhận kỳ kê khai", False),
]
r = 4
pending = []
for item in rows:
    if item[0] == "SEC":
        ws1.cell(row=r, column=1, value=item[1]).font = BOLD
        for col in range(1, 7):
            ws1.cell(row=r, column=col).fill = SEC_FILL
            ws1.cell(row=r, column=col).border = BOX
        r += 1
        continue
    key, label, val, unit, status, src, key_flag = item
    G[key] = f"GIA_DINH!$C${r}"
    ws1.cell(row=r, column=1, value=key)
    ws1.cell(row=r, column=2, value=label)
    c = ws1.cell(row=r, column=3)
    if isinstance(val, str) and val.startswith("="):
        pending.append((c, val))
        c.font = BLACK
    else:
        c.value = val
        c.font = BLUE
    if key_flag:
        c.fill = KEY_FILL
    if unit == "%":
        c.number_format = PCT
    elif unit == "ngày":
        c.number_format = DATE
    elif unit == "đ":
        c.number_format = VND
    elif isinstance(val, float) and val < 10:
        c.number_format = "0.0"
    else:
        c.number_format = INT
    ws1.cell(row=r, column=4, value=unit)
    ws1.cell(row=r, column=5, value=status)
    ws1.cell(row=r, column=6, value=src)
    for col in range(1, 7):
        cc = ws1.cell(row=r, column=col)
        cc.border = BOX
        if col != 3:
            cc.font = Font(name=FONT, color="7F7F7F") if col == 1 else BLACK
        cc.alignment = WRAP if col in (2, 6) else Alignment(vertical="top")
    r += 1


def gref(expr):
    """Thay {key} bằng ô GIA_DINH (bỏ tiền tố sheet khi dùng trong chính GIA_DINH)."""
    out = expr
    for k, v in G.items():
        out = out.replace("{" + k + "}", v)
    return out


for c, f in pending:
    c.value = gref(f).replace("GIA_DINH!", "")
widths(ws1, [16, 46, 16, 10, 11, 80])
ws1.freeze_panes = "A4"

# ---------------------------------------------------------------- CHI_TIET
ws2 = wb.create_sheet("CHI_TIET")
ws2["A1"] = "CHI TIẾT CHI PHÍ KỲ 1 · phương án lean (Cơ sở) và phương án Gọn (khi Gentech không thanh toán)"
ws2["A1"].font = TITLE
hdr = ["Mã", "Nhóm", "Hạng mục", "Ngày", "Số lượng", "Đơn vị", "Đơn giá (đ)", "Thành tiền Cơ sở (đ)",
       "Hệ số Gọn", "Thành tiền Gọn (đ)", "Ngày chi", "Chứng từ", "Trạng thái", "Nguồn / ghi chú"]
header(ws2, 3, hdr)
N1 = "1. Địa điểm & kỹ thuật"
N2 = "2. Nhận diện & in ấn"
N3 = "3. Ăn uống"
N4 = "4. Thù lao diễn giả & mentor"
N5 = "5. Vận hành"
N6 = "6. Công cụ"
N7 = "7. Truyền thông"
N8 = "8. Quà tặng"
GROUPS = [N1, N2, N3, N4, N5, N6, N7, N8]
d = dt.date
items = [
    # code, group, item, day, qty, unit, price, gon, paydate, voucher, status, note
    ("1.1", N1, "SIHUB lầu 2 (Day 1) và lầu 8 (Day 2), sân khấu, âm thanh, ánh sáng, màn hình", "Day 1 + Day 2",
     1, "trọn gói", 10_000_000, 1, d(2026, 12, 1), "Hóa đơn / biên nhận SIHUB và nhà cung cấp", "[ĐTN]",
     "Lời anh 20/11: 7–10 tr cho cả 2 ngày. Dùng mức trên. Cần báo giá ghi rõ gồm gì: backdrop, LED/máy chiếu, micro số lượng, bàn ghế khu Demo, giờ dựng"),
    ("2.1", N2, "In backdrop sân khấu Day 1 (4 logo, phương án A) và bảng check-in 'Nhà tài trợ và đối tác'", "Day 1",
     1, "bộ", 1_500_000, 1, d(2026, 11, 27), "Hóa đơn in", "[GĐ]",
     "Financial Plan v0.4: backdrop 0,8–1,5 tr/bộ. Đặt 0 nếu gói 1.1 đã gồm in backdrop. Bảng check-in dùng lại cho Day 2"),
    ("2.2", N2, "Standee 80×200 đã in: Gentech, OneAI, agenda + QR", "Day 1 + Day 2",
     3, "bộ", 300_000, 2 / 3, d(2026, 11, 27), "Hóa đơn in", "[DK]",
     "Financial Plan v0.4: 230–380 nghìn/bộ. QĐ: IEC in 1 standee mỗi đơn vị đặt bàn, dùng cả 2 ngày. Startup của SIHUB (nếu có) tự mang"),
    ("2.3", N2, "Thẻ tên in mã IEC, dây đeo", "Day 1 + Day 2",
     "={d1_reg_ppl}+30", "bộ", 5_000, 1, d(2026, 11, 27), "Hóa đơn in", "[GĐ]",
     "Script Day 1 bản 1.4: mã IEC trên thẻ tên. Thêm 30 bộ cho diễn giả, đối tác, đăng ký tại chỗ"),
    ("2.4", N2, "In Day 2: mẫu kế hoạch hành động 30 ngày, phiếu đánh giá bàn, biển tên bàn", "Day 2",
     "={d2_dn}+6", "bộ", 10_000, 1, d(2026, 12, 15), "Hóa đơn in", "[GĐ]", "Script Day 2 bản 1.2, mục kế hoạch hành động"),
    ("3.1", N3, "Tea break Day 1: nước, cà phê, trà, bánh nhẹ (check-in và giải lao 10:40)", "Day 1",
     "={d1_pax}", "suất", 40_000, 0.5, d(2026, 12, 2), "Hóa đơn nhà cung cấp", "[ĐX]",
     "Lean. Financial Plan v0.4: 70–130 nghìn/khách. Gọn: chỉ nước và cà phê. Cần hỏi SIHUB có cho mang đồ ăn từ ngoài vào không"),
    ("3.2", N3, "Ăn nhẹ Day 2 trong giờ bàn tròn", "Day 2",
     "={d2_pax}", "suất", 35_000, 0.5, d(2026, 12, 16), "Hóa đơn nhà cung cấp", "[ĐX]", "Financial Plan v0.4: 70 nghìn/khách"),
    ("3.3", N3, "Networking Day 2, 17:00–18:00: finger food nhẹ, nước", "Day 2",
     "={d2_pax}", "suất", 80_000, 0.5, d(2026, 12, 16), "Hóa đơn nhà cung cấp", "[ĐX]",
     "Không cắt được (Concept Plan CHỐT networking). QD-010: chỉ 1 giờ. Financial Plan v0.4: từ 180 nghìn/khách. 80 nghìn là mức tối thiểu, cần báo giá"),
    ("4.1", N4, "Thù lao người điều phối 3 phiên Day 1", "Day 1",
     1, "người", 5_000_000, 0, d(2026, 12, 4), "HĐ dịch vụ cá nhân, khấu trừ 10% TNCN, CCCD", "[ĐX]",
     "Lời anh 20/11: có thù lao diễn giả. Financial Plan v0.4: 5–14 tr/buổi; dùng mức thấp. Gọn: xin hỗ trợ không thù lao"),
    ("4.2", N4, "Thù lao chuyên gia trung lập Day 1 (P1 Mã Thanh Danh; P2 Nguyễn Anh Toàn; P3 Harry Do)", "Day 1",
     3, "người", 3_000_000, 0, d(2026, 12, 4), "HĐ dịch vụ cá nhân, khấu trừ 10% TNCN, CCCD", "[ĐX]",
     "QD-012: 3 diễn giả Day 1 đã xác nhận. Việc xếp ai ngồi phiên nào là BEA suy từ script 1.4 và trang 11 đề xuất 2.2, cần anh xác nhận. Ghế chuyên môn Gentech không thù lao (Commercial Plan)"),
    ("4.3", N4, "Thù lao Lead Mentor Day 2", "Day 2",
     "={d2_tables}", "người", 2_000_000, 0, d(2026, 12, 18), "HĐ dịch vụ cá nhân, khấu trừ 10% TNCN, CCCD", "[GĐ]",
     "Lời anh 20/11 có nhắc thù lao mentor. Financial Plan v0.4: 2,7–5 tr/ngày; lean 2 tr. Đồng mentor do SVF, SIHUB, Gentech đề cử: không thù lao"),
    ("5.1", N5, "Phụ cấp cộng tác viên Day 1", "Day 1",
     "={d1_ctv}", "người", 300_000, 1, d(2026, 12, 2), "Bảng ký nhận", "[ĐX]", "Nửa ngày, 07:00–13:30"),
    ("5.2", N5, "Phụ cấp cộng tác viên Day 2", "Day 2",
     "={d2_ctv}", "người", 300_000, 1, d(2026, 12, 16), "Bảng ký nhận", "[ĐX]", "Nửa ngày, 12:00–18:30"),
    ("5.3", N5, "Cơm trưa đội vận hành và diễn giả ở lại sau 12:00, Day 1", "Day 1",
     "={d1_iec}+{d1_ctv}+9", "suất", 50_000, 0.5, d(2026, 12, 2), "Hóa đơn / biên nhận", "[ĐX]",
     "Đội IEC + CTV + 9 khách (diễn giả, đối tác ở lại khu Demo)"),
    ("5.4", N5, "Nước suối sân khấu, văn phòng phẩm, hoa bàn diễn giả, băng keo, dây điện", "Day 1 + Day 2",
     1, "khoản", 800_000, 1, d(2026, 12, 1), "Hóa đơn / biên nhận", "[ĐX]", "Khoán"),
    ("5.5", N5, "Vận chuyển đồ: standee, quà Benson Hunt, vật tư đến SIHUB và về", "Day 1 + Day 2",
     1, "khoản", 400_000, 1, d(2026, 12, 2), "Biên nhận", "[ĐX]", "Khoán, 2 chiều mỗi ngày"),
    ("6.1", N6, "Công cụ vote, Hỏi đáp, câu hỏi kết theo mã IEC (1 tháng)", "Day 1",
     1, "tháng", 500_000, 1, d(2026, 11, 25), "Hóa đơn điện tử / sao kê thẻ", "[GĐ]",
     "QD-009, QD-011: vote theo mã IEC, một QR cho cả buổi. Financial Plan v0.4: Slido khoảng 0,3 tr/tháng. Đặt 0 nếu dùng công cụ sẵn có"),
    ("7.1", N7, "Truyền thông: kênh IEC, SIHUB (23–30/11), SVF, SCTV bảo trợ; thiết kế do IEC làm", "Trước Day 1",
     1, "khoản", 0, 1, d(2026, 11, 23), "—", "[ĐX]", "Không chạy quảng cáo trả phí (Financial Plan v0.4: 7.2 cắt được). Ảnh do CTV chụp"),
    ("8.1", N8, "Quà tặng khách và diễn giả, mentor: Benson Hunt tài trợ hiện vật", "Day 1 + Day 2",
     1, "khoản", 0, 1, d(2026, 12, 1), "Biên bản giao nhận hiện vật", "[ĐTN]",
     "Lời anh 20/11; QD-012: trade-off bằng hiện vật, phát ở khu check-in, không kèm phiếu thu thông tin. Giá trị ghi ở HIEN_VAT"),
]
first = 4
r = first
for it in items:
    code, grp, name, day, qty, unit, price, gon, pay, voucher, status, note = it
    ws2.cell(row=r, column=1, value=code)
    ws2.cell(row=r, column=2, value=grp)
    ws2.cell(row=r, column=3, value=name)
    ws2.cell(row=r, column=4, value=day)
    q = ws2.cell(row=r, column=5)
    if isinstance(qty, str):
        q.value = gref(qty)
        q.font = GREEN
    else:
        q.value = qty
        q.font = BLUE
    q.number_format = INT
    ws2.cell(row=r, column=6, value=unit)
    p = ws2.cell(row=r, column=7, value=price)
    p.font = BLUE
    p.number_format = VND
    if code in ("1.1", "4.1", "4.2", "4.3", "3.3"):
        p.fill = KEY_FILL
    h = ws2.cell(row=r, column=8, value=f"=E{r}*G{r}")
    h.number_format = VND
    gg = ws2.cell(row=r, column=9, value=gon)
    gg.font = BLUE
    gg.number_format = "0.00"
    j = ws2.cell(row=r, column=10, value=f"=H{r}*I{r}")
    j.number_format = VND
    k = ws2.cell(row=r, column=11, value=pay)
    k.font = BLUE
    k.number_format = DATE
    ws2.cell(row=r, column=12, value=voucher)
    ws2.cell(row=r, column=13, value=status)
    ws2.cell(row=r, column=14, value=note)
    for col in range(1, 15):
        cc = ws2.cell(row=r, column=col)
        cc.border = BOX
        if col in (1, 2, 3, 4, 6, 8, 10, 12, 13, 14):
            if col not in (8, 10):
                cc.font = BLACK
        cc.alignment = WRAP
    r += 1
last = r - 1
ws2.cell(row=r, column=3, value="CỘNG CHI PHÍ TRỰC TIẾP").font = BOLD
for col in (8, 10):
    L = get_column_letter(col)
    c = ws2.cell(row=r, column=col, value=f"=SUM({L}{first}:{L}{last})")
    c.font = BOLD
    c.number_format = VND
for col in range(1, 15):
    ws2.cell(row=r, column=col).fill = TOT_FILL
    ws2.cell(row=r, column=col).border = BOX
CT_TOTAL_ROW = r
widths(ws2, [6, 22, 48, 14, 10, 9, 13, 16, 9, 15, 12, 26, 10, 70])
ws2.freeze_panes = "D4"
ws2["I2"] = "Hệ số Gọn: 1 = giữ nguyên, 0,5 = giảm một nửa, 0 = bỏ hoặc xin hỗ trợ"
ws2["I2"].font = Font(name=FONT, italic=True, color="7F7F7F")
CT = f"CHI_TIET!$B${first}:$B${last}"
CT_H = f"CHI_TIET!$H${first}:$H${last}"
CT_J = f"CHI_TIET!$J${first}:$J${last}"
CT_K = f"CHI_TIET!$K${first}:$K${last}"
CT_A = f"CHI_TIET!$A${first}:$A${last}"

# ---------------------------------------------------------------- PL
ws3 = wb.create_sheet("PL")
ws3["A1"] = "P&L IEC DIALOGUES KỲ 1 · lean · bản 1 · 20/11/2026"
ws3["A1"].font = TITLE
ws3["A2"] = "Đơn vị: đồng. Doanh thu chưa VAT. Một P&L cho cả Day 1, giai đoạn chuyển tiếp và Day 2 (Financial Plan v0.4 §1)."
ws3["A2"].font = Font(name=FONT, italic=True)
header(ws3, 4, ["Chỉ tiêu", "Cơ sở (đ)", "% doanh thu thuần", "Gọn: Gentech không thanh toán (đ)", "Ghi chú"])
P = {}
r = 5


def pl_row(key, label, base, gon=None, note="", bold=False, fmt=VND, pct=True, fill=None):
    global r
    ws3.cell(row=r, column=1, value=label)
    b = ws3.cell(row=r, column=2, value=base)
    b.number_format = fmt
    if gon is not None:
        g = ws3.cell(row=r, column=4, value=gon)
        g.number_format = fmt
    if pct and fmt == VND:
        c = ws3.cell(row=r, column=3, value=f'=IF($B${P["net_rev"]}=0,"",B{r}/$B${P["net_rev"]})' if "net_rev" in P else None)
        c.number_format = PCT
    ws3.cell(row=r, column=5, value=note)
    for col in range(1, 6):
        cc = ws3.cell(row=r, column=col)
        cc.border = BOX
        cc.alignment = WRAP if col in (1, 5) else Alignment(vertical="top")
        if bold:
            cc.font = BOLD
        if fill:
            cc.fill = fill
    P[key] = r
    r += 1


def section(label):
    global r
    ws3.cell(row=r, column=1, value=label).font = BOLD
    for col in range(1, 6):
        ws3.cell(row=r, column=col).fill = SEC_FILL
        ws3.cell(row=r, column=col).border = BOX
    r += 1


section("DOANH THU")
pl_row("rev_g", "Gentech · Đồng hành trọn kỳ", f"={G['rev_gentech']}", "=0",
       "HĐ v4 chưa ký; hạn ký và thanh toán 25/11", pct=False)
pl_row("rev_o", "OneAI · Suất startup", f"={G['rev_oneai']}", f"={G['rev_oneai']}", "Cần hợp đồng theo mẫu v2", pct=False)
pl_row("rev", "Tổng doanh thu (chưa VAT)", f"=B{P['rev_g']}+B{P['rev_o']}", f"=D{P['rev_g']}+D{P['rev_o']}",
       "Bằng 'ngân sách 55 triệu' anh nêu", bold=True, pct=False)
pl_row("fee", "Trừ phí quản lý Viện", f"=-B{P['rev']}*{G['vien_fee']}", f"=-D{P['rev']}*{G['vien_fee']}",
       "Đang để 0%, chờ xác nhận", pct=False)
pl_row("net_rev", "Doanh thu thuần của Kỳ 1", f"=B{P['rev']}+B{P['fee']}", f"=D{P['rev']}+D{P['fee']}",
       "", bold=True, pct=False, fill=TOT_FILL)
# fix % cells for revenue rows now that net_rev exists
for k in ("rev_g", "rev_o", "rev", "fee", "net_rev"):
    rr = P[k]
    c = ws3.cell(row=rr, column=3, value=f'=IF($B${P["net_rev"]}=0,"",B{rr}/$B${P["net_rev"]})')
    c.number_format = PCT
    c.border = BOX
section("CHI PHÍ")
grp_rows = []
for gname in GROUPS:
    pl_row("g_" + gname[:1], gname, f"=SUMIFS({CT_H},{CT},\"{gname}\")", f"=SUMIFS({CT_J},{CT},\"{gname}\")",
           {"1. Địa điểm & kỹ thuật": "7–10 tr trọn 2 ngày; đang dùng 10 tr",
            "4. Thù lao diễn giả & mentor": "Gồm 10% TNCN IEC khấu trừ và nộp thay",
            "8. Quà tặng": "Benson Hunt hiện vật: 0 đ trên P&L",
            "7. Truyền thông": "Kênh đối tác, không quảng cáo trả phí"}.get(gname, ""))
    grp_rows.append(P["g_" + gname[:1]])
pl_row("direct", "Cộng chi phí trực tiếp", f"=SUM(B{grp_rows[0]}:B{grp_rows[-1]})",
       f"=SUM(D{grp_rows[0]}:D{grp_rows[-1]})", "Khớp tổng ở CHI_TIET", bold=True)
pl_row("cont", "Dự phòng", f"=B{P['direct']}*{G['contingency']}", f"=D{P['direct']}*{G['contingency']}",
       "Chỉ chi khi phát sinh; không chi thì cộng vào kết quả")
pl_row("cost", "TỔNG CHI PHÍ", f"=B{P['direct']}+B{P['cont']}", f"=D{P['direct']}+D{P['cont']}", "",
       bold=True, fill=TOT_FILL)
section("KẾT QUẢ")
pl_row("result", "Kết quả Kỳ 1: thặng dư / (thâm hụt)", f"=B{P['net_rev']}-B{P['cost']}",
       f"=D{P['net_rev']}-D{P['cost']}", "≥ 0 là hòa vốn (Financial Plan v0.4: hòa vốn là sàn)", bold=True, fill=KEY_FILL)
pl_row("margin", "Biên kết quả trên doanh thu thuần", f'=IF(B{P["net_rev"]}=0,"",B{P["result"]}/B{P["net_rev"]})',
       f'=IF(D{P["net_rev"]}=0,"",D{P["result"]}/D{P["net_rev"]})', "", fmt=PCT, pct=False)
pl_row("result_nc", "Kết quả nếu không dùng dự phòng", f"=B{P['net_rev']}-B{P['direct']}",
       f"=D{P['net_rev']}-D{P['direct']}", "")
pl_row("hv", "Hòa vốn?", f'=IF(B{P["result"]}>=0,"Đạt","Không đạt")', f'=IF(D{P["result"]}>=0,"Đạt","Không đạt")',
       "", fmt="@", pct=False)
section("GHI NHỚ THUẾ VÀ TIỀN (không cộng vào kết quả)")
pl_row("vat", "VAT đầu ra nhà tài trợ trả thêm", f"=B{P['rev']}*{G['vat']}", f"=D{P['rev']}*{G['vat']}",
       "Thu hộ, nộp lại. Chưa trừ VAT đầu vào", pct=False)
pl_row("cash_in", "Tiền thu về gồm VAT", f"=B{P['rev']}+B{P['vat']}", f"=D{P['rev']}+D{P['vat']}",
       "Gentech 55 tr, OneAI 5,5 tr", pct=False)
pl_row("pit_amt", "TNCN khấu trừ trên thù lao (đã nằm trong nhóm 4)",
       f"=SUMIFS({CT_H},{CT},\"{N4}\")*{G['pit']}", f"=SUMIFS({CT_J},{CT},\"{N4}\")*{G['pit']}",
       "IEC giữ lại khi trả, nộp cơ quan thuế", pct=False)
section("CHỈ SỐ (Financial Plan v0.4 §10)")
pl_row("cpd1", "Chi phí trên mỗi doanh nghiệp có mặt Day 1", f"=B{P['cost']}/{G['d1_att_dn']}", None,
       "Tổng chi phí ÷ số DN có mặt Day 1", pct=False)
pl_row("cpd2", "Chi phí trên mỗi doanh nghiệp có kế hoạch hành động Day 2", f"=B{P['cost']}/{G['d2_dn']}", None,
       "Tổng chi phí ÷ số DN Day 2 (mức trần)", pct=False)
section("SO VỚI KHUNG ĐÃ DUYỆT")
pl_row("fp_low", "Chi phí cơ sở thuê ngoài toàn bộ, mức thấp (Financial Plan v0.4)", 122_000_000, None,
       "Financial Plan v0.4 §6: 122–202 tr, chưa gồm in ấn, nhận diện, ảnh, pháp lý", pct=False)
ws3.cell(row=P["fp_low"], column=2).font = BLUE
pl_row("gate", "Ngưỡng doanh thu chạy định dạng đầy đủ (Commercial Plan v0.3)", 227_000_000, None,
       "Dưới 183 tr: kịch bản Gọn hoặc dời kỳ, do BOD chọn. Kỳ 1 hiện ở mức này → cần BOD duyệt ngoại lệ", pct=False)
ws3.cell(row=P["gate"], column=2).font = BLUE
pl_row("save", "Đóng góp hiện vật và tiết kiệm (sheet HIEN_VAT)", "=HIEN_VAT!$F$12", None,
       "Ghi nhận riêng là lợi nhuận tăng thêm, không làm giảm chi phí cơ sở (Financial Plan v0.4 §1)", pct=False)
ws3.cell(row=P["save"], column=2).font = GREEN
widths(ws3, [52, 18, 14, 22, 70])
ws3.freeze_panes = "A5"
for rr in range(5, r):
    for col in (2, 4):
        c = ws3.cell(row=rr, column=col)
        if c.value is not None and isinstance(c.value, str) and c.value.startswith("=") and "GIA_DINH" in c.value \
                and "SUMIFS" not in c.value and "+" not in c.value and "*" not in c.value:
            c.font = GREEN

# ---------------------------------------------------------------- KICH_BAN
ws4 = wb.create_sheet("KICH_BAN")
ws4["A1"] = "ĐỘ NHẠY: mỗi dòng đổi MỘT giả định so với Cơ sở (đ)"
ws4["A1"].font = TITLE
header(ws4, 3, ["Kịch bản", "Giá trị thay đổi", "Doanh thu thuần", "Tổng chi phí (gồm dự phòng)", "Kết quả",
                "Chênh so với Cơ sở", "Ghi chú"])
base_rev = f"PL!$B${P['net_rev']}"
base_cost = f"PL!$B${P['cost']}"
cont = G["contingency"]
venue_cell = "CHI_TIET!$H$4"
mentor_row = [i for i, it in enumerate(items) if it[0] == "4.3"][0] + first
fee_rows = [i + first for i, it in enumerate(items) if it[1] == N4]
d1_fb_rows = [i + first for i, it in enumerate(items) if it[0] in ("3.1",)]
scen = [
    ("Cơ sở (lean)", None, f"={base_rev}", f"={base_cost}", ""),
    ("A. Địa điểm + kỹ thuật ở mức thấp 7 tr", 7_000_000, f"={base_rev}",
     f"={base_cost}-({venue_cell}-B{{r}})*(1+{cont})", "Lời anh: 7–10 tr"),
    ("B. Lead Mentor không thù lao (SVF, SIHUB giới thiệu)", 0, f"={base_rev}",
     f"={base_cost}-(CHI_TIET!$H${mentor_row}-B{{r}})*(1+{cont})", "Kế hoạch phối hợp SIHUB: SVF bảo trợ chuyên môn, giới thiệu mentor"),
    ("C. Viện trích phí quản lý", 0.10, f"=PL!$B${P['rev']}*(1-B{{r}})", f"={base_cost}",
     "Tỉ lệ giả định để thử; chưa có dữ liệu"),
    ("D. Thuê MC chuyên nghiệp Day 1 và thợ ảnh 2 ngày", 6_000_000, f"={base_rev}",
     f"={base_cost}+B{{r}}*(1+{cont})", "MC khoảng 3 tr (Financial Plan: 3–25 tr); ảnh 1,5 tr/ngày"),
    ("E. Khách Day 1 có mặt 100% thay vì 80%", 1.0, f"={base_rev}",
     f"={base_cost}+(ROUND({G['d1_reg_ppl']}*B{{r}},0)-{G['d1_att_ppl']})*CHI_TIET!$G${d1_fb_rows[0]}*(1+{cont})",
     "Thêm suất tea break Day 1"),
    ("F. Thù lao chuyên gia trung lập 5 tr/người thay vì 3 tr", 5_000_000, f"={base_rev}",
     f"={base_cost}+(B{{r}}-CHI_TIET!$G${fee_rows[1]})*CHI_TIET!$E${fee_rows[1]}*(1+{cont})",
     "Financial Plan v0.4: diễn giả 5–14 tr/buổi"),
    ("G. Gentech không ký hoặc không thanh toán (phương án Gọn)", None, f"=PL!$D${P['net_rev']}",
     f"=PL!$D${P['cost']}", "Theo hệ số Gọn ở CHI_TIET: bỏ thù lao, giảm ăn uống một nửa"),
]
r = 4
for name, val, rev, cost, note in scen:
    ws4.cell(row=r, column=1, value=name)
    b = ws4.cell(row=r, column=2, value=val)
    b.font = BLUE
    if isinstance(val, float) and val <= 1:
        b.number_format = PCT
    else:
        b.number_format = VND
    ws4.cell(row=r, column=3, value=rev.replace("{r}", str(r))).number_format = VND
    ws4.cell(row=r, column=4, value=cost.replace("{r}", str(r))).number_format = VND
    ws4.cell(row=r, column=5, value=f"=C{r}-D{r}").number_format = VND
    ws4.cell(row=r, column=6, value=f"=E{r}-$E$4").number_format = VND
    ws4.cell(row=r, column=7, value=note)
    for col in range(1, 8):
        ws4.cell(row=r, column=col).border = BOX
        ws4.cell(row=r, column=col).alignment = WRAP
        if col in (1, 7):
            ws4.cell(row=r, column=col).font = BLACK
    r += 1
ws4.cell(row=4, column=2, value="—").font = BLACK
ws4.cell(row=11, column=2, value="—").font = BLACK
r += 1
ws4.cell(row=r, column=1, value="Gộp A + B (kịch bản tốt nhất có thể đàm phán)").font = BOLD
ws4.cell(row=r, column=3, value=f"={base_rev}").number_format = VND
ws4.cell(row=r, column=4, value=f"={base_cost}-(D4-D5)-(D4-D6)").number_format = VND
ws4.cell(row=r, column=5, value=f"=C{r}-D{r}").number_format = VND
ws4.cell(row=r, column=6, value=f"=E{r}-$E$4").number_format = VND
for col in range(1, 8):
    ws4.cell(row=r, column=col).border = BOX
    ws4.cell(row=r, column=col).fill = TOT_FILL
widths(ws4, [52, 16, 18, 22, 16, 16, 60])

# ---------------------------------------------------------------- DONG_TIEN
ws5 = wb.create_sheet("DONG_TIEN")
ws5["A1"] = "DÒNG TIỀN KỲ 1 · phương án Cơ sở (đ, gồm VAT ở phần thu)"
ws5["A1"].font = TITLE
ws5["A2"] = "Chi theo cột 'Ngày chi' ở CHI_TIET. Dự phòng không đưa vào dòng tiền. Ngày nào chưa có tiền vào mà phải chi thì số dư âm: IEC phải ứng trước."
ws5["A2"].font = Font(name=FONT, italic=True)
header(ws5, 4, ["Ngày", "Việc", "Thu (đ)", "Chi (đ)", "Số dư cuối ngày (đ)"])
cash_days = [
    (d(2026, 11, 23), "Mở truyền thông; không chi"),
    (d(2026, 11, 25), "Hạn Gentech, OneAI ký và thanh toán; mua công cụ vote"),
    (d(2026, 11, 27), "Đặt in backdrop, standee, thẻ tên"),
    (d(2026, 12, 1), "Thanh toán SIHUB và kỹ thuật; vật tư; nhận quà Benson Hunt"),
    (d(2026, 12, 2), "Day 1: tea break, CTV, cơm trưa, vận chuyển"),
    (d(2026, 12, 4), "Trả thù lao điều phối, chuyên gia (gồm 10% TNCN IEC khấu trừ, nộp thay)"),
    (d(2026, 12, 15), "In tài liệu Day 2"),
    (d(2026, 12, 16), "Day 2: ăn nhẹ, networking, CTV"),
    (d(2026, 12, 18), "Trả thù lao Lead Mentor (gồm 10% TNCN khấu trừ)"),
    (None, "Nộp VAT đầu ra kỳ tháng 11"),
]
r = 5
start = r
for day, task in cash_days:
    a = ws5.cell(row=r, column=1)
    if day is None:
        a.value = f"={G['date_vat']}"
        a.font = GREEN
    else:
        a.value = day
        a.font = BLUE
    a.number_format = DATE
    ws5.cell(row=r, column=2, value=task)
    if day == d(2026, 11, 25):
        ws5.cell(row=r, column=3, value=f"=PL!$B${P['cash_in']}").number_format = VND
    else:
        ws5.cell(row=r, column=3, value=0).number_format = VND
    if day is None:
        ws5.cell(row=r, column=4, value=f"=PL!$B${P['vat']}").number_format = VND
    else:
        ws5.cell(row=r, column=4, value=f"=SUMIFS({CT_H},{CT_K},A{r})").number_format = VND
    prev = f"E{r-1}" if r > start else "0"
    ws5.cell(row=r, column=5, value=f"={prev}+C{r}-D{r}").number_format = VND
    for col in range(1, 6):
        ws5.cell(row=r, column=col).border = BOX
    r += 1
end = r - 1
ws5.cell(row=r, column=2, value="Cộng").font = BOLD
ws5.cell(row=r, column=3, value=f"=SUM(C{start}:C{end})").number_format = VND
ws5.cell(row=r, column=4, value=f"=SUM(D{start}:D{end})").number_format = VND
r += 1
ws5.cell(row=r, column=2, value="Kiểm tra: chi trong dòng tiền khớp chi phí trực tiếp + VAT (0 là khớp)")
ws5.cell(row=r, column=4, value=f"=D{r-1}-PL!$B${P['direct']}-PL!$B${P['vat']}").number_format = VND
r += 1
ws5.cell(row=r, column=2, value="Số dư thấp nhất trong kỳ")
ws5.cell(row=r, column=5, value=f"=MIN(E{start}:E{end})").number_format = VND
widths(ws5, [13, 62, 16, 16, 20])

# ---------------------------------------------------------------- HIEN_VAT
ws6 = wb.create_sheet("HIEN_VAT")
ws6["A1"] = "ĐÓNG GÓP HIỆN VẬT VÀ TIẾT KIỆM SO VỚI CHI PHÍ CƠ SỞ (ngoài P&L)"
ws6["A1"].font = TITLE
ws6["A2"] = ("Financial Plan v0.4 §1: khoản tiết kiệm nhờ hợp tác, hiện vật, nguồn lực nội bộ không làm giảm chi phí cơ sở; "
             "ghi nhận riêng là lợi nhuận tăng thêm. Giá tham chiếu lấy mức THẤP của Financial Plan v0.4 §6.")
ws6["A2"].font = Font(name=FONT, italic=True)
ws6["A2"].alignment = WRAP
ws6.row_dimensions[2].height = 30
header(ws6, 4, ["Đơn vị", "Đóng góp", "Giá tham chiếu thị trường (đ)", "IEC trả (đ)", "Số lượng / ghi chú",
                "Tiết kiệm ghi nhận (đ)"])
hv = [
    ("SIHUB", "Địa điểm 2 ngày, âm thanh, màn hình (đồng tổ chức)", 34_900_000, "=CHI_TIET!$H$4",
     "Tham chiếu: 12 tr/ngày × 2 + âm thanh màn hình Day 1 8,7 tr + Day 2 2,2 tr"),
    ("Benson Hunt", "Quà tặng khách Day 1, Day 2 và diễn giả, mentor", 0, 0,
     f"Cần khoảng {{qty}} phần. Điền giá trị khi Benson Hunt gửi danh mục quà"),
    ("Diễn giả trung lập", "Nhận thù lao thấp hơn giá thị trường", "=5000000*CHI_TIET!$E$13",
     "=CHI_TIET!$H$13", "Tham chiếu 5 tr/người/buổi"),
    ("IEC nội bộ", "MC Day 1", 3_000_000, 0, "Tham chiếu mức thấp 3 tr"),
    ("IEC nội bộ", "Facilitator 3 bàn Day 2", "=1150000*" + G["d2_tables"], 0, "Tham chiếu 1,15 tr/người/ngày"),
    ("IEC nội bộ", "Vận hành tại chỗ, giai đoạn chuyển tiếp, theo dõi sau kỳ", 19_900_000, 0,
     "Tham chiếu: 6 tr + 8,1 tr + 5,8 tr (Financial Plan v0.4 mục 6.1–6.3)"),
    ("SCTV", "Bảo trợ truyền thông", 0, 0, "Chưa định giá; công văn 16/11 là bản trình ký"),
]
r = 5
for unit, what, ref, paid, note in hv:
    ws6.cell(row=r, column=1, value=unit)
    ws6.cell(row=r, column=2, value=what)
    c = ws6.cell(row=r, column=3, value=ref)
    c.number_format = VND
    c.font = BLUE if not (isinstance(ref, str)) else BLACK
    p = ws6.cell(row=r, column=4, value=paid)
    p.number_format = VND
    p.font = GREEN if isinstance(paid, str) else BLUE
    if "{qty}" in note:
        ws6.cell(row=r, column=5,
                 value=f'="Cần khoảng "&TEXT(ROUND({G["d1_att_ppl"]}*1.1,0)+{G["d2_dn"]}+12,"0")&" phần (khách Day 1 có mặt +10%, DN Day 2, 12 diễn giả, mentor, khách mời). Điền giá trị khi Benson Hunt gửi danh mục"')
    else:
        ws6.cell(row=r, column=5, value=note)
    ws6.cell(row=r, column=6, value=f"=MAX(C{r}-D{r},0)").number_format = VND
    for col in range(1, 7):
        ws6.cell(row=r, column=col).border = BOX
        ws6.cell(row=r, column=col).alignment = WRAP
    r += 1
# total row at 12
assert r == 12, r
ws6.cell(row=12, column=5, value="Cộng tiết kiệm ghi nhận").font = BOLD
ws6.cell(row=12, column=6, value="=SUM(F5:F11)").number_format = VND
ws6.cell(row=12, column=6).font = BOLD
ws6.cell(row=13, column=5, value="Chi phí nếu thuê ngoài toàn bộ ≈ chi phí thực + tiết kiệm")
ws6.cell(row=13, column=6, value=f"=PL!$B${P['direct']}+F12").number_format = VND
widths(ws6, [20, 50, 22, 16, 70, 20])

from copy import copy
for _ws in wb.worksheets:
    for _row in _ws.iter_rows():
        for _c in _row:
            if _c.font is None or _c.font.name != FONT:
                _f = copy(_c.font)
                _f.name = FONT
                _c.font = _f
wb.save(OUT)
print("saved", OUT, "CHI_TIET rows", first, last, "PL rows", P)
