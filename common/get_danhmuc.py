from mysql.connector import Error
from ketnoidb.ketnoi_mysql import connect_mysql  # sử dụng lại file kết nối có sẵn

def get_all_danhmuc():
    """
    Lấy danh sách tất cả danh mục trong bảng 'danhmuc'.
    Tự động kết nối MySQL và đóng sau khi truy vấn.
    """
    connection = None
    try:
        # 🔌 Kết nối MySQL
        connection = connect_mysql('localhost', 'root', '', 'quanlynhathuocankhang')

        if connection and connection.is_connected():
            cursor = connection.cursor()
            sql = "SELECT id, ten_danhmuc, mota FROM danhmuc"
            cursor.execute(sql)
            records = cursor.fetchall()

            if len(records) == 0:
                print("⚠️ Chưa có danh mục nào trong cơ sở dữ liệu.")
            else:
                print("\n📋 DANH SÁCH DANH MỤC:")
                print("-" * 50)
                for row in records:
                    print(f"🆔 ID: {row[0]} | 📦 Tên: {row[1]} | 📝 Mô tả: {row[2]}")

            return records  # Trả về danh sách tuple (id, tên, mô tả)

    except Error as e:
        print(f"❌ Lỗi khi lấy danh sách danh mục: {e}")
        return []

    finally:
        if connection:
            cursor.close()
            connection.close()
