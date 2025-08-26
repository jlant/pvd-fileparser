"""Command line interface for prism_api

Notes
-----
Click is a great Python package for creating command line interfaces.

Please see `Click documentation <https://click.palletsprojects.com/en/stable/>`_.
"""
import click

import prism_api


@click.command()
@click.option("--verbose", is_flag=True, help="Print additional details.")
@click.version_option(prism_api.__version__)
def cli(verbose):
    """Command line interface for prism-api

    prism-api is a tool that fetches data from a tag history based API.
    """
    click.echo(
        "This is the command line interface for "
        "prism-api"
    )
    click.echo("View help using option --help")
    click.echo("Check version using option --version")
    click.echo(
        "Add Click commands and groups to the command line interface at "
        "src/prism_api/cli.py"
    )
    click.echo("See Click documenation at https://click.palletsprojects.com/en/stable/")
    click.echo(
        "Add your code as your see fit to the module at "
        "src/prism_api/prism_api.py"
    )
    if verbose:
        click.secho("VERBOSE mode is on", fg="green")


if __name__ == "__main__":
    cli()
