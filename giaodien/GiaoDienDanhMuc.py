import tkinter as tk
from tkinter import ttk, messagebox
from mysql.connector import Error
from ketnoidb.ketnoi_mysql import connect_mysql


# 🧩 Hàm thêm danh mục
def insert_danhmuc():
    ten = entry_ten.get()
    mota = entry_mota.get()

    if ten == "":
        messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập tên danh mục!")
        return

    try:
        conn = connect_mysql('localhost', 'root', '', 'quanlynhathuocankhang')
        cursor = conn.cursor()
        sql = "INSERT INTO danhmuc (ten_danhmuc, mota) VALUES (%s, %s)"
        cursor.execute(sql, (ten, mota))
        conn.commit()
        messagebox.showinfo("Thành công", f"Đã thêm danh mục '{ten}'!")
        show_danhmuc()
    except Error as e:
        messagebox.showerror("Lỗi", f"Lỗi khi thêm danh mục: {e}")
    finally:
        cursor.close()
        conn.close()


# 🧩 Hàm cập nhật danh mục
def update_danhmuc():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Chưa chọn", "Vui lòng chọn danh mục cần sửa!")
        return

    id_dm = tree.item(selected)['values'][0]
    ten = entry_ten.get()
    mota = entry_mota.get()

    if ten == "":
        messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập tên danh mục!")
        return

    try:
        conn = connect_mysql('localhost', 'root', '', 'quanlynhathuocankhang')
        cursor = conn.cursor()
        sql = "UPDATE danhmuc SET ten_danhmuc = %s, mota = %s WHERE id = %s"
        cursor.execute(sql, (ten, mota, id_dm))
        conn.commit()
        messagebox.showinfo("Thành công", "Đã cập nhật danh mục thành công!")
        show_danhmuc()
    except Error as e:
        messagebox.showerror("Lỗi", f"Lỗi khi cập nhật: {e}")
    finally:
        cursor.close()
        conn.close()


# 🧩 Hàm xóa danh mục
def delete_danhmuc():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Chưa chọn", "Vui lòng chọn danh mục cần xóa!")
        return

    id_dm = tree.item(selected)['values'][0]
    confirm = messagebox.askyesno("Xác nhận", "Bạn có chắc muốn xóa danh mục này?")
    if not confirm:
        return

    try:
        conn = connect_mysql('localhost', 'root', '', 'quanlynhathuocankhang')
        cursor = conn.cursor()
        sql = "DELETE FROM danhmuc WHERE id = %s"
        cursor.execute(sql, (id_dm,))
        conn.commit()
        messagebox.showinfo("Thành công", "Đã xóa danh mục thành công!")
        show_danhmuc()
    except Error as e:
        messagebox.showerror("Lỗi", f"Lỗi khi xóa: {e}")
    finally:
        cursor.close()
        conn.close()


# 🧩 Hàm hiển thị danh mục
def show_danhmuc():
    for item in tree.get_children():
        tree.delete(item)

    try:
        conn = connect_mysql('localhost', 'root', '', 'quanlynhathuocankhang')
        cursor = conn.cursor()
        cursor.execute("SELECT id, ten_danhmuc, mota FROM danhmuc")
        rows = cursor.fetchall()
        for row in rows:
            tree.insert("", tk.END, values=row)
    except Error as e:
        messagebox.showerror("Lỗi", f"Lỗi khi lấy dữ liệu: {e}")
    finally:
        cursor.close()
        conn.close()


# 🧩 Khi click vào bảng, hiển thị dữ liệu lên ô nhập
def on_tree_select(event):
    selected = tree.focus()
    if not selected:
        return
    data = tree.item(selected)['values']
    entry_ten.delete(0, tk.END)
    entry_ten.insert(0, data[1])
    entry_mota.delete(0, tk.END)
    entry_mota.insert(0, data[2])


# === Giao diện chính ===
root = tk.Tk()
root.title("Quản lý Danh Mục - Nhà thuốc An Khang")
root.geometry("700x500")
root.resizable(False, False)

# --- Form nhập ---
frame_form = tk.Frame(root)
frame_form.pack(pady=10)

tk.Label(frame_form, text="Tên danh mục:").grid(row=0, column=0, padx=5, pady=5)
entry_ten = tk.Entry(frame_form, width=40)
entry_ten.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_form, text="Mô tả:").grid(row=1, column=0, padx=5, pady=5)
entry_mota = tk.Entry(frame_form, width=40)
entry_mota.grid(row=1, column=1, padx=5, pady=5)

# --- Nút chức năng ---
frame_btn = tk.Frame(root)
frame_btn.pack(pady=10)

tk.Button(frame_btn, text="➕ Thêm", command=insert_danhmuc, width=10).grid(row=0, column=0, padx=10)
tk.Button(frame_btn, text="✏️ Sửa", command=update_danhmuc, width=10).grid(row=0, column=1, padx=10)
tk.Button(frame_btn, text="🗑️ Xóa", command=delete_danhmuc, width=10).grid(row=0, column=2, padx=10)
tk.Button(frame_btn, text="🔄 Làm mới", command=show_danhmuc, width=10).grid(row=0, column=3, padx=10)

# --- Bảng hiển thị ---
columns = ("id", "ten_danhmuc", "mota")
tree = ttk.Treeview(root, columns=columns, show="headings", height=12)
tree.heading("id", text="ID")
tree.heading("ten_danhmuc", text="Tên danh mục")
tree.heading("mota", text="Mô tả")

tree.column("id", width=50)
tree.column("ten_danhmuc", width=200)
tree.column("mota", width=300)
tree.pack(pady=10)
tree.bind("<<TreeviewSelect>>", on_tree_select)

# --- Load dữ liệu ban đầu ---
show_danhmuc()

root.mainloop()
