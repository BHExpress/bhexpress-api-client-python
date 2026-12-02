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

"""Tests of cancelling a BHE."""

from bhexpress.api_client import ApiError
from tests.bhe.boletas.abstract_bhe import AbstractBhe


class TestAnularBhe(AbstractBhe):

    """Test class to cancel an already issued BHE."""

    def test_anular_bhe(self) -> None:
        """Test the resource to cancel a BHE."""
        lista_bhes = self._listar()
        # If the list is empty, the test is not run.
        if not lista_bhes:
            print('test_anular_bhe(): No se probó funcionalidad.')
            return
        numero_bhe = self._identificador(lista_bhes[0], 'numero')

        try:
            anular = self.client.anular(numero_bhe, 3)
        except ApiError as e:
            self.fail(f'ApiError: {e}')

        self.assertTrue(anular)

        if self.verbose:
            print('\ntest_anular_bhe(): anular', anular, '\n')
