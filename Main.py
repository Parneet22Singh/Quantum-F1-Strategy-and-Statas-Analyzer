
### 3. **main.py**  
This file will act as the entry point for the project and handle the CLI menu.

```python
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from f1_utils import load_f1_session, simulate_strategies_full, simulate_strategies_simple
from session_stats import session_stats
from visualizations import visualize_session, compare_drivers
from quantum_simulation import quantum_race_predictor
from driver_comparison import compare_drivers

def display_menu():
    console = Console()
    console.print(Panel.fit(
        "[bold white]Select an Option[/bold white]\n"
        "1️⃣  Simulate Pit Strategies (Realistic Monte-Carlo)\n"
        "2️⃣  Simulate Pit Strategies (Simple quick)\n"
        "3️⃣  View Session Stats\n"
        "4️⃣  Visualize Fastest Laps\n"
        "5️⃣  Explore Session Attributes\n"
        "6️⃣  Compare Drivers\n"
        "7️⃣  Quantum Race Predictor (QRNG)\n"
        "8️⃣  Exit\n",
        style="bold blue"
    ))

def main():
    session, year, grand_prix, session_type = load_f1_session()

    while True:
        display_menu()
        option = Prompt.ask("Enter choice", choices=[str(i) for i in range(1, 9)])
        
        if option == "1":
            driver_code = Prompt.ask("Enter driver code (e.g., HAM, VER, LEC)").upper()
            sims = int(Prompt.ask("How many Monte-Carlo simulations per strategy?", default="500"))
            safety_p = float(Prompt.ask("Safety car probability (0-1)?", default="0.06"))
            simulate_strategies_full(driver_code, n_sim=sims, starting_compound="MEDIUM", safety_car_prob=safety_p, show_plot=True)
        elif option == "2":
            driver_code = Prompt.ask("Enter driver code (e.g., HAM, VER, LEC)").upper()
            simulate_strategies_simple(driver_code)
        elif option == "3":
            session_stats(session)
        elif option == "4":
            visualize_session(session)
        elif option == "5":
            explore_attributes(session)
        elif option == "6":
            compare_drivers(session)
        elif option == "7":
            quantum_race_predictor()
        elif option == "8":
            console.print(Panel.fit("[bold red]🏁 Exiting F1 Realistic CLI. Goodbye![/bold red]"))
            break

