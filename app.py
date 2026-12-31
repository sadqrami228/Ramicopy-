import os, shutil, stat, subprocess, threading, tkinter as tk
from tkinter import filedialog, messagebox, ttk

class CopyApplication:
    def __init__(self, root):
        self.root = root
        self.root.title("برنامج النسخ المتعدد")
        self.root.geometry("750x620")
        self.root.configure(bg="#f2f4f8")
        self.source, self.targets = "", []
        self.replace_var = tk.BooleanVar(value=True)
        ttk.Style().theme_use("clam")
        self.build_ui()

    def build_ui(self):
        tk.Label(self.root, text="برنامج النسخ المتعدد", font=("Arial", 18, "bold"), bg="#f2f4f8", fg="#17365d").pack(pady=8)
        self.start_btn = tk.Button(self.root, text="▶ بدء عملية النسخ الآن", command=self.start_copy, bg="#16a34a", fg="white", font=("Arial", 13, "bold"), pady=8, cursor="hand2")
        self.start_btn.pack(fill="x", padx=20, pady=5)

        sf = tk.LabelFrame(self.root, text=" العنصر المصدر ", font=("Arial", 11, "bold"), bg="white", padx=10, pady=8)
        sf.pack(fill="x", padx=20, pady=5)
        self.src_lbl = tk.Label(sf, text="لم يتم اختيار ملف أو مجلد", bg="white", fg="#777777", font=("Arial", 10), anchor="e")
        self.src_lbl.pack(fill="x", pady=3)
        bf1 = tk.Frame(sf, bg="white")
        bf1.pack(fill="x")
        tk.Button(bf1, text="اختيار ملف", command=self.sel_file, bg="#2563eb", fg="white", font=("Arial", 10, "bold"), padx=12).pack(side="right", padx=4)
        tk.Button(bf1, text="اختيار مجلد", command=self.sel_folder, bg="#0f766e", fg="white", font=("Arial", 10, "bold"), padx=12).pack(side="right", padx=4)

        tf = tk.LabelFrame(self.root, text=" المجلدات المستهدفة ", font=("Arial", 11, "bold"), bg="white", padx=10, pady=8)
        tf.pack(fill="both", expand=True, padx=20, pady=5)
        self.t_list = tk.Listbox(tf, font=("Arial", 10), height=6, justify="right", selectmode=tk.EXTENDED, bg="#fafafa")
        self.t_list.pack(fill="both", expand=True, pady=5)
        bf2 = tk.Frame(tf, bg="white")
        bf2.pack(fill="x")
        tk.Button(bf2, text="إضافة مجلدات (تحديد متعدد)", command=self.add_multi, bg="#1d4ed8", fg="white", font=("Arial", 10, "bold")).pack(side="right", padx=3)
        tk.Button(bf2, text="إضافة مجلد واحد", command=self.add_one, bg="#2563eb", fg="white", font=("Arial", 10, "bold")).pack(side="right", padx=3)
        tk.Button(bf2, text="حذف المحدد", command=self.rem_sel, bg="#dc2626", fg="white", font=("Arial", 10, "bold")).pack(side="right", padx=3)
        tk.Button(bf2, text="مسح القائمة", command=self.clr_all, bg="#64748b", fg="white", font=("Arial", 10, "bold")).pack(side="right", padx=3)

        pf = tk.Frame(self.root, bg="#f2f4f8")
        pf.pack(fill="x", padx=20, pady=8)
        tk.Checkbutton(pf, text="استبدال الملفات تلقائيًا في حال وجود تطابق", variable=self.replace_var, bg="#f2f4f8", font=("Arial", 10), anchor="e").pack(fill="x")
        self.stat_lbl = tk.Label(pf, text="جاهز للنسخ", bg="#f2f4f8", font=("Arial", 10, "bold"), anchor="e")
        self.stat_lbl.pack(fill="x")
        self.prog = ttk.Progressbar(pf, mode="determinate")
        self.prog.pack(fill="x", pady=4)

    def sel_file(self):
        p = filedialog.askopenfilename()
        if p: self.source = p; self.src_lbl.config(text=p, fg="#15803d")

    def sel_folder(self):
        p = filedialog.askdirectory()
        if p: self.source = p; self.src_lbl.config(text=p, fg="#15803d")

    def add_one(self):
        p = filedialog.askdirectory()
        if p and p not in self.targets:
            self.targets.append(p); self.t_list.insert(tk.END, p)

    def add_multi(self):
        parent = filedialog.askdirectory(title="اختر المجلد الرئيسي الذي يحتوي على المجلدات المستهدفة")
        if not parent: return
        subs = sorted([f.path for f in os.scandir(parent) if f.is_dir() and not f.name.startswith(".")])
        if not subs:
            if parent not in self.targets: self.targets.append(parent); self.t_list.insert(tk.END, parent)
            return
        w = tk.Toplevel(self.root); w.title("تحديد مجلدات متعددة"); w.geometry("500x400"); w.grab_set()
        tk.Label(w, text="حدد المجلدات (اضغط Ctrl أو اسحب للتحديد المتعدد):", font=("Arial", 10, "bold")).pack(pady=8)
        lb = tk.Listbox(w, selectmode=tk.EXTENDED, font=("Arial", 10), justify="right")
        lb.pack(fill="both", expand=True, padx=12, pady=5)
        for s in subs: lb.insert(tk.END, s)
        bf = tk.Frame(w); bf.pack(pady=8)
        tk.Button(bf, text="تحديد الكل", command=lambda: lb.select_set(0, tk.END), bg="#64748b", fg="white", padx=10).pack(side="right", padx=5)
        def done():
            for i in lb.curselection():
                val = lb.get(i)
                if val not in self.targets: self.targets.append(val); self.t_list.insert(tk.END, val)
            w.destroy()
        tk.Button(bf, text="إضافة المحدد للقائمة", command=done, bg="#16a34a", fg="white", font=("Arial", 10, "bold"), padx=12).pack(side="right", padx=5)

    def rem_sel(self):
        for i in reversed(self.t_list.curselection()):
            self.t_list.delete(i); self.targets.pop(i)

    def clr_all(self):
        self.targets.clear(); self.t_list.delete(0, tk.END)

    def start_copy(self):
        if not self.source or not os.path.exists(self.source):
            return messagebox.showwarning("تنبيه", "يرجى اختيار الملف أو المجلد المصدر أولاً")
        if not self.targets:
            return messagebox.showwarning("تنبيه", "يرجى إضافة مجلد مستهدف واحد على الأقل")
        src = os.path.realpath(self.source)
        for t in self.targets:
            tr = os.path.realpath(t)
            if tr == src or (os.path.isdir(src) and os.path.commonpath([src, tr]) == src):
                return messagebox.showerror("خطأ", "لا يمكن النسخ إلى المصدر نفسه أو داخله:\n" + t)
        self.start_btn.config(state="disabled"); self.prog["value"] = 0
        threading.Thread(target=self.worker, daemon=True).start()

    def force_copy(self, src, dst):
        if os.path.exists(dst):
            if not self.replace_var.get():
                raise FileExistsError("موجود بالفعل")
            subprocess.run(["attrib", "-S", "-H", "-R", dst], shell=True, creationflags=0x08000000)
            os.chmod(dst, stat.S_IWRITE)
            os.remove(dst)
        shutil.copy2(src, dst)

    def worker(self):
        ok, fail, errs, tot = 0, 0, [], len(self.targets)
        for idx, t in enumerate(self.targets, 1):
            try:
                s = self.source
                d = os.path.join(t, os.path.basename(os.path.normpath(s)))
                if os.path.isfile(s):
                    self.force_copy(s, d)
                else:
                    shutil.copytree(s, d, dirs_exist_ok=True, copy_function=self.force_copy)
                ok += 1
            except Exception as e:
                fail += 1; errs.append(f"{t}: {e}")
            self.root.after(0, lambda p=(idx/tot)*100, c=idx: (self.prog.config(value=p), self.stat_lbl.config(text=f"جاري النسخ: {c} من {tot}")))
        self.root.after(0, lambda: self.finish(ok, fail, errs))

    def finish(self, ok, fail, errs):
        self.start_btn.config(state="normal"); self.stat_lbl.config(text="اكتملت عملية النسخ")
        msg = f"تم الانتهاء!\nالعمليات الناجحة: {ok}\nالعمليات الفاشلة: {fail}"
        if errs: msg += "\n\nالأخطاء:\n" + "\n".join(errs[:10])
        (messagebox.showwarning if fail else messagebox.showinfo)("نتيجة النسخ", msg)

if __name__ == "__main__":
    root = tk.Tk()
    CopyApplication(root)
    root.mainloop()
