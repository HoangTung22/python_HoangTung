import mysql.connector
from mysql.connector import Error

def connect_mysql(host, user, password, database):
    """
    Hàm kết nối đến MySQL Database.
    Trả về đối tượng connection nếu thành công, hoặc None nếu thất bại.
    """
    try:
        connection = mysql.connector.connect(
            host='localhost',          # ví dụ: 'localhost'
            user='root',          # ví dụ: 'root'
            password='',  # ví dụ: '123456'
            database='quanlynhathuocankhang'   # ví dụ: 'quanly_thuoc'
        )

        if connection.is_connected():
            db_info = connection.get_server_info()
            print(f"✅ Đã kết nối tới MySQL Server version {db_info}")
            cursor = connection.cursor()
            cursor.execute("SELECT DATABASE();")
            record = cursor.fetchone()
            print(f"📂 Đang sử dụng cơ sở dữ liệu: {record[0]}")
            return connection

    except Error as e:
        print(f"❌ Lỗi khi kết nối MySQL: {e}")
        return None
