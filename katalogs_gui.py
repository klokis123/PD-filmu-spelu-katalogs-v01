# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox, simpledialog
import random

katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    for ieraksts in katalogs:
        teksts = f"{ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10"
        saraksta_logs.insert(tk.END, teksts)

def pievienot_ierakstu():
    n = ievade_nosaukums.get()
    t = ievade_tips.get()
    z = ievade_zanrs.get()
    v = int(ievade_vertejums.get())
    s = ievade_statuss.get()

    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    ievade_nosaukums.delete(0, tk.END)
    ievade_tips.delete(0, tk.END)
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    ievade_statuss.delete(0, tk.END)
    atjaunot_sarakstu()

def ieteikt_nejausu():
    # 1. Izfiltrējam tikai tos ierakstus, kuru statuss ir "Plānots"
    planotie = [ieraksts for ieraksts in katalogs if ieraksts["statuss"].lower() == "plānots"]
    
    # 2. Pārbaudām, vai sarakstā vispār ir kāds plānots ieraksts
    if not planotie:
        messagebox.showinfo("Ieteikums", "Sarakstā nav neviena ieraksta ar statusu 'Plānots'!")
        return
    
    # 3. Izvēlamies vienu nejaušu ierakstu un parādām to
    izveletais = random.choice(planotie)
    messagebox.showinfo(
        "Nejaušais ieteikums", 
        f"Iesaku apskatīt:\n\n{izveletais['nosaukums']} ({izveletais['tips']}, {izveletais['zanrs']})"
    )

def dzest_izveleto():
    izveletie_indeksi = saraksta_logs.curselection()
    if not izveletie_indeksi:
        messagebox.showwarning("Uzmanību", "Vispirms izvēlies ierakstu sarakstā!")
        return
    
    indekss = izveletie_indeksi[0]
    nosaukums = katalogs[indekss]["nosaukums"]
    
    if messagebox.askyesno("Apstiprināt dzēšanu", f"Vai tiešām dzēst '{nosaukums}'?"):
        katalogs.pop(indekss)
        atjaunot_sarakstu()

def atzimet_ka_pabeigtu():
    izveletie_indeksi = saraksta_logs.curselection()
    if not izveletie_indeksi:
        messagebox.showwarning("Uzmanību", "Vispirms izvēlies ierakstu sarakstā!")
        return
    
    indekss = izveletie_indeksi[0]
    ieraksts = katalogs[indekss]
    
    if ieraksts["statuss"].lower() == "pabeigts":
        messagebox.showinfo("Info", f"'{ieraksts['nosaukums']}' jau ir atzīmēts kā pabeigts!")
        return

    # Paprasām lietotājam ievadīt vērtējumu no 1 līdz 10
    jauns_vertejums = simpledialog.askinteger(
        "Vērtējums",
        f"Ievadi vērtējumu ierakstam '{ieraksts['nosaukums']}' (1-10):",
        minvalue=1,
        maxvalue=10
    )

logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.5")
logs.geometry("520x530")

tk.Label(logs, text="Mans katalogs").pack()

saraksta_logs = tk.Listbox(logs, width=65, height=10)
saraksta_logs.pack(pady=5)

# Kopējais konteiners abām kolonnām
kolonnu_ramis = tk.Frame(logs)
kolonnu_ramis.pack(pady=10)

# --- 1. KOLONNA (Kreisā puse: jauna ieraksta pievienošana) ---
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

# --- 2. KOLONNA (Labā puse: darbības ar sarakstu) ---
laba_kolonna = tk.Frame(kolonnu_ramis)
laba_kolonna.pack(side=tk.LEFT, padx=20, anchor="n")

tk.Label(laba_kolonna, text="Darbības ar sarakstu", font=("Arial", 10, "bold")).pack(pady=(0, 5))

tk.Button(laba_kolonna, text="🎲 Nejaušs plānotais", width=22, command=ieteikt_nejausu).pack(pady=5)
tk.Button(laba_kolonna, text="✅ Atzīmēt kā pabeigtu", width=22, command=atzimet_ka_pabeigtu).pack(pady=5)
tk.Button(laba_kolonna, text="🗑️ Dzēst izvēlēto", width=22, command=dzest_izveleto).pack(pady=5)

atjaunot_sarakstu()
logs.mainloop()