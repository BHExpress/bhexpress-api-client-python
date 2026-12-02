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

"""Tests of getting the detail of a recipient."""

from typing import ClassVar

from bhexpress.api_client import ApiError
from bhexpress.api_client.bhe.receptores import Receptores
from tests.bhe.abstract_api import AbstractApi


class TestObtenerDetalleReceptor(AbstractApi):

    """Test class to get the detail of a recipient."""

    client: ClassVar[Receptores]

    @classmethod
    def setUpClass(cls) -> None:
        """Create the recipients client."""
        super().setUpClass()
        cls.client = Receptores()

    def test_obtener_detalle_receptor(self) -> None:
        """Test getting the detail of a recipient."""
        try:
            receptores = self._resultados(self.client.receptores())
            # If the list is empty, the test is not run.
            if not receptores:
                print(
                    'test_obtener_detalle_receptor(): '
                    'No se probó funcionalidad.',
                )
                return
            # RUT of one of the recipients.
            receptor_rut = self._identificador(receptores[0], 'rut')

            receptor = self.client.detalle_receptor(receptor_rut)
        except ApiError as e:
            self.fail(f'ApiError: {e}')

        self.assertTrue(receptor)

        if self.verbose:
            print('test_obtener_detalle_receptor(): receptor', receptor)
