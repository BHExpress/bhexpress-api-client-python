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

"""Base class of the BHE tests."""

from datetime import UTC, datetime, timedelta
from os import getenv
from typing import ClassVar

from bhexpress.api_client import ApiError
from bhexpress.api_client.bhe.boletas import Boleta
from tests.bhe.abstract_api import AbstractApi


class AbstractBhe(AbstractApi):

    """
    Abstract class to test the BHE services.

    Creates the client of electronic fee receipts and lists the issued
    BHEs.
    """

    client: ClassVar[Boleta]

    @classmethod
    def setUpClass(cls) -> None:
        """Create the BHE client."""
        super().setUpClass()
        cls.client = Boleta()

    def _listar(self) -> list[dict[str, object]]:
        """
        List the BHEs issued in a date range.

        The start date is taken from the TEST_FECHA_DESDE environment
        variable (format YYYY-MM-DD). If it is not set, the current date
        minus 30 days is used. The end date is the current one.

        :return: BHEs issued in the date range.
        """
        # Local date and time, with its time zone
        ahora = datetime.now(UTC).astimezone()
        fecha_desde = getenv(
            'TEST_FECHA_DESDE',
            (ahora - timedelta(days=30)).strftime('%Y-%m-%d'),
        )
        # Possible filters: periodo (YYYYMM), fecha_desde and fecha_hasta
        # (YYYY-MM-DD).
        filtros = {
            'fecha_desde': fecha_desde,
            'fecha_hasta': ahora.strftime('%Y-%m-%d'),
        }
        try:
            boletas = self.client.listar(filtros)
        except ApiError as e:
            self.fail(f'ApiError: {e}')
        return self._resultados(boletas)
