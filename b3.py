

pages = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3]
frames = []
frame_count = 3

def fifo():
    faults = 0
    queue = []
    for p in pages:
        if p not in queue:
            faults += 1
            if len(queue) < frame_count:
                queue.append(p)
            else:
                queue.pop(0)
                queue.append(p)
        print(f"Truy cập {p} -> Khung hiện tại: {queue}")
    print(f"Số lỗi trang (FIFO): {faults}")

def lru():
    faults = 0
    queue = []
    for i, p in enumerate(pages):
        if p not in queue:
            faults += 1
            if len(queue) < frame_count:
                queue.append(p)
            else:
                
                lru_page = min(queue, key=lambda x: pages[:i][::-1].index(x) if x in pages[:i] else float('inf'))
                queue.remove(lru_page)
                queue.append(p)
        print(f"Truy cập {p} -> Khung hiện tại: {queue}")
    print(f"Số lỗi trang (LRU): {faults}")


fifo()
print()
lru()
