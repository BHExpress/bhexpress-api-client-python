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

"""Tests of listing issued BHEs."""

from tests.bhe.boletas.abstract_bhe import AbstractBhe


class TestListarBhes(AbstractBhe):

    """Test class to list issued BHEs."""

    def test_listar_bhes(self) -> None:
        """
        Test the resource to list issued BHEs.

        The BHEs are filtered using a date range.
        """
        lista_bhes = self._listar()

        if not lista_bhes:
            print('test_listar_bhes(): la lista de BHEs está vacía.')

        if self.verbose:
            print('\ntest_listar_bhes(): boletas', lista_bhes, '\n')
