
def menu():
    print("\nQUAN LY KHO HANG - GROCERY STORE")
    print("1. Xem danh sach hang ton kho")
    print("2. Nhap them hang hoa moi")
    print("3. Cap nhat so luong ton kho theo ID")
    print("4. Thoat chuong trinh")

inventory_list = [
    {"id": "G01", "name": "Gao te",  "quantity": 50},
    {"id": "G02", "name": "Mi tom", "quantity": 120}
]
def show_inventory(inventory_list):
    if not inventory_list:
        print("Kho hàng hiện đang trống!\n")
        return
    print("\n{:<10} {:<20} {:<10}".format("ID", "Tên hàng hóa", "Số lượng"))
    print("-" * 45)
    for item in inventory_list:
        print("{:<10} {:<20} {:<10}".format(item['id'], item['name'], item['quantity']))
    print()

def add_item(inventory_list):
    while True:
        item_id = input("Nhập mã hàng hóa (ID): ").strip()
        if item_id:
            break
        print(" Mã hàng hóa không được để trống!")

    while True:
        item_name = input("Nhập tên hàng hóa: ").strip()
        if item_name:
            break
        print("Tên hàng hóa không được để trống!")

    while True:
        try:
            quantity = int(input("Nhập số lượng: "))
            if quantity > 0:
                break
            else:
                print("Số lượng phải lớn hơn 0!")
        except ValueError:
            print("Vui lòng nhập số nguyên hợp lệ!")

    inventory_list.append({'id': item_id, 'name': item_name, 'quantity': quantity})
    print("Thêm hàng hóa vào kho thành công!\n")


def update_quantity(inventory_list):
    item_id = input("Nhập mã hàng hóa cần cập nhật: ").strip()
    found = False
    for item in inventory_list:
        if item['id'] == item_id:
            found = True
            while True:
                try:
                    new_quantity = int(input("Nhập số lượng mới: "))
                    if new_quantity > 0:
                        item['quantity'] = new_quantity
                        print("Cập nhật số lượng thành công!\n")
                        break
                    else:
                        print(" Số lượng phải lớn hơn 0!")
                except ValueError:
                    print("Vui lòng nhập số nguyên hợp lệ!")
            break
    if not found:
        print(f"Không tìm thấy hàng hóa có mã {item_id}!\n")

def main():
    while True:
        menu() 
        choice = input("Chọn chức năng (1-4): ").strip()

        match choice:
            case '1':
                show_inventory(inventory_list)
            case '2':
                add_item(inventory_list)
            case '3':
                update_quantity(inventory_list)
            case '4':
                print("Tạm biệt! Chương trình đã kết thúc.")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!\n")

main()