import re
import tkinter as tk
from tkinter import ttk, messagebox, filedialog


class TextCleaningSearchUtility:

    def __init__(self, root):
        self.root = root
        self.root.title("Text Cleaning and Search Utility")
        self.root.geometry("1050x720")
        self.root.minsize(850, 620)
        self.root.configure(bg="#f3f5f9")

        self.setup_styles()
        self.create_widgets()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("TFrame", background="#f3f5f9")
        style.configure("TLabelframe", background="#f3f5f9")
        style.configure("TLabelframe.Label", background="#f3f5f9",
                        font=("Segoe UI", 10, "bold"))

        style.configure("TButton", font=("Segoe UI", 10), padding=8)

        style.configure(
            "Accent.TButton",
            font=("Segoe UI", 10, "bold"),
            padding=8,
            background="#2457c5",
            foreground="white"
        )
        style.map("Accent.TButton", background=[("active", "#19449e")])

        style.configure("TLabel", background="#f3f5f9", font=("Segoe UI", 10))
        style.configure("Title.TLabel", font=("Segoe UI", 21, "bold"),
                        foreground="#183153")
        style.configure("Subtitle.TLabel", foreground="#52627a")

    def create_widgets(self):
        header = ttk.Frame(self.root, padding=(22, 18, 22, 8))
        header.pack(fill="x")

        ttk.Label(
            header,
            text="Text Cleaning and Search Utility",
            style="Title.TLabel"
        ).pack(anchor="w")

        ttk.Label(
            header,
            text="Clean text, view statistics, and search for words quickly.",
            style="Subtitle.TLabel"
        ).pack(anchor="w", pady=(4, 0))

        main = ttk.Frame(self.root, padding=22)
        main.pack(fill="both", expand=True)

        ttk.Label(main, text="Enter or paste your text:").pack(
            anchor="w", pady=(0, 6))

        text_frame = ttk.Frame(main)
        text_frame.pack(fill="both", expand=True)

        self.text_box = tk.Text(
            text_frame,
            wrap="word",
            font=("Consolas", 11),
            undo=True,
            padx=12,
            pady=12
        )

        scroll = ttk.Scrollbar(
            text_frame,
            orient="vertical",
            command=self.text_box.yview
        )
        self.text_box.configure(yscrollcommand=scroll.set)

        self.text_box.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        self.text_box.tag_configure(
            "found",
            background="#ffe08a",
            foreground="#172b4d"
        )

        
        clean_frame = ttk.LabelFrame(
            main, text="Text Cleaning Tools", padding=10)
        clean_frame.pack(fill="x", pady=10)

        row = ttk.Frame(clean_frame)
        row.pack(fill="x")

        buttons = [
            ("Remove Extra Spaces", self.remove_extra_spaces),
            ("Remove Punctuation", self.remove_punctuation),
            ("Convert to Lowercase", self.convert_to_lowercase),
            ("Remove Duplicate Words", self.remove_duplicate_words),
            ("Clean All", self.clean_all)
        ]

        for label, command in buttons:
            ttk.Button(
                row,
                text=label,
                command=command,
                style="Accent.TButton" if label == "Clean All" else "TButton"
            ).pack(side="left", padx=3, pady=3)

        
        search_frame = ttk.LabelFrame(main, text="Search Utility", padding=10)
        search_frame.pack(fill="x", pady=5)

        search_row = ttk.Frame(search_frame)
        search_row.pack(fill="x")

        ttk.Label(search_row, text="Search word:").pack(
            side="left", padx=(0, 8))

        self.search_entry = ttk.Entry(search_row)
        self.search_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))
        self.search_entry.bind("<Return>", lambda event: self.search_word())

        ttk.Button(
            search_row,
            text="Search",
            command=self.search_word,
            style="Accent.TButton"
        ).pack(side="left")

        self.search_result = ttk.Label(
            search_frame, text="Enter a word and click Search.")
        self.search_result.pack(anchor="w", pady=(8, 0))

        
        bottom = ttk.Frame(main)
        bottom.pack(fill="x", pady=(10, 0))

        actions = [
            ("Word & Character Count", self.show_statistics),
            ("Load Sample Text", self.load_sample_text),
            ("Open Text File", self.open_text_file),
            ("Save Text File", self.save_text_file),
            ("Clear Text", self.clear_text)
        ]

        for label, command in actions:
            ttk.Button(bottom, text=label, command=command).pack(
                side="left", padx=3)

        self.status = ttk.Label(bottom, text="Ready", style="Subtitle.TLabel")
        self.status.pack(side="right")

   
    def get_text(self):
        return self.text_box.get("1.0", "end-1c")

    def set_text(self, text):
        self.text_box.delete("1.0", "end")
        self.text_box.insert("1.0", text)
        self.text_box.tag_remove("found", "1.0", "end")
        self.status.config(text="Text updated")

    def has_text(self):
        if not self.get_text().strip():
            messagebox.showinfo(
                "No Text", "Please enter or load some text first.")
            return False
        return True

    @staticmethod
    def strip_punctuation(text):
        """Remove every punctuation/symbol character (including curly
        quotes, dashes and ellipsis), keeping letters, digits, underscores
        and whitespace."""
        return re.sub(r"[^\w\s]", "", text)

    @staticmethod
    def dedupe_words(words, key_func):
        seen = set()
        unique = []
        for word in words:
            key = key_func(word)
            if not key:
                continue
            if key not in seen:
                seen.add(key)
                unique.append(word)
        return unique

    
    def remove_extra_spaces(self):
        if self.has_text():
            text = re.sub(r"\s+", " ", self.get_text()).strip()
            self.set_text(text)
            self.status.config(text="Extra spaces removed")

    def remove_punctuation(self):
        if self.has_text():
            text = self.strip_punctuation(self.get_text())
            self.set_text(text)
            self.status.config(text="Punctuation removed")

    def convert_to_lowercase(self):
        if self.has_text():
            self.set_text(self.get_text().lower())
            self.status.config(text="Converted to lowercase")

    def remove_duplicate_words(self):
        if self.has_text():
            words = re.findall(r"\S+", self.get_text())

            # Compare words ignoring punctuation and letter case,
            # so "text", "Text" and "text." count as the same word.
            unique = self.dedupe_words(
                words,
                lambda w: re.sub(r"[^\w]", "", w).casefold()
            )

            self.set_text(" ".join(unique))
            self.status.config(text="Duplicate words removed")

    def clean_all(self):
        if self.has_text():
            text = self.strip_punctuation(self.get_text())
            text = text.lower()

            unique = self.dedupe_words(text.split(), lambda w: w)

            self.set_text(" ".join(unique))
            self.status.config(text="All cleaning operations completed")

   
    def search_word(self):
        if not self.has_text():
            return

        query = self.search_entry.get().strip()

        if not query:
            messagebox.showinfo(
                "Search Word Missing", "Please enter a word to search.")
            return

        text = self.get_text()
        self.text_box.tag_remove("found", "1.0", "end")

        pattern = re.compile(
            r"(?<!\w)" + re.escape(query) + r"(?!\w)",
            re.IGNORECASE
        )

        matches = list(pattern.finditer(text))

        for match in matches:
            self.text_box.tag_add(
                "found",
                f"1.0+{match.start()}c",
                f"1.0+{match.end()}c"
            )

        if matches:
            self.search_result.config(
                text=f'"{query}" found {len(matches)} time(s). '
                     f'Matches highlighted.'
            )
            self.text_box.see(f"1.0+{matches[0].start()}c")
            self.status.config(text=f"{len(matches)} match(es) found")
        else:
            self.search_result.config(text=f'"{query}" was not found.')
            self.status.config(text="No matches found")

    
    def show_statistics(self):
        text = self.get_text()

        words = re.findall(r"\b\w+\b", text)
        char_count = len(text)
        no_space_count = len(re.sub(r"\s", "", text))
        line_count = len(text.splitlines()) if text else 0

        messagebox.showinfo(
            "Text Statistics",
            f"Total Words: {len(words)}\n"
            f"Characters (including spaces): {char_count}\n"
            f"Characters (excluding spaces): {no_space_count}\n"
            f"Total Lines: {line_count}"
        )

    # ------------------------------------------------------------------
    # Sample / File / Clear
    # ------------------------------------------------------------------
    def load_sample_text(self):
        sample = (
            "Text cleaning is useful. TEXT cleaning removes unwanted spaces, "
            "punctuation, and repeated words.\n"
            "A search utility helps users find a word in a paragraph. "
            "Search makes information easier to locate."
        )
        self.set_text(sample)
        self.search_result.config(
            text="Sample text loaded. Try searching for 'text'.")

    def open_text_file(self):
        path = filedialog.askopenfilename(
            title="Open Text File",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )

        if not path:
            return

        try:
            with open(path, "r", encoding="utf-8") as file:
                self.set_text(file.read())
            self.status.config(text="File opened")
        except (OSError, UnicodeError) as error:
            messagebox.showerror(
                "File Error", f"Could not open file:\n{error}")

    def save_text_file(self):
        if not self.get_text():
            messagebox.showinfo("No Text", "There is no text to save.")
            return

        path = filedialog.asksaveasfilename(
            title="Save Text File",
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )

        if not path:
            return

        try:
            with open(path, "w", encoding="utf-8") as file:
                file.write(self.get_text())
            self.status.config(text="File saved")
            messagebox.showinfo(
                "Saved", "Your text file was saved successfully.")
        except OSError as error:
            messagebox.showerror(
                "File Error", f"Could not save file:\n{error}")

    def clear_text(self):
        self.text_box.delete("1.0", "end")
        self.text_box.tag_remove("found", "1.0", "end")
        self.search_result.config(text="Enter a word and click Search.")
        self.status.config(text="Text cleared")


def main():
    root = tk.Tk()
    TextCleaningSearchUtility(root)
    root.mainloop()


if __name__ == "__main__":
    main()