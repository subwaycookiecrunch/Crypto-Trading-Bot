import sys
import questionary
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import print as rprint
from .client import BinanceClient
from .utils import logger

console = Console()

def print_header():
    console.print(Panel.fit(
        "[bold cyan]Binance Futures Testnet Trading Bot[/bold cyan]",
        subtitle="[dim]Powered by Python & Rich[/dim]"
    ))

def main():
    print_header()
    
    try:
        client = BinanceClient()
    except Exception:
        rprint("[bold red]Failed to initialize client. Please check your .env file and logs.[/bold red]")
        sys.exit(1)

    while True:
        action = questionary.select(
            "What would you like to do?",
            choices=[
                "Check Account Balance",
                "Check Symbol Price",
                "Place Order",
                "Exit"
            ]
        ).ask()

        if action == "Exit":
            rprint("[bold green]Goodbye![/bold green]")
            break

        elif action == "Check Account Balance":
            try:
                balance = client.get_account_balance("USDT")
                table = Table(title="Account Balance")
                table.add_column("Asset", style="cyan")
                table.add_column("Balance", style="green")
                table.add_row("USDT", f"{balance:.2f}")
                console.print(table)
            except Exception as e:
                rprint(f"[bold red]Error checking balance: {e}[/bold red]")

        elif action == "Check Symbol Price":
            symbol = questionary.text("Enter symbol (e.g., BTCUSDT):").ask()
            if symbol:
                try:
                    price = client.get_symbol_price(symbol.upper())
                    rprint(f"[bold yellow]{symbol.upper()} Price:[/bold yellow] {price}")
                except Exception as e:
                    rprint(f"[bold red]Error checking price: {e}[/bold red]")

        elif action == "Place Order":
            symbol = questionary.text("Enter symbol (e.g., BTCUSDT):").ask()
            side = questionary.select("Side:", choices=["BUY", "SELL"]).ask()
            order_type = questionary.select("Order Type:", choices=["MARKET", "LIMIT"]).ask()
            
            quantity_str = questionary.text("Quantity:").ask()
            try:
                quantity = float(quantity_str)
            except ValueError:
                rprint("[bold red]Invalid quantity![/bold red]")
                continue
            
            price = None
            if order_type == "LIMIT":
                price_str = questionary.text("Price:").ask()
                try:
                    price = float(price_str)
                except ValueError:
                    rprint("[bold red]Invalid price![/bold red]")
                    continue

            # Confirm
            confirm_msg = f"Place {side} {order_type} order for {quantity} {symbol}?"
            if price:
                confirm_msg += f" at {price}"
            
            if questionary.confirm(confirm_msg).ask():
                try:
                    order = client.place_order(symbol.upper(), side, order_type, quantity, price)
                    
                    # Display Order Summary
                    table = Table(title="Order Placed Successfully")
                    table.add_column("Field", style="cyan")
                    table.add_column("Value", style="magenta")
                    
                    table.add_row("Order ID", str(order.get('orderId')))
                    table.add_row("Symbol", order.get('symbol'))
                    table.add_row("Side", order.get('side'))
                    table.add_row("Type", order.get('type'))
                    table.add_row("Status", order.get('status'))
                    
                    console.print(table)
                    
                except Exception as e:
                    rprint(f"[bold red]Order Failed: {e}[/bold red]")
            else:
                rprint("[yellow]Order Cancelled.[/yellow]")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        rprint("\n[bold green]Goodbye![/bold green]")
        sys.exit(0)
