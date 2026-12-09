import re
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path

import pandas as pd

APP_TITLE = "DataSieve"


class CleanerApp:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("780x680")
        self.root.minsize(660, 590)

        self.input_path = None
        self.matching_sheets = None
        self.matched_count = 0
        self.total_count = 0

        self._build_ui()

    def _build_ui(self):
        self.root.geometry("900x820")
        self.root.minsize(760, 700)
        self.root.configure(bg="#F2F5F9")

        style = ttk.Style()
        style.theme_use("clam")

        style.configure("App.TFrame", background="#F2F5F9")
        style.configure("Card.TLabelframe",
                        background="#FFFFFF",
                        bordercolor="#DCE3EC",
                        relief="solid",
                        borderwidth=1)
        style.configure("Card.TLabelframe.Label",
                        background="#FFFFFF",
                        foreground="#20334D",
                        font=("Helvetica", 12, "bold"))
        style.configure("TLabel",
                        background="#FFFFFF",
                        foreground="#26364A",
                        font=("Helvetica", 11))
        style.configure("Hint.TLabel",
                        background="#F2F5F9",
                        foreground="#64748B",
                        font=("Helvetica", 10))
        style.configure("Primary.TButton",
                        font=("Helvetica", 11, "bold"),
                        foreground="#FFFFFF",
                        background="#1769AA",
                        padding=(16, 10),
                        borderwidth=0)
        style.map("Primary.TButton",
                  background=[("active", "#12558C"),
                              ("disabled", "#AAB8C7")])
        style.configure("Export.TButton",
                        font=("Helvetica", 11, "bold"),
                        foreground="#FFFFFF",
                        background="#16834A",
                        padding=(16, 10),
                        borderwidth=0)
        style.map("Export.TButton",
                  background=[("active", "#116B3C"),
                              ("disabled", "#AAB8C7")])
        style.configure("Secondary.TButton",
                        font=("Helvetica", 10),
                        foreground="#20334D",
                        background="#E7EDF4",
                        padding=(12, 9),
                        borderwidth=0)
        style.map("Secondary.TButton",
                  background=[("active", "#D5E0EC")])
        style.configure("TCheckbutton",
                        background="#FFFFFF",
                        foreground="#26364A",
                        font=("Helvetica", 10))
        style.configure("TRadiobutton",
                        background="#FFFFFF",
                        foreground="#26364A",
                        font=("Helvetica", 10))
        style.configure("TEntry",
                        padding=7,
                        fieldbackground="#FFFFFF")

        outer = ttk.Frame(self.root, padding=22, style="App.TFrame")
        outer.pack(fill="both", expand=True)

        header = tk.Frame(outer, bg="#172B46", padx=22, pady=18)
        header.pack(fill="x", pady=(0, 16))

        tk.Label(header, text="DataSieve",
                 bg="#172B46", fg="#FFFFFF",
                 font=("Helvetica", 25, "bold")).pack(anchor="w")

        tk.Label(header,
                 text="Dosyalarınızı arayın. İhtiyacınız olan satırları ayıklayın.",
                 bg="#172B46", fg="#D5E2F0",
                 font=("Helvetica", 11)).pack(anchor="w", pady=(5, 0))

        safety = tk.Frame(outer, bg="#E5F5EB",
                          highlightbackground="#A8D8B8",
                          highlightthickness=1, padx=14, pady=11)
        safety.pack(fill="x", pady=(0, 16))

        tk.Label(safety, text="✓  GÜVENLİ İŞLEM",
                 bg="#E5F5EB", fg="#176B37",
                 font=("Helvetica", 11, "bold")).pack(anchor="w")

        tk.Label(safety,
                 text="Orijinal kaynak dosyanız değiştirilmez veya silinmez. "
                      "Eşleşen satırlar ayrı bir yeni dosyaya kaydedilir. "
                      "Mevcut dosyaların üzerine yazılmaz.",
                 bg="#E5F5EB", fg="#285B3B",
                 font=("Helvetica", 10),
                 wraplength=790, justify="left").pack(anchor="w", pady=(4, 0))

        file_frame = ttk.LabelFrame(
            outer, text="  1. Kaynak dosya  ", padding=15,
            style="Card.TLabelframe")
        file_frame.pack(fill="x", pady=(0, 14))

        file_row = ttk.Frame(file_frame)
        file_row.pack(fill="x")

        self.file_label = ttk.Label(
            file_row, text="Henüz dosya seçilmedi",
            foreground="#64748B", wraplength=620)
        self.file_label.pack(side="left", fill="x", expand=True, padx=(0, 12))

        ttk.Button(file_row, text="Dosya seç  +",
                   command=self.choose_file,
                   style="Secondary.TButton").pack(side="right")

        words_frame = ttk.LabelFrame(
            outer, text="  2. Arama ve filtreleme  ", padding=15,
            style="Card.TLabelframe")
        words_frame.pack(fill="both", expand=True, pady=(0, 14))

        ttk.Label(
            words_frame,
            text="Aranacak kelimeleri veya ifadeleri girin "
                 "(her satıra bir tane ya da virgülle ayırarak):"
        ).pack(anchor="w")

        self.words_text = tk.Text(
            words_frame, height=6, wrap="word",
            font=("Menlo", 12),
            bg="#FFFFFF", fg="#172B46",
            insertbackground="#172B46",
            relief="solid", bd=1,
            highlightthickness=1,
            highlightbackground="#D5DEE8",
            highlightcolor="#1769AA",
            padx=10, pady=10)
        self.words_text.pack(fill="both", expand=True, pady=(9, 12))

        options = ttk.Frame(words_frame)
        options.pack(fill="x", pady=(0, 7))

        self.case_sensitive = tk.BooleanVar(value=False)
        ttk.Checkbutton(
            options, text="Büyük/küçük harfe duyarlı",
            variable=self.case_sensitive,
            command=self.invalidate_preview).pack(side="left")

        self.search_all = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            options, text="Tüm sütunlarda ara",
            variable=self.search_all,
            command=self.toggle_columns).pack(side="left", padx=(22, 0))

        logic_frame = ttk.Frame(words_frame)
        logic_frame.pack(fill="x", pady=(5, 7))

        ttk.Label(logic_frame, text="Kelime eşleştirme:",
                  font=("Helvetica", 10, "bold")).pack(side="left")

        self.match_mode = tk.StringVar(value="OR")
        ttk.Radiobutton(
            logic_frame, text="OR — en az biri",
            variable=self.match_mode, value="OR",
            command=self.invalidate_preview).pack(side="left", padx=(14, 0))

        ttk.Radiobutton(
            logic_frame, text="AND — tümü",
            variable=self.match_mode, value="AND",
            command=self.invalidate_preview).pack(side="left", padx=(14, 0))

        self.columns_frame = ttk.Frame(words_frame)
        self.columns_frame.pack(fill="x", pady=(7, 0))

        ttk.Label(
            self.columns_frame,
            text="Aranacak sütun adları (virgülle ayırın):"
        ).pack(side="left")

        self.columns_entry = ttk.Entry(self.columns_frame)
        self.columns_entry.pack(side="left", fill="x", expand=True,
                                padx=(10, 0))
        self.columns_entry.configure(state="disabled")

        actions = ttk.Frame(outer, style="App.TFrame")
        actions.pack(fill="x", pady=(0, 14))

        ttk.Button(
            actions, text="Önizle ve eşleşmeleri say",
            command=self.preview,
            style="Primary.TButton").pack(side="left")

        self.export_button = ttk.Button(
            actions, text="Eşleşenleri dışa aktar  →",
            command=self.export, state="disabled",
            style="Export.TButton")
        self.export_button.pack(side="right")

        result_frame = ttk.LabelFrame(
            outer, text="  3. Sonuç  ", padding=15,
            style="Card.TLabelframe")
        result_frame.pack(fill="x")

        self.result_label = ttk.Label(
            result_frame,
            text="Dosya seçin ve aranacak kelimeleri girin. "
                 "Ardından önizleme yapabilirsiniz.",
            wraplength=800, justify="left")
        self.result_label.pack(anchor="w")

        ttk.Label(
            outer,
            text="Bilgi: .xls ve .ods dosyaları dışa aktarılırken .xlsx "
                 "formatına dönüştürülür.",
            style="Hint.TLabel",
            wraplength=800).pack(anchor="w", pady=(12, 0))

        signature = tk.Label(
            outer,
            text="by kaskej",
            bg="#F2F5F9",
            fg="#8492A6",
            font=("Helvetica", 9, "italic")
        )
        signature.pack(anchor="e", pady=(8, 0))

    def invalidate_preview(self):
        self.matching_sheets = None
        self.export_button.configure(state="disabled")

    def toggle_columns(self):
        state = "disabled" if self.search_all.get() else "normal"
        self.columns_entry.configure(state=state)
        self.invalidate_preview()

    def choose_file(self):
        path = filedialog.askopenfilename(
            title="Kaynak dosyayı seçin",
            filetypes=[
                ("Desteklenen dosyalar", "*.csv *.xlsx *.xls *.ods"),
                ("CSV", "*.csv"), ("Excel", "*.xlsx *.xls"),
                ("LibreOffice Calc", "*.ods"), ("Tüm dosyalar", "*.*"),
            ],
        )
        if path:
            self.input_path = Path(path)
            self.file_label.configure(text=str(self.input_path), foreground="black")
            self.invalidate_preview()
            self.result_label.configure(text="Dosya seçildi. Arama kelimelerini girip önizleme yapabilirsiniz.")

    def get_keywords(self):
        raw = self.words_text.get("1.0", "end").strip()
        terms = []
        for line in raw.splitlines():
            terms.extend(part.strip() for part in line.split(",") if part.strip())
        return list(dict.fromkeys(terms))

    def read_sheets(self):
        if not self.input_path:
            raise ValueError("Önce bir dosya seçin.")
        suffix = self.input_path.suffix.lower()
        if suffix == ".csv":
            try:
                df = pd.read_csv(self.input_path, encoding="utf-8-sig", sep=None, engine="python", dtype=str)
            except UnicodeDecodeError:
                df = pd.read_csv(self.input_path, encoding="cp1254", sep=None, engine="python", dtype=str)
            return {"CSV": df.fillna("")}
        if suffix in (".xlsx", ".xls", ".ods"):
            engine = "xlrd" if suffix == ".xls" else ("odf" if suffix == ".ods" else None)
            sheets = pd.read_excel(self.input_path, sheet_name=None, dtype=str, engine=engine)
            return {name: df.fillna("") for name, df in sheets.items()}
        raise ValueError("Desteklenmeyen dosya biçimi.")

    def make_mask(self, df, keywords):
        if not keywords:
            raise ValueError("Lütfen en az bir arama kelimesi girin.")
        if self.search_all.get():
            columns = list(df.columns)
        else:
            requested = [x.strip() for x in self.columns_entry.get().split(",") if x.strip()]
            if not requested:
                raise ValueError("Aranacak sütun adlarını virgülle ayırarak girin.")
            missing = [x for x in requested if x not in df.columns]
            if missing:
                raise ValueError(f"Bulunamayan sütun(lar): {', '.join(missing)}")
            columns = requested

        flags = 0 if self.case_sensitive.get() else re.IGNORECASE
        cell_text = df[columns].fillna("").astype(str)
        keyword_matches = []
        for keyword in keywords:
            pattern = re.compile(re.escape(keyword), flags)
            match_for_keyword = pd.Series(False, index=df.index)
            for col in columns:
                match_for_keyword |= cell_text[col].map(lambda value: bool(pattern.search(value)))
            keyword_matches.append(match_for_keyword)

        if self.match_mode.get() == "AND":
            row_mask = keyword_matches[0].copy()
            for match in keyword_matches[1:]:
                row_mask &= match
            return row_mask

        row_mask = keyword_matches[0].copy()
        for match in keyword_matches[1:]:
            row_mask |= match
        return row_mask

    def preview(self):
        try:
            keywords = self.get_keywords()
            sheets = self.read_sheets()
            matching = {}
            matched = 0
            total = 0
            for name, df in sheets.items():
                mask = self.make_mask(df, keywords)
                matching[name] = df.loc[mask].copy()
                matched += int(mask.sum())
                total += len(df)
            self.matching_sheets = matching
            self.matched_count = matched
            self.total_count = total
            mode_text = "en az bir kelimeyi" if self.match_mode.get() == "OR" else "tüm kelimeleri"
            self.result_label.configure(
                text=f"Toplam satır: {total}  |  Eşleşen ve aktarılacak: {matched}  |  Eşleşmeyen: {total - matched}\nSeçilen satırlar {mode_text} içeriyor."
            )
            self.export_button.configure(state="normal")
        except Exception as exc:
            self.matching_sheets = None
            self.export_button.configure(state="disabled")
            messagebox.showerror("Önizleme hatası", str(exc))

    def export(self):
        if self.matching_sheets is None:
            messagebox.showwarning("Önizleme gerekli", "Önce eşleşen satırları önizleyin.")
            return
        suffix = self.input_path.suffix.lower()
        if suffix == ".csv":
            default_name, filetypes, def_ext = self.input_path.stem + "_matched.csv", [("CSV dosyası", "*.csv")], ".csv"
        else:
            default_name, filetypes, def_ext = self.input_path.stem + "_matched.xlsx", [("Excel çalışma kitabı", "*.xlsx")], ".xlsx"

        output = filedialog.asksaveasfilename(
            title="Eşleşen satırları yeni bir dosyaya kaydedin", initialfile=default_name,
            defaultextension=def_ext, filetypes=filetypes,
        )
        if not output:
            return

        # Never allow the selected output path to overwrite the source file.
        source_path = self.input_path.expanduser().resolve()
        output_path = Path(output).expanduser().resolve()
        if output_path == source_path:
            messagebox.showerror(
                "Orijinal dosya korunuyor",
                "Seçtiğiniz konum orijinal kaynak dosyanız. Bu dosyanın üzerine yazılamaz.\n\nLütfen farklı bir dosya adı veya konum seçin."
            )
            return

        # Preserve existing exports too: refuse any existing destination rather than overwrite it.
        if output_path.exists():
            messagebox.showwarning(
                "Dosya zaten mevcut",
                "Bu adla bir dosya zaten var ve üzerine yazılmayacak.\n\nLütfen farklı bir dosya adı seçin."
            )
            return

        try:
            if suffix == ".csv":
                self.matching_sheets["CSV"].to_csv(output, index=False, encoding="utf-8-sig")
            else:
                with pd.ExcelWriter(output, engine="openpyxl") as writer:
                    for name, df in self.matching_sheets.items():
                        df.to_excel(writer, sheet_name=str(name)[:31] or "Sheet1", index=False)
            messagebox.showinfo(
                "Tamamlandı",
                f"Yeni dosya kaydedildi:\n{output}\n\nOrijinal kaynak dosyanız değiştirilmedi.\nAktarılan eşleşen satır: {self.matched_count}\nToplam satır: {self.total_count}"
            )
        except Exception as exc:
            messagebox.showerror("Dışa aktarma hatası", str(exc))


if __name__ == "__main__":
    root = tk.Tk()
    try:
        style = ttk.Style()
        if "aqua" in style.theme_names():
            style.theme_use("aqua")
    except Exception:
        pass
    app = CleanerApp(root)
    root.mainloop()
