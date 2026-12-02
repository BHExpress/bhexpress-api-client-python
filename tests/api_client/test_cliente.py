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

"""
Tests of the HTTP client without connection to the API.

The requests are simulated, so these tests need neither a real token nor
network access.
"""

import io
import os
from unittest import TestCase, mock

import requests

from bhexpress.api_client import ApiError, ApiException
from bhexpress.api_client.bhe.boletas import Boleta

# Fake environment variables that the client needs.
_ENTORNO = {
    'BHEXPRESS_API_TOKEN': 'token-de-prueba',
    'BHEXPRESS_EMISOR_RUT': '11111111-1',
    'BHEXPRESS_API_URL': 'https://bhexpress.example',
}


def _respuesta(status_code: int, contenido: bytes) -> requests.Response:
    """
    Create a simulated HTTP response.

    :param int status_code: HTTP status code.
    :param bytes contenido: Body of the response.
    :return: HTTP response.
    """
    respuesta = requests.Response()
    respuesta.status_code = status_code
    respuesta.raw = io.BytesIO(contenido)
    return respuesta


class TestCliente(TestCase):

    """Tests of the requests and responses of the API client."""

    def setUp(self) -> None:
        """Set the fake environment variables of the client."""
        self.enterContext(mock.patch.dict(os.environ, _ENTORNO))

    def test_listar_envia_filtros(self) -> None:
        """The filters to list BHEs are sent in the URL of the request."""
        respuesta = _respuesta(200, b'{"results": []}')
        with mock.patch.object(
            requests, 'request', return_value=respuesta,
        ) as request:
            Boleta().listar(
                {'fecha_desde': '2025-01-01', 'fecha_hasta': '2025-01-31'},
            )

        url = request.call_args.args[1]
        self.assertEqual(
            url,
            'https://bhexpress.example/api/v1/bhe/boletas'
            '?fecha_desde=2025-01-01&fecha_hasta=2025-01-31',
        )

    def test_respuesta_no_es_objeto_json(self) -> None:
        """A response that is not a JSON object raises ApiError."""
        for contenido in (b'[1, 2]', b'<html></html>'):
            with (
                self.subTest(contenido=contenido),
                mock.patch.object(
                    requests,
                    'request',
                    return_value=_respuesta(200, contenido),
                ),
                self.assertRaises(ApiError),
            ):
                Boleta().listar()

    def test_error_http_con_mensaje_de_la_api(self) -> None:
        """
        An HTTP error raises ApiError with the message sent by the API.

        The message can come in the ``message`` key or in ``detail`` (the
        one the API uses in errors like 404).
        """
        for llave in ('message', 'detail'):
            contenido = f'{{"{llave}": "BHE no encontrada."}}'.encode()
            with (
                self.subTest(llave=llave),
                mock.patch.object(
                    requests,
                    'request',
                    return_value=_respuesta(404, contenido),
                ),
                self.assertRaises(ApiError) as contexto,
            ):
                Boleta().detalle(123)

            self.assertEqual(
                str(contexto.exception),
                '[BHExpress] Error HTTP: BHE no encontrada.',
            )

    def test_api_exception_es_api_error(self) -> None:
        """ApiException is still available as a name of ApiError."""
        self.assertIs(ApiException, ApiError)
