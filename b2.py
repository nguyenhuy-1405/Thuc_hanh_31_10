PAGE_SIZE = 1024  
NUM_FRAMES = 8


page_table = {
    0: 3,
    1: 7,
    2: 1,
    3: 5
}

def translate_logical_address(la: int):
    if la < 0:
        return None, None, None, "Địa chỉ logic không thể âm."

    page = la // PAGE_SIZE
    offset = la % PAGE_SIZE

    if page not in page_table:
        return page, offset, None, f"Page fault: Trang {page} không tồn tại trong bảng trang."

    frame = page_table[page]

    
    if not (0 <= frame < NUM_FRAMES):
        return page, offset, None, f"Lỗi: Khung {frame} nằm ngoài số khung vật lý (0..{NUM_FRAMES-1})."

    physical_address = frame * PAGE_SIZE + offset
    return page, offset, physical_address, None


def main():
    print("=== Paging Simulation (1 KB/page, 8 frames) ===")
    print("Bảng trang A: 0→3, 1→7, 2→1, 3→5")
    print("Nhập địa chỉ logic (byte). Gõ 'q' để thoát.")
    while True:
        s = input("Logical Address = ")
        if s.strip().lower() == 'q':
            break
        try:
            la = int(s)
        except ValueError:
            print("Vui lòng nhập số nguyên hoặc 'q' để thoát.")
            continue

        page, offset, pa, err = translate_logical_address(la)
        if err:
        
            if page is not None and offset is not None:
                print(f"→ page = {page}, offset = {offset}  |  {err}")
            else:
                print(f"→ {err}")
        else:
            frame = page_table[page]
            print(f"→ page = {page}, offset = {offset} | frame = {frame} ⇒ Physical Address = {pa}")

if __name__ == "__main__":
    main()