# Filmu un spēļu katalogs v0.6 (SQLite datu bāze)
import tkinter as tk
from tkinter import messagebox, simpledialog
import random
import sqlite3

# --- DATU BĀZES FUNKCIJAS ---
def inicializet_db():
    savienojums = sqlite3.connect("katalogs.db")
    kursors = savienojums.cursor()
    
    # Izveidojam tabulu, ja tāda vēl neeksistē
    kursors.execute("""
        CREATE TABLE IF NOT EXISTS ieraksti (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nosaukums TEXT NOT NULL,
            tips TEXT NOT NULL,
            zanrs TEXT,
            vertejums INTEGER,
            statuss TEXT NOT NULL
        )
    """)
    
    # Pārbaudām, vai tabula ir tukša; ja ir — pievienojam sākotnējos paraugus
    kursors.execute("SELECT COUNT(*) FROM ieraksti")
    if kursors.fetchone()[0] == 0:
        sakotnejie = [
            ("Interstellar", "Filma", "Sci-Fi", 9, "Pabeigts"),
            ("The Witcher 3", "Spēle", "RPG", 10, "Pabeigts"),
            ("Dune: Part Two", "Filma", "Sci-Fi", 0, "Plānots"),
            ("Minecraft", "Spēle", "Sandbox", 8, "Pabeigts")
        ]
        kursors.executemany(
            "INSERT INTO ieraksti (nosaukums, tips, zanrs, vertejums, statuss) VALUES (?, ?, ?, ?, ?)",
            sakotnejie
        )
    
    savienojums.commit()
    savienojums.close()

def ieladet_no_db():
    savienojums = sqlite3.connect("katalogs.db")
    kursors = savienojums.cursor()
    kursors.execute("SELECT id, nosaukums, tips, zanrs, vertejums, statuss FROM ieraksti")
    rindas = kursors.fetchall()
    savienojums.close()
    
    # Pārveidojam datu bāzes rindas sarakstā ar vārdnīcām
    saraksts = []
    for r in rindas:
        saraksts.append({
            "id": r[0],
            "nosaukums": r[1],
            "tips": r[2],
            "zanrs": r[3],
            "vertejums": r[4],
            "statuss": r[5]
        })
    return saraksts

# --- SASKARNES UN LOĢIKAS FUNKCIJAS ---
katalogs = []

def atjaunot_sarakstu():
    global katalogs
    katalogs = ieladet_no_db()  # Vienmēr nolasām jaunākos datus no DB
    saraksta_logs.delete(0, tk.END)
    for ieraksts in katalogs:
        teksts = f"{ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10 [{ieraksts['statuss']}]"
        saraksta_logs.insert(tk.END, teksts)

def iegut_izveleto_indeksu():
    izveletie = saraksta_logs.curselection()
    if not izveletie:
        messagebox.showwarning("Uzmanību", "Vispirms sarakstā iezīmē kādu ierakstu!")
        return None
    return izveletie[0]

def pievienot_ierakstu():
    n = ievade_nosaukums.get().strip()
    t = ievade_tips.get().strip()
    z = ievade_zanrs.get().strip()
    s = ievade_statuss.get().strip()

    if not n or not t or not s:
        messagebox.showwarning("Uzmanību", "Lūdzu, aizpildi nosaukumu, tipu un statusu!")
        return

    try:
        v = int(ievade_vertejums.get())
        if not (0 <= v <= 10):
            raise ValueError
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt skaitlim no 0 līdz 10!")
        return

    # Saglabājam jauno ierakstu SQLite datu bāzē
    savienojums = sqlite3.connect("katalogs.db")
    kursors = savienojums.cursor()
    kursors.execute(
        "INSERT INTO ieraksti (nosaukums, tips, zanrs, vertejums, statuss) VALUES (?, ?, ?, ?, ?)",
        (n, t, z, v, s)
    )
    savienojums.commit()
    savienojums.close()

    ievade_nosaukums.delete(0, tk.END)
    ievade_tips.delete(0, tk.END)
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    ievade_statuss.delete(0, tk.END)
    atjaunot_sarakstu()

def ieteikt_nejausu():
    planotie = [ieraksts for ieraksts in katalogs if ieraksts["statuss"].lower() == "plānots"]
    if not planotie:
        messagebox.showinfo("Ieteikums", "Sarakstā nav neviena ieraksta ar statusu 'Plānots'!")
        return
    izveletais = random.choice(planotie)
    messagebox.showinfo(
        "Nejaušais ieteikums", 
        f"Iesaku apskatīt:\n\n{izveletais['nosaukums']} ({izveletais['tips']}, {izveletais['zanrs']})"
    )

