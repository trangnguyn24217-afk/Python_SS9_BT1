delivery_orders = ["GE001","GE002","GE003"]

# Yêu cầu đề bài
# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")
print(f"Giỏ hàng khi thêm hàng mới vào cuối giỏ hàng: {delivery_orders}")

# Chèn đơn hàng ưu tiên vào đầu danh sách
delivery_orders.insert(0, "GE0000")
print(f"Giỏ hàng khi thêm hàng vào vị trí đầu tiên của giỏ hàng: {delivery_orders}")

# Cập nhật lại mã đơn hàng bị nhập sai
delivery_orders[2] = "GE002-UPDATED"
print(f"Giỏ hàng sau khi được cập nhật {delivery_orders}")

# Xoá đơn hàng bị khách huỷ
delivery_orders.remove("GE003")
print(f"Giỏ hàng sau khi xoá đơn ra khỏi giỏ hàng {delivery_orders}")

# Lấy đơn hàng cuối cùng ra khỏi danh sách để bàn giao cho tài xế khác
delivery_orders.pop(-1)
print(f"Giỏ hàng sau khi xoá đơn hàng cuối cùng ra khỏi giỏ hàng {delivery_orders}")
