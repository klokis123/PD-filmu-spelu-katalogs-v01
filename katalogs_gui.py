import tkinter as tk
from tkinter import messagebox
import sqlite3

DB_FAILS = "katalogs.db"

def izveidot_db():
    savienojums = sqlite3.connect(DB_FAILS)
    kursors = savienojums.cursor()
    
    # Izveido tabulu, ja tā vēl neeksistē
    kursors.execute("""
        CREATE TABLE IF NOT EXISTS ieraksti (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nosaukums TEXT NOT NULL,
            tips TEXT NOT NULL,
            zanrs TEXT NOT NULL,
            vertejums INTEGER NOT NULL,
            statuss TEXT NOT NULL
        )
    """)
    
    # Pārbauda, vai tabula ir tukša; ja ir, pievieno sākotnējos datus
    kursors.execute("SELECT COUNT(*) FROM ieraksti")
    if kursors.fetchone()[0] == 0:
        sakuma_dati = [
            ("Interstellar", "Filma", "Sci-Fi", 9, "Pabeigts"),
            ("The Witcher 3", "Spēle", "RPG", 10, "Pabeigts"),
            ("Dune: Part Two", "Filma", "Sci-Fi", 0, "Plānots"),
            ("Minecraft", "Spēle", "Sandbox", 8, "Pabeigts"),
            ("Dark souls", "Spēle", "action RPG", 9, "Pabeigts")
        ]
        kursors.executemany("""
            INSERT INTO ieraksti (nosaukums, tips, zanrs, vertejums, statuss)
            VALUES (?, ?, ?, ?, ?)
        """, sakuma_dati)
        
    savienojums.commit()
    savienojums.close()

# Saraksts, kas glabā datu bāzes ID katrai Listbox rindiņai
ierakstu_id = []

def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    ierakstu_id.clear()
    
    savienojums = sqlite3.connect(DB_FAILS)
    kursors = savienojums.cursor()
    kursors.execute("SELECT id, nosaukums, tips, zanrs, vertejums, statuss FROM ieraksti")
    
    for rinda in kursors.fetchall():
        db_id, nosaukums, tips, zanrs, vertejums, statuss = rinda
        ierakstu_id.append(db_id)
        teksts = f"{nosaukums} ({tips} | {zanrs}) - {vertejums}/10 [{statuss}]"
        saraksta_logs.insert(tk.END, teksts)
        
    savienojums.close()

def pievienot_ierakstu():
    n = ievade_nosaukums.get().strip()
    t = tips_var.get()
    z = ievade_zanrs.get().strip()
    s = statuss_var.get()

    if not n or not z:
        messagebox.showwarning("Brīdinājums", "Lūdzu, aizpildi nosaukumu un žanru!")
        return

    try:
        v = int(ievade_vertejums.get())
        if v < 0 or v > 10:
            messagebox.showerror("Kļūda", "Vērtējumam jābūt no 0 līdz 10!")
            return
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim!")
        return

    # Saglabā jauno ierakstu datu bāzē
    savienojums = sqlite3.connect(DB_FAILS)
    kursors = savienojums.cursor()
    kursors.execute("""
        INSERT INTO ieraksti (nosaukums, tips, zanrs, vertejums, statuss)
        VALUES (?, ?, ?, ?, ?)
    """, (n, t, z, v, s))
    savienojums.commit()
    savienojums.close()

    # Notīra ievades laukus
    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    statuss_var.set("Plānots")
    
    atjaunot_sarakstu()

def dzest_ierakstu():
    izveletais = saraksta_logs.curselection()
    if not izveletais:
        messagebox.showinfo("Info", "Vispirms izvēlies ierakstu no saraksta!")
        return
        
    indekss = izveletais[0]
    db_id = ierakstu_id[indekss]
    
    savienojums = sqlite3.connect(DB_FAILS)
    kursors = savienojums.cursor()
    kursors.execute("DELETE FROM ieraksti WHERE id = ?", (db_id,))
    savienojums.commit()
    savienojums.close()
    
    atjaunot_sarakstu()

# Sagatavo datu bāzi pirms loga atvēršanas
izveidot_db()

logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v1.0 (SQLite)")
logs.geometry("480x560")

tk.Label(logs, text="Mans katalogs", font=("Arial", 12, "bold")).pack(pady=5)

saraksta_logs = tk.Listbox(logs, width=60, height=10)
saraksta_logs.pack(pady=5)

tk.Button(logs, text="Dzēst izvēlēto", command=dzest_ierakstu).pack(pady=2)

tk.Label(logs, text="Nosaukums:").pack()
ievade_nosaukums = tk.Entry(logs, width=30)
ievade_nosaukums.pack()

tk.Label(logs, text="Tips (Filma/Spēle):").pack()
tips_var = tk.StringVar(value="Filma")
tk.OptionMenu(logs, tips_var, "Filma", "Spēle").pack()

tk.Label(logs, text="Žanrs:").pack()
ievade_zanrs = tk.Entry(logs, width=30)
ievade_zanrs.pack()

tk.Label(logs, text="Vērtējums (0-10):").pack()
ievade_vertejums = tk.Entry(logs, width=30)
ievade_vertejums.pack()

tk.Label(logs, text="Statuss:").pack()
statuss_var = tk.StringVar(value="Plānots")
tk.OptionMenu(logs, statuss_var, "Pabeigts", "Plānots").pack()

tk.Button(logs, text="Pievienot katalogam", command=pievienot_ierakstu).pack(pady=10)

atjaunot_sarakstu()
logs.mainloop()