def dzest_izveleto():
    indekss = iegut_izveleto_indeksu()
    if indekss is None:
        return
    
    ieraksts = katalogs[indekss]
    if messagebox.askyesno("Apstiprināt dzēšanu", f"Vai tiešām dzēst '{ieraksts['nosaukums']}'?"):
        savienojums = sqlite3.connect("katalogs.db")
        kursors = savienojums.cursor()
        kursors.execute("DELETE FROM ieraksti WHERE id = ?", (ieraksts["id"],))
        savienojums.commit()
        savienojums.close()
        atjaunot_sarakstu()

def atzimet_ka_pabeigtu():
    indekss = iegut_izveleto_indeksu()
    if indekss is None:
        return
    
    ieraksts = katalogs[indekss]
    if ieraksts["statuss"].lower() == "pabeigts":
        messagebox.showinfo("Info", f"'{ieraksts['nosaukums']}' jau ir atzīmēts kā pabeigts!")
        return

    jauns_vertejums = simpledialog.askinteger(
        "Vērtējums",
        f"Ievadi vērtējumu ierakstam '{ieraksts['nosaukums']}' (1-10):",
        minvalue=1,
        maxvalue=10
    )
    
    if jauns_vertejums is not None:
        savienojums = sqlite3.connect("katalogs.db")
        kursors = savienojums.cursor()
        kursors.execute(
            "UPDATE ieraksti SET statuss = 'Pabeigts', vertejums = ? WHERE id = ?",
            (jauns_vertejums, ieraksts["id"])
        )
        savienojums.commit()
        savienojums.close()
        atjaunot_sarakstu()

# --- PROGRAMMAS PALAIŠANA ---
inicializet_db()

logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.6 (SQLite)")
logs.geometry("520x530")

tk.Label(logs, text="Mans katalogs").pack()

saraksta_logs = tk.Listbox(logs, width=65, height=10)
saraksta_logs.pack(pady=5)

kolonnu_ramis = tk.Frame(logs)
kolonnu_ramis.pack(pady=10)

# --- 1. KOLONNA (Jauns ieraksts) ---
kreisa_kolonna = tk.Frame(kolonnu_ramis)
kreisa_kolonna.pack(side=tk.LEFT, padx=20, anchor="n")

tk.Label(kreisa_kolonna, text="Jauns ieraksts", font=("Arial", 10, "bold")).pack(pady=(0, 5))

tk.Label(kreisa_kolonna, text="Nosaukums:").pack()
ievade_nosaukums = tk.Entry(kreisa_kolonna)
ievade_nosaukums.pack()

tk.Label(kreisa_kolonna, text="Tips (Filma/Spēle):").pack()
ievade_tips = tk.Entry(kreisa_kolonna)
ievade_tips.pack()

tk.Label(kreisa_kolonna, text="Žanrs:").pack()
ievade_zanrs = tk.Entry(kreisa_kolonna)
ievade_zanrs.pack()

tk.Label(kreisa_kolonna, text="Vērtējums (0-10):").pack()
ievade_vertejums = tk.Entry(kreisa_kolonna)
ievade_vertejums.pack()

tk.Label(kreisa_kolonna, text="Statuss (Pabeigts/Plānots):").pack()
ievade_statuss = tk.Entry(kreisa_kolonna)
ievade_statuss.pack()

tk.Button(kreisa_kolonna, text="Pievienot", width=20, command=pievienot_ierakstu).pack(pady=10)

# --- 2. KOLONNA (Darbības) ---
laba_kolonna = tk.Frame(kolonnu_ramis)
laba_kolonna.pack(side=tk.LEFT, padx=20, anchor="n")

tk.Label(laba_kolonna, text="Darbības ar sarakstu", font=("Arial", 10, "bold")).pack(pady=(0, 5))

tk.Button(laba_kolonna, text="🎲 Nejaušs plānotais", width=22, command=ieteikt_nejausu).pack(pady=5)
tk.Button(laba_kolonna, text="✅ Atzīmēt kā pabeigtu", width=22, command=atzimet_ka_pabeigtu).pack(pady=5)
tk.Button(laba_kolonna, text="🗑️ Dzēst izvēlēto", width=22, command=dzest_izveleto).pack(pady=5)

atjaunot_sarakstu()
logs.mainloop()