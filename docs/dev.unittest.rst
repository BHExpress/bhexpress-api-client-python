Unit tests
==========

.. important::
  The tests read their environment variables from the ``tests/test.env``
  file. Copy ``tests/test.env_dist`` to ``tests/test.env`` and fill in the
  required variables.

The tests that use the API need at least the following environment
variables:

.. code:: shell

    BHEXPRESS_API_URL="https://app.bhexpress.cl"
    BHEXPRESS_API_TOKEN="your-token"
    BHEXPRESS_EMISOR_RUT="12345678-9"

Optionally, ``TEST_VERBOSE=1`` shows the API responses on screen, and
``TEST_FECHA_DESDE`` (format ``YYYY-MM-DD``) sets the start date used to
list BHEs (by default, the current date minus 30 days).

If ``BHEXPRESS_API_TOKEN`` or ``BHEXPRESS_EMISOR_RUT`` is not set (or is
empty), the tests that use the API are skipped, and so is any test whose
own variable is not set. The tests in ``tests/api_client`` do not connect
to the API: they simulate the responses, so they always run and do not
need ``test.env``.

Development environment
-----------------------

Python 3.11 or later is required. The following command creates the ``venv``
virtual environment with the package and the development tools (``dev``
group of ``pyproject.toml``):

.. code:: shell

    make install-dev

By default the environment is created with ``python3.15``. To use another
version, give it when creating the environment, for example
``make install-dev PYTHON=python3.11``. If a ``venv`` with a Python version
earlier than 3.11 already exists, remove it first with ``rm -rf venv``.

Code checks
-----------

The code is checked with Ruff, mypy and pyright in strict mode:

.. code:: shell

    make check

Running the tests
-----------------

To run the tests that only read from the API (the same ones the CI runs):

.. code:: shell

    make tests-readonly

To run all the tests:

.. code:: shell

    make tests

.. warning::

    Running all the tests issues and cancels real BHEs and sends emails.
    Use ``make tests-readonly`` to run only the tests that do not change
    data.

To run a specific test, give its module:

.. code:: shell

    venv/bin/python tests/run.py bhe.boletas.test_listar_bhes

For example, to run a test in another folder, such as ``servicios``:

.. code:: shell

    venv/bin/python tests/run.py bhe.servicios.test_listar_servicios
