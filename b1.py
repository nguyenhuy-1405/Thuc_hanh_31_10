

free_blocks = [3, 8, 7, 10]

def first_fit(blocks, size):
    for i in range(len(blocks)):
        if blocks[i] >= size:
            print(f"Tiến trình được cấp vào vùng nhớ {blocks[i]} MB (First Fit)")
            blocks[i] -= size
            return blocks
    print("Không đủ vùng nhớ để cấp phát!")
    return blocks

def best_fit(blocks, size):
    best_index = -1
    min_diff = float('inf')
    for i in range(len(blocks)):
        if blocks[i] >= size and (blocks[i] - size) < min_diff:
            min_diff = blocks[i] - size
            best_index = i
    if best_index != -1:
        print(f"Tiến trình được cấp vào vùng nhớ {blocks[best_index]} MB (Best Fit)")
        blocks[best_index] -= size
    else:
        print("Không đủ vùng nhớ để cấp phát!")
    return blocks

def worst_fit(blocks, size):
    worst_index = -1
    max_diff = -1
    for i in range(len(blocks)):
        if blocks[i] >= size and (blocks[i] - size) > max_diff:
            max_diff = blocks[i] - size
            worst_index = i
    if worst_index != -1:
        print(f"Tiến trình được cấp vào vùng nhớ {blocks[worst_index]} MB (Worst Fit)")
        blocks[worst_index] -= size
    else:
        print("Không đủ vùng nhớ để cấp phát!")
    return blocks

size = int(input("Nhập kích thước tiến trình cần cấp phát (MB): "))
strategy = input("Chọn chiến lược (first_fit / best_fit / worst_fit): ")

if strategy == "first_fit":
    free_blocks = first_fit(free_blocks, size)
elif strategy == "best_fit":
    free_blocks = best_fit(free_blocks, size)
elif strategy == "worst_fit":
    free_blocks = worst_fit(free_blocks, size)

print("Danh sách vùng nhớ còn lại:", free_blocks)
