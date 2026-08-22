import click
from rich.console import Console
from autodoc.parser import CodeParser
from autodoc.generator import DocGenerator

console = Console()

@click.command()
@click.argument('filepath', type=click.Path(exists=True))
@click.option('--output', '-o', default='README.md', help='Output documentation file path.')
def main(filepath: str, output: str):
    """Auto-Doc Generator CLI tool."""
    console.print(f"[bold cyan]Scanning file:[/bold cyan] {filepath}...")
    
    parser = CodeParser()
    data = parser.parse_file(filepath)
    
    console.print("[bold yellow]Synthesizing documentation with AI...[/bold yellow]")
    generator = DocGenerator()
    readme_content = generator.generate_readme(data)
    
    with open(output, "w", encoding="utf-8") as f:
        f.write(readme_content)
        
    console.print(f"[bold green]Success![/bold green] Documentation successfully written to [underline]{output}[/underline]")

if __name__ == '__main__':
    main()
