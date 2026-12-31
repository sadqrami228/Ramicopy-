import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image

# قائمة بأشهر صيغ الصور المدعومة
SUPPORTED_FORMATS = ('.png', '.jpg', '.jpeg', '.bmp', '.gif', '.tiff', '.webp')

def start_conversion():
    # فتح نافذة لاختيار القرص أو المجلد
    target_folder = filedialog.askdirectory(title="اختر القرص أو المجلد للبحث عن الصور")
    
    if not target_folder:
        return

    converted_count = 0
    error_count = 0

    # تحديث نص الحالة في الواجهة
    status_label.config(text="جاري البحث والتحويل... يرجى الانتظار", fg="blue")
    root.update()

    # البحث في القرص وجميع المجلدات الفرعية
    for foldername, subfolders, filenames in os.walk(target_folder):
        for filename in filenames:
            # التحقق من أن الملف هو صورة بناءً على امتداده
            if filename.lower().endswith(SUPPORTED_FORMATS):
                file_path = os.path.join(foldername, filename)
                
                # تحديد مسار واسم ملف الأيقونة الجديد في نفس مكان الصورة الأصلية
                base_name = os.path.splitext(filename)[0]
                ico_path = os.path.join(foldername, f"{base_name}.ico")

                # تخطي التحويل إذا كانت الأيقونة موجودة مسبقاً
                if os.path.exists(ico_path):
                    continue

                try:
                    with Image.open(file_path) as img:
                        # تحويل الصورة إلى نظام ألوان RGBA لدعم الشفافية والأيقونات بشكل سليم
                        img = img.convert("RGBA")
                        # حفظ الصورة بصيغة ICO مع تضمين المقاسات القياسية للأيقونات
                        img.save(ico_path, format='ICO', sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)])
                        converted_count += 1
                except Exception as e:
                    # تجاهل الملفات التالفة أو التي لا يملك البرنامج صلاحية الوصول إليها (مثل مجلدات النظام)
                    error_count += 1

    status_label.config(text="اكتملت العملية!", fg="green")
    messagebox.showinfo(
        "تم الانتهاء", 
        f"تم تحويل {converted_count} صورة بنجاح إلى صيغة ICO.\n(تم تخطي {error_count} ملف بسبب الصلاحيات أو التلف)"
    )

# إعداد الواجهة الرسومية البسيطة
root = tk.Tk()
root.title("محول الصور الشامل إلى ICO")
root.geometry("400x200")
root.resizable(False, False)

title_label = tk.Label(root, text="تحويل جميع صور القرص إلى أيقونات (ICO)", font=("Arial", 12, "bold"))
title_label.pack(pady=20)

select_btn = tk.Button(root, text="اختر القرص أو المجلد وابدأ", command=start_conversion, font=("Arial", 11), bg="#0078D7", fg="white", padx=15, pady=8)
select_btn.pack(pady=10)

status_label = tk.Label(root, text="في انتظار اختيار المسار...", font=("Arial", 10), fg="gray")
status_label.pack(pady=10)

root.mainloop()
