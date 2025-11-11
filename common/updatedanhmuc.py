from mysql.connector import Error
from ketnoidb.ketnoi_mysql import connect_mysql  # sử dụng lại file kết nối có sẵn

def update_danhmuc(id, ten_moi, mota_moi):
    """
    Cập nhật tên và mô tả của danh mục theo ID.

    ⚙️ Tham số:
        - id_danhmuc: ID danh mục cần cập nhật (int)
        - ten_moi: tên danh mục mới (str)
        - mota_moi: mô tả mới (str)
    """
    connection = None
    try:
        # 🔌 Kết nối MySQL từ hàm có sẵn
        connection = connect_mysql('localhost', 'root', '', 'quanlynhathuocankhang')

        if connection and connection.is_connected():
            cursor = connection.cursor()

            sql = """
                UPDATE danhmuc 
                SET ten_danhmuc = %s, mota = %s 
                WHERE id = %s
            """
            values = (ten_moi, mota_moi, id)
            cursor.execute(sql, values)
            connection.commit()

            if cursor.rowcount > 0:
                print(f"✅ Đã cập nhật danh mục ID = {id} thành công!")
            else:
                print(f"⚠️ Không tìm thấy danh mục có ID = {id} để cập nhật.")

    except Error as e:
        print(f"❌ Lỗi khi cập nhật danh mục: {e}")

    finally:
        if connection:
            cursor.close()
            connection.close()
