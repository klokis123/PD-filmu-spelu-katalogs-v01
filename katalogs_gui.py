# Filmu un spēļu katalogs v0.7 (Krāsains dizains + SQLite)
import tkinter as tk
from tkinter import messagebox, simpledialog
import random
import sqlite3

# --- KRĀSU PALETE ---
KRASA_FONS = "#1e272e"          # Tumši pelēkzils logs
KRASA_KARTINA = "#2f3640"       # Nedaudz gaišāks fons sarakstam un laukiem
KRASA_TEKSTS = "#f5f6fa"        # Gaiši balts teksts
KRASA_POGA_PIEVIENOT = "#00a8ff" # Spilgti zila
KRASA_POGA_NEJAUSS = "#9c88ff"   # Violeta
KRASA_POGA_PABEIGTS = "#4cd137"  # Zaļa
KRASA_POGA_DZEST = "#e84118"     # Sarkana

# --- DATU BĀZES FUNKCIJAS ---
def inicializet_db():
    savienojums = sqlite3.connect("katalogs.db")
    kursors = savienojums.cursor()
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
    katalogs = ieladet_no_db()
    saraksta_logs.delete(0, tk.END)
    for ieraksts in katalogs:
        teksts = f" {ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10 [{ieraksts['statuss']}]"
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
logs.title("Filmu un spēļu katalogs v0.7")
logs.geometry("540x560")
logs.configure(bg=KRASA_FONS)

tk.Label(
    logs, text="🎬 Mans filmu un spēļu katalogs 🎮", 
    bg=KRASA_FONS, fg=KRASA_TEKSTS, font=("Arial", 13, "bold")
).pack(pady=(12, 5))

saraksta_logs = tk.Listbox(
    logs, width=65, height=10,
    bg=KRASA_KARTINA, fg=KRASA_TEKSTS,
    selectbackground="#00a8ff", selectforeground="white",
    font=("Arial", 10), bd=0, highlightthickness=1, highlightbackground="#485460"
)
saraksta_logs.pack(pady=5)

kolonnu_ramis = tk.Frame(logs, bg=KRASA_FONS)
kolonnu_ramis.pack(pady=10)

# --- 1. KOLONNA (Jauns ieraksts) ---
kreisa_kolonna = tk.Frame(kolonnu_ramis, bg=KRASA_FONS)
kreisa_kolonna.pack(side=tk.LEFT, padx=20, anchor="n")

tk.Label(kreisa_kolonna, text="Jauns ieraksts", bg=KRASA_FONS, fg="#00a8ff", font=("Arial", 11, "bold")).pack(pady=(0, 5))

def izveidot_lauku(vecaks, teksts):
    tk.Label(vecaks, text=teksts, bg=KRASA_FONS, fg=KRASA_TEKSTS, font=("Arial", 9)).pack(pady=(3, 0))
    lauks = tk.Entry(vecaks, bg=KRASA_KARTINA, fg=KRASA_TEKSTS, insertbackground="white", bd=1, relief="flat", width=24)
    lauks.pack(ipady=3)
    return lauks

ievade_nosaukums = izveidot_lauku(kreisa_kolonna, "Nosaukums:")
ievade_tips = izveidot_lauku(kreisa_kolonna, "Tips (Filma/Spēle):")
ievade_zanrs = izveidot_lauku(kreisa_kolonna, "Žanrs:")
ievade_vertejums = izveidot_lauku(kreisa_kolonna, "Vērtējums (0-10):")
ievade_statuss = izveidot_lauku(kreisa_kolonna, "Statuss (Pabeigts/Plānots):")

tk.Button(
    kreisa_kolonna, text="➕ Pievienot", width=20,
    bg=KRASA_POGA_PIEVIENOT, fg="white", activebackground="#0097e6",
    font=("Arial", 10, "bold"), bd=0, pady=5, cursor="hand2",
    command=pievienot_ierakstu
).pack(pady=12)

# --- 2. KOLONNA (Darbības) ---
laba_kolonna = tk.Frame(kolonnu_ramis, bg=KRASA_FONS)
laba_kolonna.pack(side=tk.LEFT, padx=20, anchor="n")

tk.Label(laba_kolonna, text="Darbības ar sarakstu", bg=KRASA_FONS, fg="#fbc531", font=("Arial", 11, "bold")).pack(pady=(0, 5))

tk.Button(
    laba_kolonna, text="🎲 Nejaušs plānotais", width=22,
    bg=KRASA_POGA_NEJAUSS, fg="white", activebackground="#8c7ae6",
    font=("Arial", 10, "bold"), bd=0, pady=6, cursor="hand2",
    command=ieteikt_nejausu
).pack(pady=6)

tk.Button(
    laba_kolonna, text="✅ Atzīmēt kā pabeigtu", width=22,
    bg=KRASA_POGA_PABEIGTS, fg="white", activebackground="#44bd32",
    font=("Arial", 10, "bold"), bd=0, pady=6, cursor="hand2",
    command=atzimet_ka_pabeigtu
).pack(pady=6)

tk.Button(
    laba_kolonna, text="🗑️ Dzēst izvēlēto", width=22,
    bg=KRASA_POGA_DZEST, fg="white", activebackground="#c23616",
    font=("Arial", 10, "bold"), bd=0, pady=6, cursor="hand2",
    command=dzest_izveleto
).pack(pady=6)

atjaunot_sarakstu()
logs.mainloop()