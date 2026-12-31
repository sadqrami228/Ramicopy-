%%writefile app.py
# 
import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import threading


class CopyApplication:
    def __init__(self, root):
        self.root = root
        self.root.title("برنامج النسخ المتعدد")
        self.root.geometry("750x570")
        self.root.minsize(650, 500)
        self.root.configure(bg="#f2f4f8")

        self.source = ""
        self.targets = []

        self.replace_var = tk.BooleanVar(value=True)

        self.setup_style()
        self.create_widgets()

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            font=("Arial", 11),
            rowheight=30
        )

        style.configure(
            "Treeview.Heading",
            font=("Arial", 11, "bold")
        )

        style.configure(
            "TProgressbar",
            thickness=18
        )

    def create_widgets(self):

        # العنوان
        title = tk.Label(
            self.root,
            text="برنامج النسخ المتعدد",
            font=("Arial", 22, "bold"),
            bg="#f2f4f8",
            fg="#17365d"
        )
        title.pack(pady=15)

        # المصدر
        source_frame = tk.LabelFrame(
            self.root,
            text="  العنصر المصدر  ",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=12,
            pady=12
        )
        source_frame.pack(fill="x", padx=20, pady=8)

        self.source_label = tk.Label(
            source_frame,
            text="لم يتم اختيار ملف أو مجلد",
            bg="white",
            fg="#777777",
            font=("Arial", 10),
            anchor="e"
        )
        self.source_label.pack(fill="x", pady=5)

        buttons = tk.Frame(source_frame, bg="white")
        buttons.pack(fill="x")

        tk.Button(
            buttons,
            text="اختيار ملف",
            command=self.select_file,
            bg="#2563eb",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=15
        ).pack(side="right", padx=5)

        tk.Button(
            buttons,
            text="اختيار مجلد",
            command=self.select_folder,
            bg="#0f766e",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=15
        ).pack(side="right", padx=5)

        # المجلدات المستهدفة
        target_frame = tk.LabelFrame(
            self.root,
            text="  المجلدات المستهدفة  ",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=12,
            pady=10
        )
        target_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=8
        )

        self.target_list = tk.Listbox(
            target_frame,
            font=("Arial", 11),
            height=8,
            justify="right",
            selectmode=tk.SINGLE,
            bg="#fafafa",
            selectbackground="#2563eb",
            activestyle="none"
        )
        self.target_list.pack(
            fill="both",
            expand=True,
            pady=8
        )

        target_buttons = tk.Frame(
            target_frame,
            bg="white"
        )
        target_buttons.pack(fill="x")

        tk.Button(
            target_buttons,
            text="إضافة مجلد",
            command=self.add_target,
            bg="#2563eb",
            fg="white",
            font=("Arial", 10, "bold")
        ).pack(side="right", padx=4)

        tk.Button(
            target_buttons,
            text="حذف المحدد",
            command=self.remove_target,
            bg="#dc2626",
            fg="white",
            font=("Arial", 10, "bold")
        ).pack(side="right", padx=4)

        tk.Button(
            target_buttons,
            text="مسح القائمة",
            command=self.clear_targets,
            bg="#64748b",
            fg="white",
            font=("Arial", 10, "bold")
        ).pack(side="right", padx=4)

        # إعدادات النسخ
        settings = tk.LabelFrame(
            self.root,
            text="  إعدادات النسخ  ",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=10,
            pady=10
        )
        settings.pack(fill="x", padx=20, pady=5)

        tk.Checkbutton(
            settings,
            text="استبدال الملفات تلقائيًا في حال وجود تطابق",
            variable=self.replace_var,
            bg="white",
            font=("Arial", 11),
            anchor="e"
        ).pack(fill="x")

        # التقدم
        progress_frame = tk.Frame(
            self.root,
            bg="#f2f4f8"
        )
        progress_frame.pack(fill="x", padx=20, pady=8)

        self.status_label = tk.Label(
            progress_frame,
            text="جاهز للنسخ",
            bg="#f2f4f8",
            font=("Arial", 10),
            anchor="e"
        )
        self.status_label.pack(fill="x")

        self.progress = ttk.Progressbar(
            progress_frame,
            mode="determinate"
        )
        self.progress.pack(fill="x", pady=5)

        # زر بدء النسخ
        self.start_button = tk.Button(
            self.root,
            text="بدء النسخ",
            command=self.start_copy,
            bg="#16a34a",
            fg="white",
            font=("Arial", 14, "bold"),
            height=2,
            cursor="hand2"
        )
        self.start_button.pack(
            fill="x",
            padx=20,
            pady=12
        )

    # اختيار ملف
    def select_file(self):
        path = filedialog.askopenfilename()

        if path:
            self.source = path
            self.source_label.config(
                text=path,
                fg="#15803d"
            )

    # اختيار مجلد
    def select_folder(self):
        path = filedialog.askdirectory()

        if path:
            self.source = path
            self.source_label.config(
                text=path,
                fg="#15803d"
            )

    # إضافة مجلد مستهدف
    def add_target(self):
        path = filedialog.askdirectory()

        if path:
            if path in self.targets:
                messagebox.showwarning(
                    "تنبيه",
                    "هذا المجلد موجود بالفعل في القائمة"
                )
                return

            self.targets.append(path)
            self.target_list.insert(tk.END, path)

    # حذف المجلد المحدد
    def remove_target(self):
        selected = self.target_list.curselection()

        if not selected:
            messagebox.showwarning(
                "تنبيه",
                "يرجى تحديد مجلد لحذفه"
            )
            return

        index = selected[0]

        self.target_list.delete(index)
        self.targets.pop(index)

    # مسح القائمة
    def clear_targets(self):
        self.targets.clear()
        self.target_list.delete(0, tk.END)

    # بدء النسخ
    def start_copy(self):

        if not self.source:
            messagebox.showwarning(
                "تنبيه",
                "يرجى اختيار الملف أو المجلد المصدر"
            )
            return

        if not os.path.exists(self.source):
            messagebox.showerror(
                "خطأ",
                "المصدر المحدد غير موجود"
            )
            return

        if not self.targets:
            messagebox.showwarning(
                "تنبيه",
                "يرجى إضافة مجلد مستهدف واحد على الأقل"
            )
            return

        # منع النسخ إلى داخل المصدر أو إلى نفس المصدر
        source = os.path.realpath(self.source)

        for target in self.targets:
            target_real = os.path.realpath(target)

            if (
                target_real == source
                or (
                    os.path.isdir(source)
                    and os.path.commonpath(
                        [source, target_real]
                    ) == source
                )
            ):
                messagebox.showerror(
                    "خطأ",
                    "لا يمكن النسخ إلى المصدر نفسه أو إلى مجلد داخله:\n"
                    + target
                )
                return

        self.start_button.config(state="disabled")
        self.progress["value"] = 0

        threading.Thread(
            target=self.copy_worker,
            daemon=True
        ).start()

    # تنفيذ النسخ
    def copy_worker(self):

        success = 0
        failed = 0
        errors = []

        total = len(self.targets)

        for index, target in enumerate(self.targets, 1):

            try:
                source = self.source

                if os.path.isfile(source):

                    destination = os.path.join(
                        target,
                        os.path.basename(source)
                    )

                    if os.path.exists(destination):
                        if self.replace_var.get():
                            shutil.copy2(
                                source,
                                destination
                            )
                        else:
                            raise FileExistsError(
                                "الملف موجود بالفعل"
                            )
                    else:
                        shutil.copy2(
                            source,
                            destination
                        )

                elif os.path.isdir(source):

                    destination = os.path.join(
                        target,
                        os.path.basename(
                            os.path.normpath(source)
                        )
                    )

                    if os.path.exists(destination):

                        if self.replace_var.get():
                            shutil.copytree(
                                source,
                                destination,
                                dirs_exist_ok=True,
                                copy_function=shutil.copy2
                            )
                        else:
                            raise FileExistsError(
                                "المجلد موجود بالفعل"
                            )

                    else:
                        shutil.copytree(
                            source,
                            destination,
                            copy_function=shutil.copy2
                        )

                success += 1

            except Exception as error:
                failed += 1
                errors.append(
                    f"{target}: {error}"
                )

            percentage = (index / total) * 100

            self.root.after(
                0,
                self.update_progress,
                percentage,
                index,
                total
            )

        self.root.after(
            0,
            self.finish_copy,
            success,
            failed,
            errors
        )

    # تحديث شريط التقدم
    def update_progress(
        self,
        percentage,
        current,
        total
    ):

        self.progress["value"] = percentage

        self.status_label.config(
            text=f"جاري النسخ: {current} من {total}"
        )

    # الانتهاء
    def finish_copy(
        self,
        success,
        failed,
        errors
    ):

        self.start_button.config(state="normal")

        self.status_label.config(
            text="اكتملت عملية النسخ"
        )

        result = (
            "تم الانتهاء من عملية النسخ!\n\n"
            f"العمليات الناجحة: {success}\n"
            f"العمليات الفاشلة: {failed}"
        )

        if errors:
            result += "\n\nتفاصيل الأخطاء:\n"
            result += "\n".join(errors[:10])

            if len(errors) > 10:
                result += (
                    f"\n... وهناك {len(errors) - 10} أخطاء أخرى"
                )

        if failed:
            messagebox.showwarning(
                "نتيجة النسخ",
                result
            )
        else:
            messagebox.showinfo(
                "نجاح",
                result
            )


# تشغيل البرنامج
if __name__ == "__main__":

    root = tk.Tk()

    app = CopyApplication(root)

    root.mainloop()
