import time
from rich.console import Console
from rich.table import Table
from rich.live import Live
from rich.panel import Panel
from rich.text import Text

from sensor_simulator import SensorSimulator
from data_logger import DataLogger

console   = Console()
simulator = SensorSimulator()
logger    = DataLogger()


def build_panel(data: dict) -> Panel:
    T   = data["temperature_c"]
    RH  = data["humidity_pct"]
    HI  = data["heat_index_c"]
    mot = data["motion_detected"]
    com = data["comfort_level"]

    temp_color = "red" if T > 37 else "yellow" if T > 33 else "green"
    hum_color  = "blue" if RH > 80 else "cyan"

    table = Table(show_header=True, header_style="bold magenta",
                  border_style="dim", min_width=54)
    table.add_column("Sensor",    style="dim",  width=22)
    table.add_column("Reading",               width=16)
    table.add_column("Status",                width=16)

    table.add_row(
        "Temperature",
        f"[{temp_color}]{T} °C[/]",
        "[red]HIGH[/]"    if T > 37 else "[yellow]WARM[/]" if T > 33 else "[green]NORMAL[/]",
    )
    table.add_row(
        "Humidity",
        f"[{hum_color}]{RH} %[/]",
        "[blue]HIGH[/]" if RH > 80 else "[cyan]NORMAL[/]",
    )
    table.add_row(
        "Heat Index",
        f"[yellow]{HI} °C[/]",
        "[red]CRITICAL[/]" if HI > 40 else "[green]OK[/]",
    )
    table.add_row(
        "Motion (PIR)",
        "[magenta]DETECTED[/]" if mot else "[dim]CLEAR[/]",
        "[red]ALERT[/]"        if mot else "[dim]IDLE[/]",
    )
    table.add_row(
        "Comfort Level",
        f"[bold]{com}[/]",
        "",
    )

    subtitle = Text(f"Step #{data['step']}  |  {data['timestamp'][:19]}  |  Logging to CSV + JSON")
    return Panel(table, title="[bold cyan]EnviroSense Pro[/] — Live Sensor Feed",
                 subtitle=str(subtitle), border_style="cyan")


console.print("[bold cyan]EnviroSense Pro[/] starting...", justify="center")
console.print("[dim]Press Ctrl+C to stop. Data is being saved to /data/[/]\n", justify="center")

with Live(console=console, refresh_per_second=1, screen=False) as live:
    while True:
        data = simulator.read()
        logger.log(data)
        live.update(build_panel(data))
        time.sleep(2.0)
