#
# BHExpress: Python API Client.
# Copyright (C) BHExpress <https://www.bhexpress.cl>
#
# This program is free software: you can redistribute it and/or modify it
# under the terms of the GNU Lesser General Public License as published by
# the Free Software Foundation, either version 3 of the License, or (at your
# option) any later version.
#
# This program is distributed in the hope that it will be useful, but
# WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY
# or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public
# License for more details.
#
# You should have received a copy of the GNU Lesser General Public License
# along with this program. If not, see
# <https://www.gnu.org/licenses/lgpl.html>.
#

"""
Run the test cases of the library.

Usage: ``python tests/run.py [case]``, for example
``python tests/run.py bhe.boletas.test_listar_bhes``. Without a case, it
runs all the tests of the ``tests`` folder.
"""

import argparse
import sys
import unittest
from pathlib import Path

from dotenv import load_dotenv

# Add the repository to the Python path, so the bhexpress module is found
# without installing it
tests_dir = Path(__file__).resolve().parent
sys.path.insert(0, str(tests_dir.parent))

# Load the environment variables of the tests
test_env = tests_dir / 'test.env'
if test_env.exists():
    load_dotenv(test_env, override=True)

# Run a specific test case if one was given, or all of them
parser = argparse.ArgumentParser(
    description='Ejecución de los casos de prueba',
)
parser.add_argument(
    'test_case',
    nargs='?',
    default=None,
    help=(
        'Permite especificar un test a ejecutar '
        '(ej: "bhe.boletas.test_listar_bhes")'
    ),
)
args = parser.parse_args()

# Load the requested test or all the tests of the folder
loader = unittest.TestLoader()
suite = (
    loader.loadTestsFromName(args.test_case)
    if args.test_case
    else loader.discover(str(tests_dir))
)

# Run the tests. The exit code tells the result (0: all pass, 1: some
# fail), so that make and the CI fail when a test fails.
runner = unittest.TextTestRunner(failfast=True)
try:
    result = runner.run(suite)
except KeyboardInterrupt:
    # Interrupted with Ctrl+C: standard SIGINT code (128 + 2).
    sys.exit(130)
sys.exit(0 if result.wasSuccessful() else 1)
