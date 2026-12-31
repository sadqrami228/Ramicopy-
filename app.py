import os
import shutil
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


class CopyApplication:

    def __init__(self, root):
        self.root = root
        self.root.title("برنامج النسخ المتعدد")
        self.root.geometry("760x690")
        self.root.minsize(650, 640)
        self.root.configure(bg="#f2f4f8")

        self.source = ""
        self.targets = []

        self.replace_var = tk.BooleanVar(value=True)

        self.setup_style()
        self.create_widgets()

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("Treeview", font=("Arial", 11), rowheight=30)

        style.configure("Treeview.Heading", font=("Arial", 11, "bold"))

        style.configure("TProgressbar", thickness=18)

    def create_widgets(self):
        # العنوان
        title = tk.Label(
            self.root,
            text="برنامج النسخ المتعدد",
            font=("Arial", 20, "bold"),
            bg="#f2f4f8",
            fg="#17365d",
        )
        title.pack(pady=10)

        # المصدر
        source_frame = tk.LabelFrame(
            self.root,
            text="  العنصر المصدر  ",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=12,
            pady=10,
        )
        source_frame.pack(fill="x", padx=20, pady=6)

        self.source_label = tk.Label(
            source_frame,
            text="لم يتم اختيار ملف أو مجلد",
            bg="white",
            Fg="#777777",
            font=("Arial", 10),
            anchor="e",
        )
        self.source_label.pack(fill="x", pady=4)

        buttons = tk.Frame(source_frame, bg="white")
        buttons.pack(fill="x")

        tk.Button(
            buttons,
            text="اختيار ملف",
            command=self.select_file,
            bg="#2563eb",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=15,
        ).pack(side="right", padx=5)

        tk.Button(
            buttons,
            text="اختيار مجلد",
            command=self.select_folder,
            bg="#0f766e",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=15,
        ).pack(side="right", padx=5)

        # المجلدات المستهدفة
        target_frame = tk.LabelFrame(
            self.root,
            text="  المجلدات المستهدفة  ",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=12,
            pady=8,
        )
        target_frame.pack(fill="both", expand=True, padx=20, pady=6)

        self.target_list = tk.Listbox(
            target_frame,
            font=("Arial", 11),
            height=6,
            justify="right",
            selectmode=tk.EXTENDED,
            bg="#fafafa",
            selectbackground="#2563eb",
            activestyle="none",
        )
        self.target_list.pack(fill="both", expand=True, pady=6)

        target_buttons = tk.Frame(target_frame, bg="white")
        target_buttons.pack(fill="x")

        tk.Button(
            target_buttons,
            text="إضافة مجلدات (متعدد)",
            command=self.add_multiple_targets,
            bg="#1d4ed8",
            fg="white",
            font=("Arial", 10, "bold"),
        ).pack(side="right", padx=4)

        tk.Button(
            target_buttons,
            text="إضافة مجلد واحد",
            command=self.add_target,
            bg="#2563eb",
            fg="white",
            font=("Arial", 10, "bold"),
        ).pack(side="right", padx=4)

        tk.Button(
            target_buttons,
            text="حذف المحدد",
            command=self.remove_target,
            bg="#dc2626",
            fg="white",
            font=("Arial", 10, "bold"),
        ).pack(side="right", padx=4)

        tk.Button(
            target_buttons,
            text="مسح القائمة",
            command=self.clear_targets,
            bg="#64748b",
            fg="white",
            font=("Arial", 10, "bold"),
        ).pack(side="right", padx=4)

        # إعدادات النسخ
        settings = tk.LabelFrame(
            self.root,
            text="  إعدادات النسخ  ",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=10,
            pady=8,
        )
        settings.pack(fill="x", padx=20, pady=5)

        tk.Checkbutton(
            settings,
            text="استبدال الملفات تلقائيًا في حال وجود تطابق",
            variable=self.replace_var,
            bg="white",
            font=("Arial", 11),
            anchor="e",
        ).pack(fill="x")

        # التقدم
        progress_frame = tk.Frame(self.root, bg="#f2f4f8")
        progress_frame.pack(fill="x", padx=20, pady=5)

        self.status_label = tk.Label(
            progress_frame,
            text="جاهز للنسخ",
            bg="#f2f4f8",
            font=("Arial", 10),
            anchor="e",
        )
        self.status_label.pack(fill="x")

        self.progress = ttk.Progressbar(progress_frame, mode="determinate")
        self.progress.pack(fill="x", pady=4)

        # زر بدء النسخ
        self.start_button = tk.Button(
            self.root,
            text="▶ بدء النسخ",
            command=self.start_copy,
            bg="#16a34a",
            fg="white",
            font=("Arial", 14, "bold"),
            height=2,
            cursor="hand2",
        )
        self.start_button.pack(fill="x", padx=20, pady=(5, 15))

    # اختيار ملف
    def select_file(self):
        path = filedialog.askopenfilename()
        if path:
            self.source = path
            self.source_label.config(text=path, fg="#15803d")

    # اختيار مجلد
    def select_folder(self):
        path = filedialog.askdirectory()
        if path:
            self.source = path
            self.source_label.config(text=path, fg="#15803d")

    # إضافة مجلد مستهدف واحد
    def add_target(self):
        path = filedialog.askdirectory()
        if path:
            if path in self.targets:
                messagebox.showwarning(
                    "تنبيه", "هذا المجلد موجود بالفعل في القائمة"
                )
                return

            self.targets.append(path)
            self.target_list.insert(tk.END, path)

    # إضافة مجلدات متعددة دفعة واحدة
    def add_multiple_targets(self):
        parent = filedialog.askdirectory(
            title="اختر المجلد الرئيسي الذي يحتوي على المجلدات المستهدفة"
        )
        if not parent:
            return

        subfolders = [
            f.path
            for f in os.scandir(parent)
            if f.is_dir() and not f.name.startswith(".")
        ]
        if not subfolders:
            if parent not in self.targets:
                self.targets.append(parent)
                self.target_list.insert(tk.END, parent)
            return

        win = tk.Toplevel(self.root)
        win.title("تحديد مجلدات متعددة")
        win.geometry("520x430")
        win.configure(bg="#f2f4f8")
        win.grab_set()

        tk.Label(
            win,
            text="حدد المجلدات المطلوبة (اضغط Ctrl أو اسحب بالفأرة للتحديد المتعدد):",
            font=("Arial", 10, "bold"),
            bg="#f2f4f8",
        ).pack(pady=10)

        lb = tk.Listbox(
            win, selectmode=tk.EXTENDED, font=("Arial", 11), justify="right"
        )
        lb.pack(fill="both", expand=True, padx=15, pady=5)

        for sf in sorted(subfolders):
            lb.insert(tk.END, sf)

        def select_all():
            lb.select_set(0, tk.END)

        def confirm():
            selected = [lb.get(i) for i in lb.curselection()]
            added = 0
            for item in selected:
                if item not in self.targets:
                    self.targets.append(item)
                    self.target_list.insert(tk.END, item)
                    added += 1
            win.destroy()

        btn_f = tk.Frame(win, bg="#f2f4f8")
        btn_f.pack(pady=10)
        tk.Button(
            btn_f,
            text="تحديد الكل",
            font=("Arial", 10, "bold"),
            bg="#64748b",
            fg="white",
            padx=12,
            command=select_all,
        ).pack(side="right", padx=5)
        tk.Button(
            btn_f,
            text="إضافة المحدد للقائمة",
            font=("Arial", 10, "bold"),
            bg="#16a34a",
            fg="white",
            padx=15,
            command=confirm,
        ).pack(side="right", padx=5)

    # حذف المجلد المحدد
    def remove_target(self):
        selected = self.target_list.curselection()
        if not selected:
            messagebox.showwarning("تنبيه", "يرجى تحديد مجلد لحذفه")
            return

        for index in reversed(selected):
            self.target_list.delete(index)
            self.targets.pop(index)

    # مسح القائمة
    def clear_targets(self):
        self.targets.clear()
        self.target_list.delete(0, tk.END)

    # بدء النسخ
    def start_copy(self):
        if not self.source:
            messagebox.showwarning("تنبيه", "يرجى اختيار الملف أو المجلد المصدر")
            return

        if not os.path.exists(self.source):
            messagebox.showerror("خطأ", "المصدر المحدد غير موجود")
            return

        if not self.targets:
            messagebox.showwarning(
                "تنبيه", "يرجى إضافة مجلد مستهدف واحد على الأقل"
            )
            return

        # منع النسخ إلى داخل المصدر أو إلى نفس المصدر
        source = os.path.realpath(self.source)

        for target in self.targets:
            target_real = os.path.realpath(target)

            if target_real == source or (
                os.path.isdir(source)
                and os.path.commonpath([source, target_real]) == source
            ):
                messagebox.showerror(
                    "خطأ",
                    "لا يمكن النسخ إلى المصدر نفسه أو إلى مجلد داخله:\n"
                    + target,
                )
                return

        self.start_button.config(state="disabled")
        self.progress["value"] = 0

