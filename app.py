import os
import shutil
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


class CopyApplication:

    def __init__(self, root):
        self.root = root
        self.root.title("برنامج النسخ المتعدد")
        self.root.geometry("780x680")
        self.root.minsize(680, 620)
        self.root.configure(bg="#f2f4f8")

        self.source = ""
        self.targets = []
        self.overwrite_var = tk.BooleanVar(value=True)

        self.create_widgets()

    def create_widgets(self):
        # العنوان الرئيسي
        title_lbl = tk.Label(
            self.root,
            text="برنامج النسخ المتعدد",
            font=("Tahoma", 18, "bold"),
            bg="#f2f4f8",
            fg="#1e293b",
        )
        title_lbl.pack(pady=(15, 10))

        # --- قسم العنصر المصدر ---
        src_frame = tk.LabelFrame(
            self.root,
            text=" العنصر المصدر ",
            font=("Tahoma", 11, "bold"),
            bg="#f2f4f8",
            fg="#334155",
            padx=15,
            pady=10,
        )
        src_frame.pack(fill="x", padx=20, pady=5)

        self.src_label = tk.Label(
            src_frame,
            text="لم يتم اختيار ملف أو مجلد بعد...",
            font=("Tahoma", 10),
            bg="#ffffff",
            fg="#475569",
            relief="sunken",
            anchor="e",
            padx=10,
            pady=6,
        )
        self.src_label.pack(fill="x", pady=(0, 8))

        src_btns = tk.Frame(src_frame, bg="#f2f4f8")
        src_btns.pack(anchor="e")

        tk.Button(
            src_btns,
            text="اختيار مجلد",
            font=("Tahoma", 10, "bold"),
            bg="#10b981",
            fg="white",
            padx=15,
            pady=4,
            command=self.select_source_folder,
        ).pack(side="right", padx=5)
        tk.Button(
            src_btns,
            text="اختيار ملف",
            font=("Tahoma", 10, "bold"),
            bg="#3b82f6",
            fg="white",
            padx=15,
            pady=4,
            command=self.select_source_file,
        ).pack(side="right", padx=5)

        # --- قسم المجلدات المستهدفة ---
        tgt_frame = tk.LabelFrame(
            self.root,
            text=" المجلدات المستهدفة ",
            font=("Tahoma", 11, "bold"),
            bg="#f2f4f8",
            fg="#334155",
            padx=15,
            pady=10,
        )
        tgt_frame.pack(fill="both", expand=True, padx=20, pady=5)

        list_container = tk.Frame(tgt_frame, bg="#f2f4f8")
        list_container.pack(fill="both", expand=True)

        scrollbar = tk.Scrollbar(list_container)
        scrollbar.pack(side="left", fill="y")

        self.target_listbox = tk.Listbox(
            list_container,
            font=("Tahoma", 10),
            selectmode=tk.EXTENDED,
            justify="right",
            yscrollcommand=scrollbar.set,
            height=8,
        )
        self.target_listbox.pack(fill="both", expand=True)
        scrollbar.config(command=self.target_listbox.yview)

        tgt_btns = tk.Frame(tgt_frame, bg="#f2f4f8")
        tgt_btns.pack(fill="x", pady=(8, 0))

        tk.Button(
            tgt_btns,
            text="إضافة مجلدات (تحديد متعدد)",
            font=("Tahoma", 10, "bold"),
            bg="#2563eb",
            fg="white",
            padx=12,
            pady=4,
            command=self.add_multiple_folders,
        ).pack(side="right", padx=4)
        tk.Button(
            tgt_btns,
            text="إضافة مجلد واحد",
            font=("Tahoma", 10),
            bg="#0284c7",
            fg="white",
            padx=12,
            pady=4,
            command=self.add_single_folder,
        ).pack(side="right", padx=4)
        tk.Button(
            tgt_btns,
            text="حذف المحدد",
            font=("Tahoma", 10, "bold"),
            bg="#ef4444",
            fg="white",
            padx=12,
            pady=4,
            command=self.remove_selected,
        ).pack(side="right", padx=4)
        tk.Button(
            tgt_btns,
            text="مسح القائمة",
            font=("Tahoma", 10),
            bg="#64748b",
            fg="white",
            padx=12,
            pady=4,
            command=self.clear_list,
        ).pack(side="right", padx=4)

        # --- قسم إعدادات النسخ والتنفيذ ---
        opt_frame = tk.LabelFrame(
            self.root,
            text=" إعدادات النسخ والتنفيذ ",
            font=("Tahoma", 11, "bold"),
            bg="#f2f4f8",
            fg="#334155",
            padx=15,
            pady=10,
        )
        opt_frame.pack(fill="x", padx=20, pady=(5, 15))

        tk.Checkbutton(
            opt_frame,
            text="استبدال الملفات تلقائياً في حال وجود تطابق",
            variable=self.overwrite_var,
            font=("Tahoma", 10),
            bg="#f2f4f8",
        ).pack(anchor="e")

        self.progress = ttk.Progressbar(
            opt_frame, orient="horizontal", mode="determinate"
        )
        self.progress.pack(fill="x", pady=(8, 4))

        self.status_lbl = tk.Label(
            opt_frame,
            text="جاهز للنسخ",
            font=("Tahoma", 10, "bold"),
            bg="#f2f4f8",
            fg="#0f172a",
        )
        self.status_lbl.pack(anchor="e", pady=(0, 8))

        # زر بدء النسخ الكبير والواضح
        self.start_btn = tk.Button(
            opt_frame,
            text="▶ بدء عملية النسخ الآن",
            font=("Tahoma", 13, "bold"),
            bg="#16a34a",
            fg="white",
            activebackground="#15803d",
            activeforeground="white",
            pady=10,
            cursor="hand2",
            command=self.start_copy_thread,
        )
        self.start_btn.pack(fill="x")

    def select_source_file(self):
        path = filedialog.askopenfilename(title="اختر الملف المراد نسخه")
        if path:
            self.source = path
            self.src_label.config(text=path, fg="#0f172a")

    def select_source_folder(self):
        path = filedialog.askdirectory(title="اختر المجلد المراد نسخه")
        if path:
            self.source = path
            self.src_label.config(text=path, fg="#0f172a")

    def add_single_folder(self):
        path = filedialog.askdirectory(title="اختر المجلد المستهدف")
        if path and path not in self.targets:
            self.targets.append(path)
            self.target_listbox.insert(tk.END, path)

    def add_multiple_folders(self):
        # نافذة مخصصة تتيح اختيار مجلد رئيسي وتحديد عدة مجلدات فرعية بداخله دفعة واحدة
        parent = filedialog.askdirectory(
            title="اختر المجلد الأب الذي يحتوي على المجلدات المستهدفة"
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
                self.target_listbox.insert(tk.END, parent)
            return

        win = tk.Toplevel(self.root)
        win.title("حدد المجلدات المستهدفة")
        win.geometry("500x420")
        win.configure(bg="#f2f4f8")
        win.grab_set()

        tk.Label(
            win,
            text="حدد المجلدات المطلوبة (اضغط Ctrl أو اسحب للتحديد المتعدد):",
            font=("Tahoma", 10, "bold"),
            bg="#f2f4f8",
        ).pack(pady=10)

        lb = tk.Listbox(
            win, selectmode=tk.EXTENDED, font=("Tahoma", 10), justify="right"
        )
        lb.pack(fill="both", expand=True, padx=15, pady=5)

        for sf in sorted(subfolders):
            lb.insert(tk.END, sf)

        def select_all():
            lb.select_set(0, tk.END)

        def confirm():
            selected = [lb.get(i) for i in lb.curselection()]
            for item in selected:
                if item not in self.targets:
                    self.targets.append(item)
                    self.target_listbox.insert(tk.END, item)
            win.destroy()

        btn_f = tk.Frame(win, bg="#f2f4f8")
        btn_f.pack(pady=10)
        tk.Button(
            btn_f,
            text="تحديد الكل",
            font=("Tahoma", 10),
            bg="#64748b",
            fg="white",
            padx=12,
            command=select_all,
        ).pack(side="right", padx=5)
        tk.Button(
            btn_f,
            text="إضافة المحدد للقائمة",
            font=("Tahoma", 10, "bold"),
            bg="#16a34a",
            fg="white",
            padx=15,
            command=confirm,
        ).pack(side="right", padx=5)

    def remove_selected(self):
        selected = list(self.target_listbox.curselection())
        for idx in reversed(selected):
            self.target_listbox.delete(idx)
            del self.targets[idx]

    def clear_list(self):
        self.target_listbox.delete(0, tk.END)
        self.targets.clear()

    def start_copy_thread(self):
        if not self.source:
            messagebox.showwarning("تنبيه", "يرجى اختيار الملف أو المجلد المصدر أولاً!")
            return
        if not self.targets:
            messagebox.showwarning("تنبيه", "يرجى إضافة مجلد مستهدف واحد على الأقل!")
            return

        self.start_btn.config(state="disabled")
        threading.Thread(target=self.run_copy, daemon=True).start()

    def run_copy(self):
        total = len(self.targets)
        self.progress["maximum"] = total
        self.progress["value"] = 0
        success_count = 0

        for i, target_dir in enumerate(self.targets, start=1):
            try:
                self.status_lbl.config(
                    text=f"جاري النسخ إلى ({i}/{total}): {os.path.basename(target_dir)}"
                )
                base_name = os.path.basename(self.source)
                dest_path = os.path.join(target_dir, base_name)

                if os.path.isfile(self.source):
                    if os.path.exists(dest_path) and not self.overwrite_var.get():
                        
