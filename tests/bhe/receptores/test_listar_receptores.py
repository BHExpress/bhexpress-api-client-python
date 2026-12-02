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

"""Tests of listing recipients."""

from typing import ClassVar

from bhexpress.api_client import ApiError
from bhexpress.api_client.bhe.receptores import Receptores
from tests.bhe.abstract_api import AbstractApi


class TestListarReceptores(AbstractApi):

    """Test class to list the recipients the user interacted with."""

    client: ClassVar[Receptores]

    @classmethod
    def setUpClass(cls) -> None:
        """Create the recipients client."""
        super().setUpClass()
        cls.client = Receptores()

    def test_listar_receptores(self) -> None:
        """Test the resource to list the recipients of issued BHEs."""
        try:
            receptores = self.client.receptores()
        except ApiError as e:
            self.fail(f'ApiError: {e}')

        resultados = self._resultados(receptores)

        if self.verbose:
            print('test_listar_receptores(): receptores', resultados)
