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

"""Tests of getting the detail of a service."""

from typing import ClassVar

from bhexpress.api_client import ApiError
from bhexpress.api_client.bhe.servicios import Servicios
from tests.bhe.abstract_api import AbstractApi


class TestObtenerDetalleServicio(AbstractApi):

    """Test class to get the detail of a specific service."""

    client: ClassVar[Servicios]

    @classmethod
    def setUpClass(cls) -> None:
        """Create the services client."""
        super().setUpClass()
        cls.client = Servicios()

    def test_obtener_detalle_servicio(self) -> None:
        """Test getting the detail of a provided service."""
        # Search filters.
        filtros = {
            'montos_clp': 'bruto',
            'fecha': '2025-01-01',
        }
        try:
            servicios = self._resultados(self.client.servicios())
            # If the list is empty, the test is not run.
            if not servicios:
                print(
                    'test_obtener_detalle_servicio(): '
                    'No se probó funcionalidad.',
                )
                return
            # Code of one of the services.
            codigo = self._identificador(servicios[0], 'codigo')

            servicio = self.client.detalle_servicio(codigo, filtros)
        except ApiError as e:
            self.fail(f'ApiError: {e}')

        self.assertTrue(servicio)

        if self.verbose:
            print(
                '\ntest_obtener_detalle_servicio(): servicio', servicio, '\n',
            )
