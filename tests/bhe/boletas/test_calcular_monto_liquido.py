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

"""Tests of calculating a net amount."""

from datetime import UTC, datetime

from bhexpress.api_client import ApiError
from tests.bhe.boletas.abstract_bhe import AbstractBhe


class TestCalcularMontoLiquido(AbstractBhe):

    """Test class to calculate a net amount."""

    def test_calcular_monto_liquido(self) -> None:
        """
        Test the calculation of the net amount.

        It is calculated from a gross amount in a specific period.
        """
        # Gross amount to convert.
        monto_bruto = 100000
        # Test with the first month of the year, format "YYYYMM".
        periodo = f'{datetime.now(UTC).astimezone().year}01'
        try:
            monto_liquido = self.client.monto_liquido(monto_bruto, periodo)
        except ApiError as e:
            self.fail(f'ApiError: {e}')

        self.assertTrue(monto_liquido)

        if self.verbose:
            print(
                '\ntest_calcular_monto_liquido(): monto', monto_liquido, '\n',
            )
