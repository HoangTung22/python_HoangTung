from common.insertdanhmuc import insert_danhmuc

while True:
    ten_danhmuc = input("Nhập tên danh mục: ")
    mota = input("Nhập mô tả: ")
    insert_danhmuc(ten_danhmuc, mota)
    con = input("TIẾP TỤC (Y) - THOÁT (phím bất kỳ): ")
    if con.upper() != "Y":
        break
