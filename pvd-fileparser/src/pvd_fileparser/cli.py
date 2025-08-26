"""Command line interface for pvd_fileparser

Notes
-----
Click is a great Python package for creating command line interfaces.

Please see `Click documentation <https://click.palletsprojects.com/en/stable/>`_.
"""
import click

import pvd_fileparser


@click.command()
@click.option("--verbose", is_flag=True, help="Print additional details.")
@click.version_option(pvd_fileparser.__version__)
def cli(verbose):
    """Command line interface for pvd-fileparser

    pvd-fileparser is a tool that analyzes and extracts data from Physical Vapor Deposition (PVD) machines.
    """
    click.echo(
        "This is the command line interface for "
        "pvd-fileparser"
    )
    click.echo("View help using option --help")
    click.echo("Check version using option --version")
    click.echo(
        "Add Click commands and groups to the command line interface at "
        "src/pvd_fileparser/cli.py"
    )
    click.echo("See Click documenation at https://click.palletsprojects.com/en/stable/")
    click.echo(
        "Add your code as your see fit to the module at "
        "src/pvd_fileparser/pvd_fileparser.py"
    )
    if verbose:
        click.secho("VERBOSE mode is on", fg="green")


if __name__ == "__main__":
    cli()
