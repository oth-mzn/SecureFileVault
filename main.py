
import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


# ==========================================
# PARAMETRES DE CHIFFREMENT
# ==========================================

SALT_SIZE = 16
NONCE_SIZE = 12


# ==========================================
# TRANSFORMATION DU MOT DE PASSE EN CLE
# ==========================================

def derive_key(password, salt):

    kdf = Scrypt(
        salt=salt,
        length=32,
        n=2**14,
        r=8,
        p=1
    )

    return kdf.derive(password.encode("utf-8"))


# ==========================================
# CHIFFREMENT
# ==========================================

def encrypt_file(file_path, password):

    salt = os.urandom(SALT_SIZE)
    key = derive_key(password, salt)

    aes = AESGCM(key)

    with open(file_path, "rb") as file:
        data = file.read()

    nonce = os.urandom(NONCE_SIZE)

    encrypted_data = aes.encrypt(nonce, data, None)

    output_path = file_path + ".enc"

    with open(output_path, "xb") as file:
        file.write(b"SFV1" + salt + nonce + encrypted_data)

    return output_path


# ==========================================
# DECHIFFREMENT
# ==========================================

def decrypt_file(encrypted_file_path, password):

    with open(encrypted_file_path, "rb") as file:
        content = file.read()

    if len(content) < 48 or content[:4] != b"SFV1":
        raise ValueError("Format de fichier invalide.")

    salt = content[4:20]
    nonce = content[20:32]
    encrypted_data = content[32:]

    key = derive_key(password, salt)

    aes = AESGCM(key)

    decrypted_data = aes.decrypt(nonce, encrypted_data, None)

    output_path = encrypted_file_path[:-4] + ".decrypted"

    with open(output_path, "xb") as file:
        file.write(decrypted_data)

    return output_path


# ==========================================
# INTERFACE GRAPHIQUE
# ==========================================

selected_file = None


def select_file():

    global selected_file

    file_path = filedialog.askopenfilename(
        title="Selectionner un fichier"
    )

    if file_path:
        selected_file = file_path
        file_label.config(text=os.path.basename(file_path))


def process_file():

    password = password_entry.get()

    if not selected_file:
        messagebox.showwarning(
            "Attention",
            "Selectionnez un fichier."
        )
        return

    if not password:
        messagebox.showwarning(
            "Attention",
            "Entrez un mot de passe."
        )
        return

    try:

        if mode.get() == "encrypt":

            if selected_file.endswith(".enc"):
                messagebox.showwarning(
                    "Attention",
                    "Ce fichier semble deja chiffre."
                )
                return

            result = encrypt_file(selected_file, password)

            messagebox.showinfo(
                "Succes",
                f"Fichier chiffre avec succes !\n\n{result}"
            )

        else:

            if not selected_file.endswith(".enc"):
                messagebox.showwarning(
                    "Attention",
                    "Selectionnez un fichier .enc."
                )
                return

            result = decrypt_file(selected_file, password)

            messagebox.showinfo(
                "Succes",
                f"Fichier dechiffre avec succes !\n\n{result}"
            )

        status_label.config(text="Operation terminee avec succes.")

    except FileExistsError:

        messagebox.showerror(
            "Erreur",
            "Le fichier de destination existe deja."
        )

    except ValueError as error:

        messagebox.showerror("Erreur", str(error))

    except Exception as error:

        from cryptography.exceptions import InvalidTag

        if isinstance(error, InvalidTag):
            messagebox.showerror(
                "Erreur",
                "Mot de passe incorrect ou fichier modifie."
            )
        else:
            messagebox.showerror(
                "Erreur",
                f"Une erreur est survenue : {error}"
            )

    finally:
        password_entry.delete(0, tk.END)


# ==========================================
# CREATION DE LA FENETRE
# ==========================================

root = tk.Tk()

root.title("SecureFileVault")
root.geometry("500x480")
root.resizable(False, False)

root.configure(bg="#101827")


# TITRE

title = tk.Label(
    root,
    text="SECURE FILE VAULT",
    font=("Arial", 22, "bold"),
    fg="#38BDF8",
    bg="#101827"
)

title.pack(pady=(30, 5))


subtitle = tk.Label(
    root,
    text="Protegez vos fichiers avec AES-256-GCM",
    font=("Arial", 10),
    fg="#CBD5E1",
    bg="#101827"
)

subtitle.pack(pady=(0, 25))


# CHOIX DU MODE

mode = tk.StringVar(value="encrypt")

mode_frame = tk.Frame(root, bg="#101827")
mode_frame.pack(pady=10)

tk.Radiobutton(
    mode_frame,
    text="Chiffrer",
    variable=mode,
    value="encrypt",
    fg="white",
    bg="#101827",
    selectcolor="#2563EB",
    activebackground="#101827",
    activeforeground="white",
    font=("Arial", 11)
).pack(side="left", padx=20)

tk.Radiobutton(
    mode_frame,
    text="Dechiffrer",
    variable=mode,
    value="decrypt",
    fg="white",
    bg="#101827",
    selectcolor="#2563EB",
    activebackground="#101827",
    activeforeground="white",
    font=("Arial", 11)
).pack(side="left", padx=20)


# SELECTION DU FICHIER

file_frame = tk.Frame(
    root,
    bg="#1E293B",
    width=400,
    height=110
)

file_frame.pack(pady=20)
file_frame.pack_propagate(False)

tk.Button(
    file_frame,
    text="Selectionner un fichier",
    command=select_file,
    bg="#2563EB",
    fg="white",
    font=("Arial", 11, "bold"),
    relief="flat",
    padx=15,
    pady=8
).pack(pady=(15, 8))

file_label = tk.Label(
    file_frame,
    text="Aucun fichier selectionne",
    fg="#CBD5E1",
    bg="#1E293B",
    font=("Arial", 9)
)

file_label.pack()


# MOT DE PASSE

tk.Label(
    root,
    text="Mot de passe",
    fg="white",
    bg="#101827",
    font=("Arial", 11)
).pack(pady=(10, 5))

password_entry = tk.Entry(
    root,
    show="*",
    width=35,
    font=("Arial", 12),
    bg="#1E293B",
    fg="white",
    insertbackground="white",
    relief="flat"
)

password_entry.pack(ipady=8)


# BOUTON PRINCIPAL

tk.Button(
    root,
    text="LANCER L'OPERATION",
    command=process_file,
    bg="#0EA5E9",
    fg="white",
    font=("Arial", 12, "bold"),
    relief="flat",
    padx=25,
    pady=12
).pack(pady=25)


# STATUT

status_label = tk.Label(
    root,
    text="En attente d'un fichier...",
    fg="#94A3B8",
    bg="#101827",
    font=("Arial", 9)
)

status_label.pack()


# LANCEMENT

root.mainloop()
