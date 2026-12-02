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

"""Base class of the integration tests with the BHExpress API."""

from os import getenv
from typing import ClassVar, TypeGuard
from unittest import TestCase


def _es_lista(valor: object) -> TypeGuard[list[object]]:
    """Check whether the value is a list (a JSON array)."""
    return isinstance(valor, list)


def _es_objeto(valor: object) -> TypeGuard[dict[str, object]]:
    """Check whether the value is a dictionary (a JSON object)."""
    return isinstance(valor, dict)


class AbstractApi(TestCase):

    """
    Base class of the tests that consume the BHExpress API.

    Reads the TEST_VERBOSE environment variable and provides methods to
    check the API responses.
    """

    verbose: ClassVar[bool]

    @classmethod
    def setUpClass(cls) -> None:
        """Read whether the API responses must be shown."""
        super().setUpClass()
        cls.verbose = bool(int(getenv('TEST_VERBOSE', '0')))

    def _resultados(
        self,
        respuesta: dict[str, object],
    ) -> list[dict[str, object]]:
        """
        Return the results of a paginated API response.

        The test fails if the response does not have the ``results`` list of
        JSON objects.

        :param dict respuesta: Paginated API response.
        :return: Objects of the ``results`` list.
        """
        resultados = respuesta.get('results')
        if not _es_lista(resultados):
            self.fail(f"La respuesta no tiene la lista 'results': {respuesta}")
        objetos = [
            resultado for resultado in resultados if _es_objeto(resultado)
        ]
        if len(objetos) != len(resultados):
            self.fail(f"'results' no es una lista de objetos: {resultados}")
        return objetos

    def _identificador(
        self,
        objeto: dict[str, object],
        llave: str,
    ) -> int | str:
        """
        Return the identifier of an API object (number, RUT, code).

        The test fails if the value does not exist or is not a number or a
        string.

        :param dict objeto: API object.
        :param str llave: Key of the identifier in the object.
        :return: Value of the identifier.
        """
        valor = objeto.get(llave)
        if isinstance(valor, bool) or not isinstance(valor, int | str):
            self.fail(f'{llave!r} no es un identificador válido: {objeto}')
        return valor
