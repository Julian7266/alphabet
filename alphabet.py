import tkinter as tk
from tkinter import scrolledtext

class AlphabetApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Alphabet App")
        self.root.geometry("1300x805")

        self.btn_alphabet = tk.Button(root, text="Display Alphabets",font('arial',24,'bold'),
                                                          command=self.display_alphabet)
        self.btn_alphabet.pack(pady=10)

        self.text_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=100, height=30,
                                                   font=('arial',24,'bold'))
        self.text_area.pack(padx=10, pady=10)

    def display_alphabet(self):
        for ch in range(ord('A'), ord('Z') + 1):
            self.text_area.insert(tk.END, f"\t\t{chr(ch)}\t\t")

if __name__== "__main__":
    root = tk.Tk()
    app = AlphabetApp(root)
    root.mainloop()
