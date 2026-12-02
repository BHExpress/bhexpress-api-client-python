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

"""Tests of downloading the PDF of a BHE."""

from os import getenv
from pathlib import Path

from bhexpress.api_client import ApiError
from tests.bhe.boletas.abstract_bhe import AbstractBhe


class TestDescargarPdfBhe(AbstractBhe):

    """Test class to download the PDF of an issued BHE."""

    def test_descargar_pdf_bhe(self) -> None:
        """Test the download of the PDF of an issued BHE."""
        # RUT of the issuer, needed for the name of the PDF file.
        emisor_rut = getenv('BHEXPRESS_EMISOR_RUT', '').strip()
        lista_bhes = self._listar()
        # If the list is empty, the test is not run.
        if not lista_bhes:
            print('test_descargar_pdf_bhe(): No se probó funcionalidad.')
            return
        numero_bhe = self._identificador(lista_bhes[0], 'numero')

        try:
            pdf = self.client.pdf(numero_bhe)
        except ApiError as e:
            self.fail(f'ApiError: {e}')

        self.assertTrue(pdf.startswith(b'%PDF'))

        # Destination folder: tests/archivos/bhe_emitidas_pdf
        output_dir = (
            Path(__file__).resolve().parents[2]
            / 'archivos'
            / 'bhe_emitidas_pdf'
        )
        output_dir.mkdir(parents=True, exist_ok=True)

        # Name of the file, with the following format:
        # BHEXPRESS_BHE_EMITIDA_12345678-9_bhe_123.pdf
        filename = (
            output_dir
            / f'BHEXPRESS_BHE_EMITIDA_{emisor_rut}_bhe_{numero_bhe}.pdf'
        )
        filename.write_bytes(pdf)

        if self.verbose:
            print('\ntest_descargar_pdf_bhe(): filename', filename, '\n')
