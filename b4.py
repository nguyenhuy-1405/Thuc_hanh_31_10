
import random

free_blocks = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

files = {}

def linked_allocation(filename, n_blocks):
    """Tạo file theo phương pháp Linked Allocation"""
    global free_blocks
    if n_blocks > len(free_blocks):
        print("❌ Không đủ block trống để tạo file!")
        return
    
    allocated = random.sample(free_blocks, n_blocks)
    for b in allocated:
        free_blocks.remove(b)

    
    files[filename] = {
        "type": "linked",
        "blocks": allocated
    }

    print(f"✅ File '{filename}' được tạo (Linked Allocation).")
    print(f"   Chuỗi block được sử dụng: {allocated}")


def indexed_allocation(filename, n_blocks):
    """Tạo file theo phương pháp Indexed Allocation"""
    global free_blocks
    if n_blocks + 1 > len(free_blocks):
        print("❌ Không đủ block trống để tạo file!")
        return

    index_block = random.choice(free_blocks)
    free_blocks.remove(index_block)

    data_blocks = random.sample(free_blocks, n_blocks)
    for b in data_blocks:
        free_blocks.remove(b)

    files[filename] = {
        "type": "indexed",
        "index": index_block,
        "blocks": data_blocks
    }

    print(f"✅ File '{filename}' được tạo (Indexed Allocation).")
    print(f"   Block chỉ mục: {index_block}")
    print(f"   Các block dữ liệu: {data_blocks}")


def delete_file(filename):
    """Xóa file và trả lại block"""
    global free_blocks
    if filename not in files:
        print("❌ File không tồn tại!")
        return

    file_info = files.pop(filename)
    if file_info["type"] == "linked":
        free_blocks.extend(file_info["blocks"])
        print(f"🗑️  Đã xóa file '{filename}', trả lại block: {file_info['blocks']}")
    else:
        free_blocks.append(file_info["index"])
        free_blocks.extend(file_info["blocks"])
        print(f"🗑️  Đã xóa file '{filename}', trả lại block: {[file_info['index']] + file_info['blocks']}")


def show_status():
    print("\n--- Danh sách file hiện tại ---")
    if not files:
        print("Không có file nào được lưu.")
    else:
        for name, info in files.items():
            if info["type"] == "linked":
                print(f"File {name} (Linked) -> Blocks: {info['blocks']}")
            else:
                print(f"File {name} (Indexed) -> Index: {info['index']} | Data: {info['blocks']}")
    print("Block trống hiện tại:", sorted(free_blocks))


def menu():
    print("\n========== MÔ PHỎNG PHÂN PHỐI FILE ==========")
    print("1. Tạo file (Linked Allocation)")
    print("2. Tạo file (Indexed Allocation)")
    print("3. Xóa file")
    print("4. Xem danh sách file và block trống")
    print("0. Thoát")
    print("=============================================")


while True:
    menu()
    choice = input("Chọn chức năng: ")

    if choice == "1":
        filename = input("Nhập tên file: ")
        n = int(input("Số block cần cấp phát: "))
        linked_allocation(filename, n)
    elif choice == "2":
        filename = input("Nhập tên file: ")
        n = int(input("Số block cần cấp phát: "))
        indexed_allocation(filename, n)
    elif choice == "3":
        filename = input("Nhập tên file cần xóa: ")
        delete_file(filename)
    elif choice == "4":
        show_status()
    elif choice == "0":
        print("✅ Kết thúc chương trình.")
        break
    else:
        print("❌ Lựa chọn không hợp lệ, vui lòng chọn lại.")
