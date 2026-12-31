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
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TProgressbar", thickness=18)
        self.create_widgets()

    def create_widgets(self):
        tk.Label(
            self.root,
            text="برنامج النسخ المتعدد",
            font=("Arial", 20, "bold"),
            bg="#f2f4f8",
            fg="#17365d",
        ).pack(pady=10)
        sf = tk.LabelFrame(
            self.root,
            text="  العنصر المصدر  ",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=12,
            pady=10,
        )
        sf.pack(fill="x", padx=20, pady=6)
        self.source_label = tk.Label(
            sf,
            text="لم يتم اختيار ملف أو مجلد",
            bg="white",
            fg="#777777",
            font=("Arial", 10),
            anchor="e",
        )
        self.source_label.pack(fill="x", pady=4)
        btns = tk.Frame(sf, bg="white")
        btns.pack(fill="x")
        tk.Button(
            btns,
            text="اختيار ملف",
            command=self.select_file,
            bg="#2563eb",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=15,
        ).pack(side="right", padx=5)
        tk.Button(
            btns,
            text="اختيار مجلد",
            command=self.select_folder,
            bg="#0f766e",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=15,
        ).pack(side="right", padx=5)
        tf = tk.LabelFrame(
            self.root,
            text="  المجلدات المستهدفة  ",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=12,
            pady=8,
        )
        tf.pack(fill="both", expand=True, padx=20, pady=6)
        self.target_list = tk.Listbox(
            tf,
            font=("Arial", 11),
            height=6,
            justify="right",
            selectmode=tk.EXTENDED,
            bg="#fafafa",
            selectbackground="#2563eb",
            activestyle="none",
        )
        self.target_list.pack(fill="both", expand=True, pady=6)
        tb = tk.Frame(tf, bg="white")
        tb.pack(fill="x")
        tk.Button(
            tb,
            text="إضافة مجلدات (متعدد)",
            command=self.add_multiple_targets,
            bg="#1d4ed8",
            fg="white",
            font=("Arial", 10, "bold"),
        ).pack(side="right", padx=4)
        tk.Button(
            tb,
            text="إضافة مجلد واحد",
            command=self.add_target,
            bg="#2563eb",
            fg="white",
            font=("Arial", 10, "bold"),
        ).pack(side="right", padx=4)
        tk.Button(
            tb,
            text="حذف المحدد",
            command=self.remove_target,
            bg="#dc2626",
            fg="white",
            font=("Arial", 10, "bold"),
        ).pack(side="right", padx=4)
        tk.Button(
            tb,
            text="مسح القائمة",
            command=self.clear_targets,
            bg="#64748b",
            fg="white",
            font=("Arial", 10, "bold"),
        ).pack(side="right", padx=4)
        st = tk.LabelFrame(
            self.root,
            text="  إعدادات النسخ  ",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=10,
            pady=8,
        )
        st.pack(fill="x", padx=20, pady=5)
        tk.Checkbutton(
            st,
            text="استبدال الملفات تلقائيًا في حال وجود تطابق",
            variable=self.replace_var,
            bg="white",
            font=("Arial", 11),
            anchor="e",
        ).pack(fill="x")
        pf = tk.Frame(self.root, bg="#f2f4f8")
        pf.pack(fill="x", padx=20, pady=5)
        self.status_label = tk.Label(
            pf,
            text="جاهز للنسخ",
            bg="#f2f4f8",
            font=("Arial", 10),
            anchor="e",
        )
        self.status_label.pack(fill="x")
        self.progress = ttk.Progressbar(pf, mode="determinate")
        self.progress.pack(fill="x", pady=4)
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

    def select_file(self):
        p = filedialog.askopenfilename()
        if p:
            self.source = p
            self.source_label.config(text=p, fg="#15803d")

    def select_folder(self):
        p = filedialog.askdirectory()
        if p:
            self.source = p
            self.source_label.config(text=p, fg="#15803d")

    def add_target(self):
        p = filedialog.askdirectory()
        if p:
            if p in self.targets:
                messagebox.showwarning(
                    "تنبيه", "هذا المجلد موجود بالفعل في القائمة"
                )
                return
            self.targets.append(p)
            self.target_list.insert(tk.END, p)

    def add_multiple_targets(self):
        parent = filedialog.askdirectory(
            title="اختر المجلد الرئيسي الذي يحتوي على المجلدات المستهدفة"
        )
        if not parent:
            return
        subs = [
            f.path
            for f in os.scandir(parent)
            if f.is_dir() and not f.name.startswith(".")
        ]
        if not subs:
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
        for s in sorted(subs):
            lb.insert(tk.END, s)
        bf = tk.Frame(win, bg="#f2f4f8")
        bf.pack(pady=10)
        tk.Button(
            bf,
            text="تحديد الكل",
            font=("Arial", 10, "bold"),
            bg="#64748b",
            fg="white",
            padx=12,
            command=lambda: lb.select_set(0, tk.END),
        ).pack(side="right", padx=5)
        tk.Button(
            bf,
            text="إضافة المحدد للقائمة",
            font=("Arial", 10, "bold"),
            bg="#16a34a",
            fg="white",
            padx=15,
            command=lambda: [
                self.targets.append(lb.get(i))
                or self.target_list.insert(tk.END, lb.get(i))
                for i in lb.curselection()
                if lb.get(i) not in self.targets
            ]
            and win.destroy(),
        ).pack(side="right", padx=5)

    def remove_target(self):
        sel = self.target_list.curselection()
        if not sel:
            messagebox.showwarning("تنبيه", "يرجى تحديد مجلد لحذفه")
            return
        for idx in reversed(sel):
            self.target_list.delete(idx)
            self.targets.pop(idx)

    def clear_targets(self):
        self.targets.clear()
        self.target_list.delete(0, tk.END)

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
        src = os.path.realpath(self.source)
        for t in self.targets:
            tr = os.path.realpath(t)
            if tr == src or (
                os.path.isdir(src) and os.path.commonpath([src, tr]) == src
            ):
                messagebox.showerror(
                    "خطأ",
                    "لا يمكن النسخ إلى المصدر نفسه أو إلى مجلد داخله:\n" + t,
                )
                return
        self.start_button.config(state="disabled")
        self.progress["value"] = 0
        threading.Thread(target=self.copy_worker, daemon=True).start()

    def copy_worker(self):
        ok, fail, errs, total = 0, 0, [], len(self.targets)
        for i, t in enumerate(self.targets, 1):
            try:
                s = self.source
                if os.path.isfile(s):
                    d = os.path.join(t, os.path.basename(s))
                    if os.path.exists(d) and not self.replace_var.get():
                        raise FileExistsError("الملف موجود بالفعل")
                    shutil.copy2(s, d)
                elif os.path.isdir(s):
                    d = os.path.join(t, os.path.basename(os.path.normpath(s)))
                    if os.path.exists(d) and not self.replace_var.get():
                        raise FileExistsError("المجلد موجود بالفعل")
                    shutil.copytree(
                        s, d, dirs_exist_ok=True, copy_function=shutil.copy2
                    )
                ok += 1
            except Exception as e:
                fail += 1
                errs.append(f"{t}: {e}")
            self.root.after(0, self.update_progress, (i / total) * 100, i, total)
