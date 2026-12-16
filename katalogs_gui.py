# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox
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

logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.1")
logs.geometry("450x500")

tk.Label(logs, text="Mans katalogs").pack()

saraksta_logs = tk.Listbox(logs, width=55, height=10)
saraksta_logs.pack(pady=5)

# Poga nejaušajam ieteikumam
tk.Button(logs, text="🎲 Ieteikt nejaušu no plānotajiem", command=ieteikt_nejausu).pack(pady=5)

tk.Label(logs, text="Nosaukums:").pack()
ievade_nosaukums = tk.Entry(logs)
ievade_nosaukums.pack()

tk.Label(logs, text="Tips (Filma/Spēle):").pack()
ievade_tips = tk.Entry(logs)
ievade_tips.pack()

tk.Label(logs, text="Žanrs:").pack()
ievade_zanrs = tk.Entry(logs)
ievade_zanrs.pack()

tk.Label(logs, text="Vērtējums (0-10):").pack()
ievade_vertejums = tk.Entry(logs)
ievade_vertejums.pack()

tk.Label(logs, text="Statuss (Pabeigts/Plānots):").pack()
ievade_statuss = tk.Entry(logs)
ievade_statuss.pack()

tk.Button(logs, text="Pievienot", command=pievienot_ierakstu).pack(pady=10)

atjaunot_sarakstu()
logs.mainloop()