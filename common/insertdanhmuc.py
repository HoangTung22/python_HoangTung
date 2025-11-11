import mysql.connector
from mysql.connector import Error

def insert_danhmuc(ten_danhmuc, mota):
    """
    Thêm một danh mục mới vào bảng 'danhmuc' (tự động kết nối MySQL).

    ⚙️ Tham số:
        - ten_danhmuc: tên danh mục (str)
        - mota: mô tả danh mục (str)
    """
    try:
        # 🔌 Kết nối MySQL (bạn thay thông tin phù hợp)
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="quanlynhathuocankhang"
        )

        if connection.is_connected():
            cursor = connection.cursor()
            sql = "INSERT INTO danhmuc (ten_danhmuc, mota) VALUES (%s, %s)"
            values = (ten_danhmuc, mota)
            cursor.execute(sql, values)
            connection.commit()
            print(f"✅ Đã thêm danh mục '{ten_danhmuc}' thành công! ID mới: {cursor.lastrowid}")

    except Error as e:
        print(f"❌ Lỗi khi thêm danh mục: {e}")

    finally:
        # Đóng cursor và connection nếu có
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()
