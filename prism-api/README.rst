prism-api
=========

*prism-api is a tool that fetches data from a tag history based API.*


Installation
------------

Create a virtual environment

.. code:: bash

   python -m venv venv

Activate the virtual environment

.. code:: bash

   source venv/bin/activate

Install the Python package using ``pip`` with the ``pyproject.toml`` file in the current
working directory:

.. code:: bash

   python -m pip install .


Usage
-----

Command Line Interface (CLI)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~
The Python package has a command line interface with a help menu that shows how to use
the package from the command line:

.. code:: bash

   prism-api --help

You can also run the command line interface with:

.. code:: bash

   python -m prism_api --help

Library
~~~~~~~
The Python package can be used as a library:

.. code:: python

   >>> from prism_api import prism_api
   >>> import pandas as pd
   >>>
   >>> # Set up the PRISM tag elements
   >>> prism_tag_elements = [
   ... PrismTagElement("m2999", "traceevents", "pm1 trace data", "pm1 argon flow"),
   ... PrismTagElement("m2999", "traceevents", "pm1 trace data", "pm1 process recipe"),
   ... PrismTagElement("m2999", "statusvariables", "", "cm1 current lot id")]
   >>>
   >>> # Set the parameters
   >>> start_date_str = "2025-04-07 10:00:00"
   >>> end_date_str = "2025-04-07 10:05:00"
   >>> start_date_dt = datetime.fromisoformat(start_date_str)
   >>> end_date_dt = datetime.fromisoformat(end_date_str)
   >>> time_difference_td = end_date_dt - start_date_dt
   >>> num_seconds = time_difference_td.total_seconds()
   >>> num_minutes = int(num_seconds / 60)
   >>> data_size = num_minutes
   >>>
   >>> # Create a PrismApi and get data
   >>> prism_api = PrismApi()
   >>> result = prism_api.get_data(prism_tag_elements, start_date_dt, end_date_dt, data_size)
   >>>
   >>> # Print data from result
   >>> data = result.data_dict
   >>> df = pd.DataFrame(data["data"])
   >>>
   >>> print(data["data"])
    [{'t_stamp': '2025-04-07 10:00:00.0', 'cm1 current lot id': '34374920_0', 'pm1 argon flow': -0.204788, 'pm1 process recipe': 'PM3_50Al_Mask'}, {'t_stamp': '2025-04-07 10:01:00.0', 'cm1 current lot id': '34374920_0', 'pm1 argon flow': -0.204788, 'pm1 process recipe': 'PM3_50Al_Mask'}, {'t_stamp': '2025-04-07 10:02:00.0', 'cm1 current lot id': '34374920_0', 'pm1 argon flow': -0.204788, 'pm1 process recipe': 'PM3_50Al_Mask'}, {'t_stamp': '2025-04-07 10:03:00.0', 'cm1 current lot id': '34374920_0', 'pm1 argon flow': -0.204788, 'pm1 process recipe': 'PM3_50Al_Mask'}, {'t_stamp': '2025-04-07 10:04:00.0', 'cm1 current lot id': '34374920_0', 'pm1 argon flow': -0.204788, 'pm1 process recipe': 'PM3_50Al_Mask'}]
   >>>
   >>> print(df)
                    t_stamp cm1 current lot id  pm1 argon flow pm1 process recipe
   0  2025-04-07 10:00:00.0         34374920_0       -0.204788      PM3_50Al_Mask
   1  2025-04-07 10:01:00.0         34374920_0       -0.204788      PM3_50Al_Mask
   2  2025-04-07 10:02:00.0         34374920_0       -0.204788      PM3_50Al_Mask
   3  2025-04-07 10:03:00.0         34374920_0       -0.204788      PM3_50Al_Mask
   4  2025-04-07 10:04:00.0         34374920_0       -0.204788      PM3_50Al_Mask
   >>>
   >>> print(result.url)
   https://prism_example.com/system/webdev/api/core/tag_history?tags=%5Bdefault%5Dsecsgem%2Fm2999%2Ftraceevents%2Fpm1+trace+data%2Fvariables%2Fpm1+argon+flow%2C%5Bdefault%5Dsecsgem%2Fm2999%2Ftraceevents%2Fpm1+trace+data%2Fvariables%2Fpm1+process+recipe%2C%5Bdefault%5Dsecsgem%2Fm2999%2Fstatusvariables%2Fcm1+current+lot+id&startDate=2025-04-07+10%3A00%3A00&endDate=2025-04-07+10%3A05%3A00&returnSize=5


Authors
-------

Development Lead
~~~~~~~~~~~~~~~~
* Jeremiah Lant, jeremiahlant@gmail.com

Contributors
~~~~~~~~~~~~
*
