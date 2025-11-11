from mysql.connector import Error
from ketnoidb.ketnoi_mysql import connect_mysql

def delete_danhmuc(id):
    """
    Xóa một danh mục khỏi bảng 'danhmuc' theo ID.
    Tự động gọi connect_mysql() để kết nối MySQL.
    """
    connection = None
    try:
        # 🔌 Kết nối MySQL qua hàm sẵn có
        connection = connect_mysql('localhost', 'root', '', 'quanlynhathuocankhang')

        if connection and connection.is_connected():
            cursor = connection.cursor()
            sql = "DELETE FROM danhmuc WHERE id = %s"
            cursor.execute(sql, (id,))
            connection.commit()

            if cursor.rowcount > 0:
                print(f"🗑️ Đã xóa danh mục có ID = {id} thành công!")
            else:
                print(f"⚠️ Không tìm thấy danh mục có ID = {id} để xóa.")

    except Error as e:
        print(f"❌ Lỗi khi xóa danh mục: {e}")

    finally:
        if connection:
            cursor.close()
            connection.close()
