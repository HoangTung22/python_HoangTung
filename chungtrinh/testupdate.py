from common.updatedanhmuc import update_danhmuc

id_dm = input("Nhập id: ")
ten_danhmuc = input("Nhập tên danh mục: ")
mota_moi = input("Nhập mô tả: ")

update_danhmuc(id_dm, ten_danhmuc, mota_moi)
