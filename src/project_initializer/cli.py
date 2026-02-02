"""CLI entry point for project initializer."""

import click


@click.command()
@click.argument("requirement", type=str, required=False)
@click.option("--interactive", "-i", is_flag=True, help="Interactive mode")
@click.option("--output", "-o", default="./output", help="Output directory")
def main(requirement: str | None, interactive: bool, output: str) -> None:
    """Initialize a new project based on natural language requirements."""
    click.echo("🚀 Project Initializer v0.1.0")

    if interactive:
        requirement = click.prompt("Describe your project")

    if not requirement:
        click.echo("Error: Please provide a project requirement")
        return

    click.echo(f"Requirement: {requirement}")
    click.echo(f"Output: {output}")

    # TODO: Implement main workflow
    click.echo("⚠️  Implementation in progress...")


if __name__ == "__main__":
    main()
