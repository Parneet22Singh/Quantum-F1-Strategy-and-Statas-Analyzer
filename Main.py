from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

from session_loader import load_f1_session
from strategy_simulation import simulate_strategies_simple, simulate_strategies_full
from visualization_tools import session_stats, visualize_session, compare_drivers
from quantum_tools import quantum_race_predictor

console = Console()

def main_menu():
    console.print(Panel.fit(
        "[bold red]🏎 F1 Quantum Race Strategist — Minimal Modular Edition[/bold red]",
        style="bold blue"
    ))

    session, year, grand_prix, session_type = load_f1_session()

    while True:
        console.print(Panel.fit(
            "1️⃣ Monte-Carlo Strategy Simulation\n"
            "2️⃣ Simple Strategy\n"
            "3️⃣ Session Stats\n"
            "4️⃣ Visualize Fastest Laps\n"
            "5️⃣ Compare Drivers\n"
            "6️⃣ Quantum Race Predictor\n"
            "7️⃣ Exit",
            style="bold white"
        ))

        choice = Prompt.ask("Option")

        if choice == "1":
            driver = Prompt.ask("Driver code").upper()
            sims = int(Prompt.ask("Simulations?", default="500"))
            safety = float(Prompt.ask("Safety Car Prob?", default="0.06"))
            simulate_strategies_full(session, driver, sims, safety, grand_prix, year, session_type)

        elif choice == "2":
            driver = Prompt.ask("Driver code").upper()
            simulate_strategies_simple(session, driver)

        elif choice == "3":
            session_stats(session)

        elif choice == "4":
            visualize_session(session, grand_prix, year, session_type)

        elif choice == "5":
            d1 = Prompt.ask("Driver 1").upper()
            d2 = Prompt.ask("Driver 2").upper()
            compare_drivers(session, grand_prix, year, session_type, d1, d2)

        elif choice == "6":
            quantum_race_predictor()

        elif choice == "7":
            console.print(Panel("[bold red]🏁 Exiting. Goodbye![/bold red]"))
            break


if __name__ == "__main__":
    main_menu()
