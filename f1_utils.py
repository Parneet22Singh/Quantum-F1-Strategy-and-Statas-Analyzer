import fastf1
import time
from rich.console import Console
from rich.prompt import Prompt
from rich.progress import track

console = Console()

def load_f1_session():
    try:
        year = int(Prompt.ask("[bold cyan]Enter race year[/bold cyan]", default="2024"))
        grand_prix = Prompt.ask("[bold cyan]Enter Grand Prix (e.g., Monaco, Silverstone)[/bold cyan]")
        session_type = Prompt.ask("[bold cyan]Enter session type[/bold cyan] (R = Race, Q = Qualifying, P = Practice)").upper()
        console.print(f"\n[bold green]📡 Loading {grand_prix} {year} {session_type} data...[/bold green]")
        session = fastf1.get_session(year, grand_prix, session_type)
        for _ in track(range(3), description="Loading telemetry data..."):
            time.sleep(0.35)
        session.load()
        console.print(f"[bold green]✅ Loaded {year} {grand_prix} {session_type} session successfully![/bold green]\n")
        return session, year, grand_prix, session_type
    except Exception as e:
        console.print(f"[bold red]Error loading session: {e}[/bold red]")
        raise SystemExit(1)
