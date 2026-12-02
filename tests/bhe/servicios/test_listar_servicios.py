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

"""Tests of listing provided services."""

from typing import ClassVar

from bhexpress.api_client import ApiError
from bhexpress.api_client.bhe.servicios import Servicios
from tests.bhe.abstract_api import AbstractApi


class TestListarServicios(AbstractApi):

    """Test class to list the services the user provides."""

    client: ClassVar[Servicios]

    @classmethod
    def setUpClass(cls) -> None:
        """Create the services client."""
        super().setUpClass()
        cls.client = Servicios()

    def test_listar_servicios(self) -> None:
        """Test the resource to list the services provided by the user."""
        try:
            servicios = self.client.servicios()
        except ApiError as e:
            self.fail(f'ApiError: {e}')

        resultados = self._resultados(servicios)

        if self.verbose:
            print('\ntest_listar_servicios(): servicios', resultados, '\n')
