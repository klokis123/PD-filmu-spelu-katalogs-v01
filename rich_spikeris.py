# ==============================================================================
# RICH ŠPIKERIS — INTERAKTĪVS PARAUGS (bez klasēm / class)
# ==============================================================================
# Pirms palaišanas pārliecinies, ka bibliotēka ir uzinstalēta:
#     pip install rich
# (vai: python -m pip install rich)
#
# Palaid šo failu VS Code terminālī, lai redzētu, kā katrs elements izskatās!
# Vari droši skatīties kodu un izmantot atsevišķus fragmentus savā katalogs.py.
# ==============================================================================


from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt  # Papildu rīks ērtai ievadei ar izvēlēm

# Izveidojam galveno Console objektu (ar to drukāsim visu parastā print() vietā)
console = Console()

# --- 1. SĀKOTNĒJIE TESTA DATI ---
piemera_dati = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "Hollow Knight", "tips": "Spēle", "zanrs": "Metroidvania", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
]


# --- 2. FUNKCIJU PARAUGI ---

def paradit_krasas_un_stilus():
    """Parāda, kā iekrāsot tekstu un lietot atdalīšanas līnijas (rule)."""
    console.rule("[bold cyan]1. KRĀSAS UN STILI[/bold cyan]")

    # Krāsas un stilus raksta kvadrātiekavās kā tagus: [stils]teksts[/stils]
    console.print("[bold green]Veiksmīgi![/bold green] Ieraksts tika pievienots.")
    console.print("[bold red]Kļūda![/bold red] Vērtējumam jābūt no 0 līdz 10.")
    console.print("[bold yellow]Uzmanību![/bold yellow] Sarakstā nav neviena plānota ieraksta.")
    console.print("[italic cyan]Padoms:[/italic cyan] vari kombinēt [bold underline magenta]vairākus stilus[/bold underline magenta] kopā!")
    console.print("[dim]Blāvs (dim) teksts labi der paskaidrojumiem un palīgtekstiem.[/dim]\n")


def paradit_izvelni():
    """Parāda, kā izveidot glītu izvēlni Panel rāmī."""
    console.rule("[bold cyan]2. IZVĒLNE RĀMĪ (Panel)[/bold cyan]")

    izvelnes_teksts = (
        "[bold cyan]1.[/bold cyan] Parādīt visu katalogu\n"
        "[bold cyan]2.[/bold cyan] Pievienot jaunu ierakstu\n"
        "[bold cyan]3.[/bold cyan] Parādīt statistiku\n"
        "[bold red]4.[/bold red] Beigt darbu"
    )

    # Panel izveido rāmi ap tekstu; expand=False pielāgo rāmja platumu tekstam
    console.print(
        Panel(
            izvelnes_teksts,
            title="[bold white]Galvenā izvēlne[/bold white]",
            subtitle="[dim]Izvēlies 1–4[/dim]",
            border_style="cyan",
            expand=False,
            padding=(1, 3)  # (augša/apakša, kreisā/labā mala)
        )
    )
    print()  # Tukša rinda atstarpei


