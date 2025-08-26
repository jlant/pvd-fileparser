"""Top-level package for pvd_fileparser."""

__author__ = "Jeremiah Lant"
__email__ = "jeremiah.lant@samtec.com"
__version__ = "0.1.0"

from .analytics import (plot_deposition_rate_by_run,
                        plot_deposition_rate_vs_percent_remaining,
                        plot_deposition_rate_vs_time, plot_parameters_vs_time,
                        plot_percent_remaining_vs_time, plot_thickness_vs_time,
                        save_summary_stats_by_run)
from .parser import parse_dlg_file
from .utils import save_run_events
