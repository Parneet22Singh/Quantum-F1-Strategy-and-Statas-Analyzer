import time
import fastf1
from fastf1 import plotting
from rich.console import Console
from rich.prompt import Prompt
from rich.progress import track
from rich.panel import Panel
import os

console = Console()

os.makedirs("./f1_cache", exist_ok=True)
fastf1.Cache.enable_cache("./f1_cache")
plotting.setup_mpl(misc_mpl_mods=False)

def load_f1_session():
    try:
        year = int(Prompt.ask("Enter race year", default="2024"))
        gp = Prompt.ask("Enter Grand Prix name (e.g., Monaco, Silverstone)")
        session_type = Prompt.ask("Enter session type (R/Q/P)").upper()

        console.print(f"[green]Loading {gp} {year} {session_type}...[/green]")

        session = fastf1.get_session(year, gp, session_type)
        for _ in track(range(3), description="Loading telemetry"):
            time.sleep(0.35)

        session.load()
        console.print("[bold green]Session loaded successfully![/bold green]")

        return session, year, gp, session_type

    except Exception as e:
        console.print(f"[bold red]Error loading session: {e}[/bold red]")
        raise