def paradit_tabulu(dati):
    """Parāda pilnu 6 kolonnu Table ar krāsainiem statusiem un līdzināšanu."""
    console.rule("[bold cyan]3. KRĀSAINA TABULA (Table)[/bold cyan]")

    # show_lines=True pievieno horizontālas līnijas starp rindām
    tabula = Table(title="Filmu un spēļu katalogs", show_lines=True, header_style="bold magenta")

    # Pievienojam kolonnas (justify: "left", "center" vai "right")
    tabula.add_column("Nr.", justify="center", style="dim", width=4)
    tabula.add_column("Nosaukums", style="bold white")
    tabula.add_column("Tips", justify="center", style="cyan")
    tabula.add_column("Žanrs", style="white")
    tabula.add_column("Vērtējums", justify="center")
    tabula.add_column("Statuss", justify="center")

    # Aizpildām rindas ciklā (SVARĪGI: add_row pieņem TIKAI tekstu str!)
    for nr, ieraksts in enumerate(dati, start=1):
        # Dinamiska krāsa atkarībā no statusa
        if ieraksts["statuss"] == "Pabeigts":
            statuss_teksts = "[bold green]Pabeigts[/bold green]"
        else:
            statuss_teksts = "[bold yellow]Plānots[/bold yellow]"

        # Dinamisks noformējums vērtējumam (9–10 izceļam zelta krāsā)
        v = ieraksts["vertejums"]
        if v >= 9:
            vert_teksts = f"[bold yellow]{v}/10 ★[/bold yellow]"
        elif v == 0:
            vert_teksts = "[dim]Nav[/dim]"
        else:
            vert_teksts = f"{v}/10"

        tabula.add_row(
            str(nr),                 # Skaitli obligāti pārveido par str()!
            ieraksts["nosaukums"],
            ieraksts["tips"],
            ieraksts["zanrs"],
            vert_teksts,
            statuss_teksts
        )

    console.print(tabula)
    print()


def drosas_ievades_piemeri():
    """Parāda 2 veidus, kā droši nolasīt datus (ar Prompt.ask un ar try/except)."""
    console.rule("[bold cyan]4. DROŠA IEVADE (Prompt un try/except)[/bold cyan]")

    # A) rich.prompt.Prompt ar choices — automātiski nepieņem nepareizas vērtības!
    tips = Prompt.ask(
        "[bold]Izvēlies tipu[/bold]",
        choices=["Filma", "Spēle"],
        default="Filma"
    )
    console.print(f"[green]Tu izvēlējies:[/green] {tips}")

    # B) Klasiskā validācija veselam skaitlim 0–10 ar try/except
    while True:
        try:
            v = int(input("Ievadi testa vērtējumu (0-10): "))
            if 0 <= v <= 10:
                console.print(f"[bold green]Derīgs vērtējums:[/bold green] {v}/10")
                break
            console.print("[bold red]Kļūda![/bold red] Skaitlim jābūt robežās no 0 līdz 10.")
        except ValueError:
            console.print("[bold red]Kļūda![/bold red] Lūdzu, ievadi veselu skaitli, nevis tekstu!")


# --- 3. GALVENĀ PROGRAMMA (parāda visus piemērus pēc kārtas) ---
console.print(
    Panel.fit(
        "[bold cyan]RICH BIBLIOTĒKAS ŠPIKERIS[/bold cyan]\n[dim]Vizuālie elementi konsoles lietotnei[/dim]",
        border_style="bright_blue"
    )
)
print()

paradit_krasas_un_stilus()
paradit_izvelni()
paradit_tabulu(piemera_dati)

# Piedāvājam izmēģināt arī interaktīvo ievadi
testet = Prompt.ask("Vai vēlies izmēģināt 4. sadaļu (drošo ievadi)?", choices=["j", "n"], default="j")
if testet == "j":
    drosas_ievades_piemeri()

console.print("\n[bold green]Špikera demonstrācija pabeigta![/bold green]")


# ==============================================================================
# 4 BIEŽĀKĀS KĻŪDAS AR RICH (ko vērts pārbaudīt, ja kaut kas nestrādā):
# 1. tabula.add_row(1, "Filma", 9) --> NEPAREIZI! add_row() pieņem tikai str!
#    tabula.add_row(str(1), "Filma", str(9)) --> PAREIZI!
# 2. console.print("[red]Kļūda!") --> aizvērt tagu ar [/red], lai krāsa nepaliek tālāk.
# 3. ModuleNotFoundError: No module named 'rich' --> terminālī palaid:
#    pip install rich  (vai python -m pip install rich)
# 4. print("[green]OK[/green]") --> parastais print() nekrāso! Lieto console.print().
# ==============================================================================
