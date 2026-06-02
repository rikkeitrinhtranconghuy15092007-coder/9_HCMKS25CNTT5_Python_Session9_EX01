# # phân tích lỗi 
# 1. Sau khi chạy dòng lệnh delivery_orders.insert(0, "GE000"), danh sách thay đổi như thế nào?

# Trước đó, sau khi append "GE004", danh sách là: ["GE001", "GE002", "GE003-CANCEL", "GE004"].

# Sau khi chạy insert(0, "GE000"), phần tử "GE000" được chèn vào đầu (chỉ số 0), đẩy tất cả các phần tử cũ sang phải 1 vị trí.

# Danh sách mới trở thành: ["GE000", "GE001", "GE002", "GE003-CANCEL", "GE004"].

# 2. Vì sao dòng delivery_orders[1] = "GE002-UPDATED" sửa sai đơn hàng cần cập nhật? Sau khi chèn "GE000" vào đầu danh sách, "GE002" đang nằm ở index nào?

# Vì lập trình viên quên mất rằng sau khi chèn "GE000" vào đầu, chỉ số (index) của tất cả các phần tử phía sau đã tăng lên 1.

# Lúc này, ở index 1 là "GE001". Do đó, dòng lệnh trên đã ghi đè nhầm lên "GE001" thành "GE002-UPDATED".

# Thực tế, sau khi chèn "GE000", đơn hàng "GE002" đã bị đẩy xuống index 2.

# 3. Vì sao dòng delivery_orders.remove(3) gây lỗi? Phương thức remove() xóa phần tử theo giá trị hay theo vị trí?

# Dòng này gây lỗi ValueError: list.remove(x): x not in list vì trong danh sách không có phần tử nào mang giá trị là số 3.

# Phương thức remove() xóa phần tử theo giá trị (value), chứ không phải theo vị trí (index).

# 4. Muốn xóa đơn hàng "GE003-CANCEL", cần viết lệnh như thế nào?

# Cách 1 (Dùng remove theo giá trị): delivery_orders.remove("GE003-CANCEL")

# Cách 2 (Dùng pop hoặc del theo vị trí/index nếu biết chính xác vị trí của nó): delivery_orders.pop(3) (vì lúc này "GE003-CANCEL" đang ở index 3). Tuy nhiên, dùng remove() theo giá trị cụ thể sẽ an toàn và rõ nghĩa hơn trong ngữ cảnh này.

# 5. Phương thức pop() có tác dụng gì?

# Phương thức pop() (khi không truyền tham số) sẽ xóa phần tử cuối cùng ra khỏi danh sách và trả về (return) chính giá trị của phần tử vừa bị xóa đó.

# 6. Vì sao chương trình báo lỗi khi in biến transferred_order? Muốn lưu lại đơn hàng vừa lấy ra bằng pop(), cần viết lệnh như thế nào?

# Chương trình báo lỗi vì biến transferred_order chưa từng được định nghĩa hay gán giá trị trước đó (Lập trình viên chỉ gọi delivery_orders.pop() mà không gán nó vào biến nào).

# Muốn lưu lại, ta cần dùng phép gán: transferred_order = delivery_orders.pop()

delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

delivery_orders.append("GE004")

delivery_orders.insert(0, "GE000")

delivery_orders[1] = "GE002-UPDATED"

delivery_orders.remove("GE003-CANCEL") 

transferred_order = delivery_orders.pop()

print("danh sach don hang con lai:", delivery_orders)
print("don hang da duoc chuyen:", transferred_order)
