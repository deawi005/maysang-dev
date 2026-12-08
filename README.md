# Mây Sáng Coffee – Odoo Community



## 1. Giới thiệu



Dự án triển khai hệ thống quản lý quán cà phê Mây Sáng

trên Odoo Community bằng Docker.



Người thực hiện: Đào Vĩnh Hưng

MSSV: 060205003578



## 2. Môi trường triển khai



- Windows

- Docker Desktop và Docker Compose

- Odoo Community 19.0-20261123

- PostgreSQL 16

- Git và Visual Studio Code

- Địa chỉ: http://127.0.0.1:8069

- Database: maysang_demo



## 3. Module cafe_custom



Module bổ sung ba trường thông tin trên form sản phẩm:



- cafe_prep_time: Thời gian pha chế.

- cafe_is_signature: Món đặc trưng.

- cafe_recipe_note: Ghi chú pha chế.



Hệ thống kiểm tra và từ chối giá trị thời gian pha chế âm.



## 4. Cài đặt và khởi động



Sao chép các file cấu hình mẫu:



&#x20;   Copy-Item .env.example .env

&#x20;   Copy-Item odoo.conf.example odoo.conf



Điền mật khẩu cục bộ và cấu hình cổng trong các file vừa tạo.



Khởi động hệ thống:



&#x20;   docker compose up -d

&#x20;   docker compose ps



Truy cập http://127.0.0.1:8069/web/database/manager

và tạo database maysang_demo.



## 5. Cài đặt và nâng cấp module



- Đăng nhập Odoo.

- Bật Developer Mode.

- Vào Apps, chọn Update Apps List.

- Tìm cafe_custom hoặc Mây Sáng Coffee.

- Cài đặt module.

- Khi cập nhật mã nguồn, sử dụng chức năng Upgrade.



## 6. Chạy Unit Test



Chạy kiểm thử trên database riêng bằng PowerShell:



&#x20;   $testDb = 'maysang_test_' + (Get-Date -Format 'yyyyMMddHHmmss')

&#x20;   docker compose run --rm odoo odoo -d $testDb -i cafe_custom --without-demo --test-enable --test-tags /cafe_custom --log-level=test --stop-after-init



Kết quả thực tế ngày 07/12/2026:



- Số bài kiểm thử: 2.

- Thất bại: 0.

- Lỗi: 0.

- Exit code: 0.



## 7. Sao lưu và khôi phục



Truy cập http://127.0.0.1:8069/web/database/manager



Sao lưu:

- Chọn database maysang_demo.

- Chọn Backup, nhập Master Password.

- Chọn định dạng ZIP và tải xuống.



Khôi phục:

- Chọn Restore Database.

- Chọn file sao lưu ZIP.

- Nhập tên database mới và Master Password.

- Thực hiện khôi phục.



## 8. Kiểm tra và xử lý lỗi



Kiểm tra trạng thái container:



&#x20;   docker compose ps



Xem log Odoo và PostgreSQL:



&#x20;   docker compose logs --tail 100 odoo db



Kiểm tra cấu trúc module:



&#x20;   tree custom_addons\\cafe_custom /F



## 9. Tái triển khai từ Git



Clone repository sang thư mục mới.

Tạo cấu hình cục bộ từ các file mẫu.

Đặt cổng riêng, ví dụ 8070.

Khởi động bằng tên Compose project mới.

Tạo database mới, cài module và chạy lại unit test.



## 10. Bảo mật



Không đưa mật khẩu, file .env, odoo.conf chứa thông tin

xác thực hoặc database backup lên Git.


