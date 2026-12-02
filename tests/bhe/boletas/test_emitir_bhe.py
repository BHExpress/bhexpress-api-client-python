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

"""Tests of issuing a BHE."""

from datetime import UTC, datetime
from os import getenv

from bhexpress.api_client import ApiError
from tests.bhe.boletas.abstract_bhe import AbstractBhe


class TestEmitirBhe(AbstractBhe):

    """Test class to issue a BHE."""

    def test_emitir_bhe(self) -> None:
        """Test issuing a BHE to a generic recipient."""
        # RUT of the issuer, needed to issue the BHE.
        rut_emisor = getenv('BHEXPRESS_EMISOR_RUT', '').strip()
        # Issue date of the BHE (local date).
        fecha_emision = datetime.now(UTC).astimezone().strftime('%Y-%m-%d')
        # Data of the BHE to issue.
        datos = {
            'Encabezado': {
                'IdDoc': {
                    'FchEmis': fecha_emision,
                    'TipoRetencion': 1,
                },
                'Emisor': {
                    'RUTEmisor': rut_emisor,
                },
                'Receptor': {
                    'RUTRecep': '66666666-6',
                    'RznSocRecep': 'Receptor generico',
                    'DirRecep': 'Santa Cruz',
                    'CmnaRecep': 'Santa Cruz',
                },
            },
            'Detalle': [
                {
                    'CdgItem': 0,
                    'NmbItem': (
                        'Se agrega código y cantidad al item '
                        '(se indica precio unitario)'
                    ),
                    'QtyItem': 1,
                    'PrcItem': 1000,
                },
                {
                    'NmbItem': (
                        'Se agrega cantidad al item '
                        '(se indica precio unitario)'
                    ),
                    'QtyItem': 2,
                    'PrcItem': 2500,
                },
                {
                    'CdgItem': 2,
                    'NmbItem': (
                        'Caso más completo, con código, cantidad, precio y '
                        'descuento porcentual'
                    ),
                    'QtyItem': 2,
                    'PrcItem': 700,
                    'DescuentoPct': 10,
                },
                {
                    'CdgItem': 3,
                    'NmbItem': (
                        'Caso más completo, con código, cantidad, precio y '
                        'descuento fijo'
                    ),
                    'QtyItem': 2,
                    'PrcItem': 700,
                    'DescuentoMonto': 600,
                },
            ],
        }
        try:
            emitir = self.client.emitir(datos)
        except ApiError as e:
            self.fail(f'ApiError: {e}')

        self.assertTrue(emitir)

        if self.verbose:
            print('\ntest_emitir_bhe(): emitir', emitir, '\n')
