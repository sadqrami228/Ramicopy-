import os
import tkinter as tk
from tkinter import filedialog, messagebox


def rename_ico_files():
    # إخفاء النافذة الرئيسية الفارغة
    root = tk.Tk()
    root.withdraw()

    # فتح نافذة لاختيار القرص أو المجلد
    folder_selected = filedialog.askdirectory(
        title="اختر القرص أو المجلد للبحث فيه"
    )

    if not folder_selected:
        return  # الخروج إذا ألغى المستخدم الاختيار

    renamed_count = 0

    # البحث في جميع المجلدات والمجلدات الفرعية
    for dirpath, dirnames, filenames in os.walk(folder_selected):
        counter = 1
        for filename in filenames:
            # التحقق من أن الصيغة هي ico (بغض النظر عن حالة الأحرف)
            if filename.lower().endswith(".ico"):
                old_path = os.path.join(dirpath, filename)

                # تخطي الملف إذا كان اسمه poster.ico بالفعل
                if filename.lower() == "poster.ico":
                    continue

                new_name = "poster.ico"
                new_path = os.path.join(dirpath, new_name)

                # إذا كان هناك ملف باسم poster.ico مسبقاً، يتم ترقيم الملفات الجديدة
                while os.path.exists(new_path):
                    new_name = f"poster_{counter}.ico"
                    new_path = os.path.join(dirpath, new_name)
                    counter += 1

                try:
                    os.rename(old_path, new_path)
                    renamed_count += 1
                except Exception as e:
                    print(f"تعذر تغيير اسم {old_path}: {e}")

    # إظهار رسالة عند الانتهاء
    messagebox.showinfo(
        "تمت العملية", f"تم تغيير اسم {renamed_count} ملف بنجاح إلى poster.ico"
    )


if __name__ == "__main__":
    rename_ico_files()
