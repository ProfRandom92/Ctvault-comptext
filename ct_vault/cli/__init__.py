"""Typer CLI for CT-Vault"""

import typer
from rich.console import Console
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

console = Console()

app = typer.Typer(help="CT-Vault V2 CLI")


@app.command()
def scan(path: str = typer.Option(".", help="Directory to scan")):
    """Scan directory and import files"""
    console.print(f"[cyan]Scanning[/cyan] {path}...")
    console.print("[green]✓[/green] Scan complete (Phase 1 stub)")


@app.command()
def list(limit: int = typer.Option(10, help="Number of files to show")):
    """List vault contents"""
    console.print("[cyan]Files in vault:[/cyan]")
    console.print(f"Showing up to {limit} files (Phase 1 stub)")


@app.command()
def watch(path: str = typer.Option(".", help="Directory to watch")):
    """Watch directory for changes"""
    console.print(f"[cyan]Watching[/cyan] {path}...")
    console.print("[yellow]Press Ctrl+C to stop[/yellow] (Phase 1 stub)")


@app.command()
def serve(
    host: str = typer.Option("0.0.0.0", help="Server host"),
    port: int = typer.Option(8000, help="Server port")
):
    """Start API + MCP server"""
    console.print(f"[cyan]Starting server[/cyan] on {host}:{port}...")
    
    try:
        import uvicorn
        from ct_vault.api.fastapi_app import app as fastapi_app
        
        uvicorn.run(fastapi_app, host=host, port=port)
    except ImportError:
        console.print("[red]Error:[/red] FastAPI not installed")
        raise typer.Exit(1)


@app.command()
def optimize(apply_id: str = typer.Option(None, help="Optimization ID to apply")):
    """Apply pending optimizations"""
    if apply_id:
        console.print(f"[cyan]Applying optimization[/cyan] {apply_id}...")
        console.print("[green]✓[/green] Applied (Phase 1 stub)")
    else:
        console.print("[cyan]Pending optimizations:[/cyan]")
        console.print("(None) (Phase 1 stub)")


@app.command()
def status():
    """Show CT-Vault status"""
    console.print("[cyan]CT-Vault V2 Status:[/cyan]")
    console.print("  Version: 0.1.0")
    console.print("  Status: [green]Operational[/green]")
    console.print("  CAS: [green]Ready[/green]")
    console.print("  Database: [green]Ready[/green]")
    console.print("  MCP: [green]Ready[/green]")


if __name__ == "__main__":
    app()
