# BYB × ĐH Hoa Sen: Đề xuất Chứng nhận tham dự (12/12/2026)

Gói tài liệu trình nội bộ Viện ISTED / Trung tâm IEC. Đề xuất cấp Chứng nhận tham dự điện tử, đồng cấp với trường đối tác. Thí điểm tại buổi talkshow Before You Build ở Khoa Kinh tế, ĐH Hoa Sen.

## Sản phẩm (`output/`)

| File | Nội dung |
|---|---|
| `01_One_pager_BYB_HSU_Chung_nhan_tham_du.pdf` / `.png` | Tờ trình 1 trang A4 dọc: bối cảnh, đề xuất, nhân rộng, lợi ích, 4 điểm cần Lãnh đạo quyết, lộ trình |
| `02_Mau_Chung_nhan_tham_du_BYB_HSU.pdf` / `.png` | Mẫu chứng nhận A4 ngang, đồng cấp ISTED/IEC và Trường. Đây là **bản mẫu**, có watermark |

## Các lựa chọn đã chốt với anh Cường

- Đối tượng đọc: trình nội bộ ISTED/IEC.
- Đơn vị cấp: đồng cấp ISTED/IEC và Trường.
- Hình thức: PDF điện tử, có mã riêng và QR tra cứu.
- Thời lượng: 50 phút theo Phương án B (35′ trình bày, 10′ hỏi đáp, 5′ dự phòng).

## Nguồn đối chiếu (Google Drive)

- Biên bản ghi nhớ hợp tác HSU × ISTED, Bản A. Điều 3 về talkshow/workshop và đổi mới sáng tạo, khởi nghiệp. Điều 3.4 yêu cầu chấp thuận bằng văn bản trước khi dùng logo.
- Đề xuất phối hợp BYB đã gửi UMT. Từ đây lấy mô tả chương trình, cam kết khảo sát và báo cáo cho Trường trong 2 tuần, thông tin liên hệ IEC.
- Kịch bản BYB Phương án B (50 phút) và dàn ý BYB v2 (3 tầng).
- Hướng dẫn logo IEC 2026-10-19 và bộ logo trong thư mục LOGO_IEC (bảng màu #CAF5FF, #08A3E4, #03629D, #034A6D).
- Hệ màu deck BYB: navy #031E4D, IEC Blue #0078C8, Deep Blue #006098, coral #FE6B62 chỉ dùng làm điểm nhấn.

## Cần xác nhận trước khi trình hoặc in

1. Biên bản ghi nhớ HSU × ISTED đã ký chưa? Bản trên Drive là bản dự thảo.
2. Ngày tổ chức buổi BYB tại Hoa Sen.
3. Người ký phía Viện: Viện trưởng hay Giám đốc IEC (theo uỷ quyền). Người ký phía Trường.
4. Bản điện tử có dùng hình con dấu không.
5. Trường có công nhận chứng nhận cho điểm rèn luyện hoặc hoạt động ngoại khoá không.
6. Đường dẫn trang tra cứu. QR trong bản mẫu chỉ chứa dòng chữ "BẢN MẪU", chưa trỏ tới website.
7. **Logo ISTED đang dùng bản 100×100 px**, chỉ đủ cho bản nháp. Cần file gốc độ phân giải cao (AI/SVG/PNG lớn) trước khi in hoặc phát hành.

## Dựng lại file

Cần Node.js, Playwright với Chromium, và gói `qrcode` (gói này chỉ dùng khi tạo lại QR).

```bash
node src/render.js      # xuất PDF + PNG (2x) vào output/
node src/render.js 1    # bản xem nhanh
```

Mẫu chứng nhận được render trước, vì 1 pager nhúng ảnh PNG của nó. Font Be Vietnam Pro (giấy phép OFL) nằm sẵn trong `assets/fonts/`.
