import argparse
import base64
import getpass
import hashlib
import string
import tkinter as tk
from tkinter import messagebox, ttk


ASCII_LETTERS = set(string.ascii_letters)


def is_ascii_letters_only(text):
    return bool(text) and all(char in ASCII_LETTERS for char in text)


def get_key_shifts(key):
    if not is_ascii_letters_only(key):
        raise ValueError("Key must contain English letters only.")
    return [ord(char.lower()) - ord("a") for char in key]


def vigenere_transform(text, key, decrypt=False):
    shifts = get_key_shifts(key)
    result = []
    key_index = 0

    for char in text:
        if char in ASCII_LETTERS:
            base = ord("A") if char.isupper() else ord("a")
            shift = shifts[key_index % len(shifts)]
            if decrypt:
                shift = -shift
            result.append(chr((ord(char) - base + shift) % 26 + base))
            key_index += 1
        else:
            result.append(char)

    return "".join(result)


def vigenere_encrypt(text, key):
    return vigenere_transform(text, key, decrypt=False)


def vigenere_decrypt(text, key):
    return vigenere_transform(text, key, decrypt=True)


def get_hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def base64_encrypt(text):
    return base64.b64encode(text.encode("utf-8")).decode("utf-8")


def base64_decrypt(text):
    decoded = base64.b64decode(text.encode("utf-8"), validate=True)
    return decoded.decode("utf-8")


class EncryptionApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Encryption and Decryption Tool")
        self.geometry("820x620")
        self.minsize(760, 560)
        self.configure(bg="#f4f7fb")

        self.algorithm = tk.StringVar(value="vigenere")
        self.operation = tk.StringVar(value="encrypt")
        self.status_text = tk.StringVar(value="Ready.")

        self._build_style()
        self._build_layout()
        self._update_algorithm_state()

    def _build_style(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TFrame", background="#f4f7fb")
        style.configure("Panel.TFrame", background="#ffffff", relief="flat")
        style.configure("TLabel", background="#f4f7fb", foreground="#162033", font=("Segoe UI", 10))
        style.configure("Panel.TLabel", background="#ffffff", foreground="#162033", font=("Segoe UI", 10))
        style.configure("Title.TLabel", background="#f4f7fb", foreground="#162033", font=("Segoe UI", 18, "bold"))
        style.configure("Hint.TLabel", background="#ffffff", foreground="#607089", font=("Segoe UI", 9))
        style.configure("Primary.TButton", font=("Segoe UI", 10, "bold"), padding=(14, 8))
        style.configure("TButton", font=("Segoe UI", 10), padding=(12, 7))
        style.configure("TRadiobutton", background="#ffffff", foreground="#162033", font=("Segoe UI", 10))
        style.map("Primary.TButton", background=[("active", "#2454d6")])

    def _build_layout(self):
        container = ttk.Frame(self, padding=18)
        container.pack(fill="both", expand=True)

        ttk.Label(container, text="Encryption and Decryption Tool", style="Title.TLabel").pack(anchor="w")

        main = ttk.Frame(container)
        main.pack(fill="both", expand=True, pady=(16, 0))
        main.columnconfigure(0, weight=1)
        main.columnconfigure(1, weight=1)
        main.rowconfigure(0, weight=1)

        left = ttk.Frame(main, style="Panel.TFrame", padding=16)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        left.columnconfigure(0, weight=1)
        left.rowconfigure(4, weight=1)

        right = ttk.Frame(main, style="Panel.TFrame", padding=16)
        right.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
        right.columnconfigure(0, weight=1)
        right.rowconfigure(1, weight=1)

        ttk.Label(left, text="Algorithm", style="Panel.TLabel").grid(row=0, column=0, sticky="w")
        algorithm_row = ttk.Frame(left, style="Panel.TFrame")
        algorithm_row.grid(row=1, column=0, sticky="ew", pady=(6, 14))
        for value, label in (
            ("vigenere", "Vigenere"),
            ("base64", "Base64"),
            ("sha256", "SHA-256"),
        ):
            ttk.Radiobutton(
                algorithm_row,
                text=label,
                value=value,
                variable=self.algorithm,
                command=self._update_algorithm_state,
            ).pack(side="left", padx=(0, 12))

        ttk.Label(left, text="Operation", style="Panel.TLabel").grid(row=2, column=0, sticky="w")
        operation_row = ttk.Frame(left, style="Panel.TFrame")
        operation_row.grid(row=3, column=0, sticky="ew", pady=(6, 14))
        self.encrypt_radio = ttk.Radiobutton(operation_row, text="Encrypt / Encode", value="encrypt", variable=self.operation)
        self.decrypt_radio = ttk.Radiobutton(operation_row, text="Decrypt / Decode", value="decrypt", variable=self.operation)
        self.encrypt_radio.pack(side="left", padx=(0, 12))
        self.decrypt_radio.pack(side="left")

        input_frame = ttk.Frame(left, style="Panel.TFrame")
        input_frame.grid(row=4, column=0, sticky="nsew")
        input_frame.columnconfigure(0, weight=1)
        input_frame.rowconfigure(1, weight=1)

        ttk.Label(input_frame, text="Input text", style="Panel.TLabel").grid(row=0, column=0, sticky="w")
        self.input_text = tk.Text(
            input_frame,
            height=8,
            wrap="word",
            bg="#f8fafc",
            fg="#162033",
            insertbackground="#162033",
            relief="flat",
            padx=10,
            pady=10,
            font=("Consolas", 10),
        )
        self.input_text.grid(row=1, column=0, sticky="nsew", pady=(6, 12))

        self.key_label = ttk.Label(input_frame, text="Vigenere key", style="Panel.TLabel")
        self.key_label.grid(row=2, column=0, sticky="w")
        self.key_entry = ttk.Entry(input_frame, show="*", font=("Segoe UI", 10))
        self.key_entry.grid(row=3, column=0, sticky="ew", pady=(6, 6))
        ttk.Label(input_frame, text="The key must contain English letters only.", style="Hint.TLabel").grid(row=4, column=0, sticky="w")

        action_row = ttk.Frame(left, style="Panel.TFrame")
        action_row.grid(row=5, column=0, sticky="ew", pady=(14, 0))
        ttk.Button(action_row, text="Process", style="Primary.TButton", command=self.process_text).pack(side="left")
        ttk.Button(action_row, text="Clear", command=self.clear_fields).pack(side="left", padx=(8, 0))
        ttk.Button(action_row, text="Copy Result", command=self.copy_result).pack(side="left", padx=(8, 0))

        ttk.Label(right, text="Result", style="Panel.TLabel").grid(row=0, column=0, sticky="w")
        self.result_text = tk.Text(
            right,
            height=8,
            wrap="word",
            bg="#f8fafc",
            fg="#162033",
            relief="flat",
            padx=10,
            pady=10,
            font=("Consolas", 10),
            state="disabled",
        )
        self.result_text.grid(row=1, column=0, sticky="nsew", pady=(6, 0))

        status = ttk.Label(container, textvariable=self.status_text, foreground="#607089")
        status.pack(fill="x", pady=(12, 0))

    def _update_algorithm_state(self):
        algorithm = self.algorithm.get()
        is_hash = algorithm == "sha256"
        is_vigenere = algorithm == "vigenere"

        if is_hash:
            self.operation.set("encrypt")

        state = "disabled" if is_hash else "normal"
        self.encrypt_radio.configure(state=state)
        self.decrypt_radio.configure(state=state)

        key_state = "normal" if is_vigenere else "disabled"
        self.key_entry.configure(state=key_state)

    def process_text(self):
        text = self.input_text.get("1.0", "end-1c")
        if not text:
            messagebox.showwarning("Missing input", "Please enter text first.")
            return

        algorithm = self.algorithm.get()
        operation = self.operation.get()

        try:
            if algorithm == "vigenere":
                key = self.key_entry.get().strip()
                if operation == "encrypt":
                    result = vigenere_encrypt(text, key)
                    label = "Vigenere Encrypted"
                else:
                    result = vigenere_decrypt(text, key)
                    label = "Vigenere Decrypted"
            elif algorithm == "base64":
                if operation == "encrypt":
                    result = base64_encrypt(text)
                    label = "Base64 Encoded"
                else:
                    result = base64_decrypt(text.strip())
                    label = "Base64 Decoded"
            else:
                result = get_hash(text)
                label = "SHA-256 Hashed"
        except Exception as exc:
            messagebox.showerror("Processing error", str(exc))
            return

        self._set_result(result)
        self.status_text.set(f"Done: {label}")

    def _set_result(self, value):
        self.result_text.configure(state="normal")
        self.result_text.delete("1.0", "end")
        self.result_text.insert("1.0", value)
        self.result_text.configure(state="disabled")

    def clear_fields(self):
        self.input_text.delete("1.0", "end")
        self.key_entry.delete(0, "end")
        self._set_result("")
        self.status_text.set("Ready.")

    def copy_result(self):
        result = self.result_text.get("1.0", "end-1c")
        if not result:
            messagebox.showinfo("Nothing to copy", "There is no result yet.")
            return
        self.clipboard_clear()
        self.clipboard_append(result)
        self.status_text.set("Result copied to clipboard.")


def cli_main():
    print("=== Simple Encryption and Decryption Program ===")
    while True:
        print("\n1. Vigenere Cipher Encryption/Decryption")
        print("2. Base64 Encoding/Decoding")
        print("3. SHA-256 Hashing")
        print("0. Exit")

        choice = input("Select an option (0-3): ").strip()

        if choice == "0":
            print("Thanks for using the program. Goodbye!")
            break

        if choice not in ("1", "2", "3"):
            print("Invalid choice, please try again.")
            continue

        text = input("Enter text: ")

        try:
            if choice == "3":
                result = get_hash(text)
                print("Hashed text (cannot be decrypted):", result)
                continue

            operation = input("Do you want to (E)ncrypt or (D)ecrypt? ").lower()
            if operation not in ("e", "d"):
                print("Invalid operation choice, please try again.")
                continue

            if choice == "1":
                key1 = getpass.getpass("Enter the key (English letters only): ").strip()
                key2 = getpass.getpass("Confirm the key: ").strip()

                if key1 != key2:
                    print("Error: Keys do not match. Please try again.")
                    continue

                if operation == "e":
                    result = vigenere_encrypt(text, key1)
                    print("Encrypted text:", result)
                else:
                    result = vigenere_decrypt(text, key1)
                    print("Decrypted text:", result)

            elif choice == "2":
                if operation == "e":
                    result = base64_encrypt(text)
                    print("Encoded text:", result)
                else:
                    result = base64_decrypt(text.strip())
                    print("Decoded text:", result)
        except Exception as exc:
            print("Error:", exc)


def main():
    parser = argparse.ArgumentParser(description="Encryption and decryption tool")
    parser.add_argument("--cli", action="store_true", help="Run the console version instead of the GUI")
    args = parser.parse_args()

    if args.cli:
        cli_main()
    else:
        app = EncryptionApp()
        app.mainloop()


if __name__ == "__main__":
    main()
