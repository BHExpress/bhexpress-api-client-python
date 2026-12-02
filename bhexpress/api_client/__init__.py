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
BHExpress API client.

Includes the HTTP client (:class:`ApiClient`), the API exception
(:class:`ApiError`, also available as :data:`ApiException`) and the base
class of the wrappers (:class:`ApiBase`).
"""

import json
from collections.abc import Mapping, Sequence
from http import HTTPStatus
from os import getenv
from typing import TypeGuard
from urllib.parse import urlencode, urljoin

import requests


class ApiClient:

    """
    Client to interact with the BHExpress API.

    :param str token: Authentication token of the user. If not given, it is
        taken from the BHEXPRESS_API_TOKEN environment variable.
    :param str url: Base URL of the API. If not given, it is taken from the
        BHEXPRESS_API_URL environment variable, or the default URL is used.
    :param str version: Version of the API. If not given, the default
        version is used.
    :param bool raise_for_status: Whether to raise an exception
        automatically for HTTP error responses. Default is True.
    """

    __DEFAULT_URL = 'https://app.bhexpress.cl'
    __DEFAULT_VERSION = 'v1'

    def __init__(
        self,
        token: str | None = None,
        url: str | None = None,
        version: str | None = None,
        raise_for_status: bool = True,
    ) -> None:
        """
        Initialize the BHExpress API client.

        :param str token: Authentication token of the user.
        :param str url: Base URL of the API.
        :param str version: Version of the API.
        :param bool raise_for_status: Whether to raise an exception
            automatically for HTTP error responses.
        """
        self.token = self.__validate_token(token)
        self.url = self.__validate_url(url)
        self.rut = self.__validate_rut()
        self.headers = self.__generate_headers()
        self.version = version or self.__DEFAULT_VERSION
        self.raise_for_status = raise_for_status

    def __validate_token(self, token: str | None) -> str:
        """
        Validate and return the authentication token.

        :param str token: Authentication token to validate.
        :return: Validated token.
        :rtype: str
        :raises ApiError: If the token is missing.
        """
        token = token or getenv('BHEXPRESS_API_TOKEN')
        if not token:
            msg = (
                'Se debe configurar la variable de entorno: '
                'BHEXPRESS_API_TOKEN.'
            )
            raise ApiError(msg)
        return token.strip()

    def __validate_url(self, url: str | None) -> str:
        """
        Validate and return the base URL of the API.

        :param str url: URL to validate.
        :return: Validated URL.
        :rtype: str
        """
        if url:
            return url.strip()
        return getenv('BHEXPRESS_API_URL', self.__DEFAULT_URL).strip()

    def __validate_rut(self) -> str:
        """
        Validate and return the RUT of the BHE issuer to use.

        The RUT is taken from the BHEXPRESS_EMISOR_RUT environment variable.

        :return: Validated RUT.
        :rtype: str
        :raises ApiError: If the RUT is missing.
        """
        rut = getenv('BHEXPRESS_EMISOR_RUT', '')
        if not rut:
            msg = (
                'Se debe configurar la variable de entorno: '
                'BHEXPRESS_EMISOR_RUT.'
            )
            raise ApiError(msg)
        return rut.strip()

    def __generate_headers(self) -> dict[str, str]:
        """
        Generate and return the default headers of the requests.

        :return: Default headers.
        :rtype: dict
        """
        return {
            'User-Agent': 'BHExpress: Cliente de API en Python.',
            'Accept': 'application/json',
            'Content-Type': 'application/json',
            'Authorization': f'Token {self.token}',
            'X-Bhexpress-Emisor': self.rut,
        }

    def get(
        self,
        resource: str,
        headers: Mapping[str, str] | None = None,
    ) -> requests.Response:
        """
        Make a GET request to the API.

        :param str resource: API resource to request.
        :param dict headers: Additional headers of the request.
        :return: Response of the request.
        :rtype: requests.Response
        """
        return self.__request('GET', resource, headers=headers)

    def delete(
        self,
        resource: str,
        headers: Mapping[str, str] | None = None,
    ) -> requests.Response:
        """
        Make a DELETE request to the API.

        :param str resource: API resource to request.
        :param dict headers: Additional headers of the request.
        :return: Response of the request.
        :rtype: requests.Response
        """
        return self.__request('DELETE', resource, headers=headers)

    def post(
        self,
        resource: str,
        data: Mapping[str, object] | Sequence[object] | str | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> requests.Response:
        """
        Make a POST request to the API.

        :param str resource: API resource to request.
        :param dict data: Data to send in the request.
        :param dict headers: Additional headers of the request.
        :return: Response of the request.
        :rtype: requests.Response
        """
        return self.__request('POST', resource, data=data, headers=headers)

    def put(
        self,
        resource: str,
        data: Mapping[str, object] | Sequence[object] | str | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> requests.Response:
        """
        Make a PUT request to the API.

        :param str resource: API resource to request.
        :param dict data: Data to send in the request.
        :param dict headers: Additional headers of the request.
        :return: Response of the request.
        :rtype: requests.Response
        """
        return self.__request('PUT', resource, data=data, headers=headers)

    def __request(
        self,
        method: str,
        resource: str,
        data: Mapping[str, object] | Sequence[object] | str | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> requests.Response:
        """
        Make an HTTP request to the API.

        :param str method: HTTP method to use.
        :param str resource: API resource to request.
        :param dict data: Data to send in the request (optional). If it is
            not a string, it is sent encoded as JSON.
        :param dict headers: Additional headers of the request (optional).
        :return: Response of the request.
        :rtype: requests.Response
        :raises ApiError: If there is a connection, timeout or request
            error, or an HTTP error response.
        """
        api_path = f'/api/{self.version}{resource}'
        full_url = urljoin(self.url + '/', api_path.lstrip('/'))
        request_headers = {**self.headers, **(headers or {})}
        body: str | None
        if isinstance(data, str):
            body = data
        elif data:
            body = json.dumps(data)
        else:
            body = None
        try:
            response = requests.request(
                method,
                full_url,
                data=body,
                headers=request_headers,
            )
        except requests.exceptions.ConnectionError as error:
            msg = f'Error de conexión: {error}'
            raise ApiError(msg) from error
        except requests.exceptions.Timeout as error:
            msg = f'Error de timeout: {error}'
            raise ApiError(msg) from error
        except requests.exceptions.RequestException as error:
            msg = f'Error en la solicitud: {error}'
            raise ApiError(msg) from error
        return self.__check_and_return_response(response)

    def __check_and_return_response(
        self,
        response: requests.Response,
    ) -> requests.Response:
        """
        Check the response of the HTTP request and handle the errors.

        :param requests.Response response: Response object of requests.
        :return: Validated response.
        :rtype: requests.Response
        :raises ApiError: If the response is an HTTP error.
        """
        if response.status_code != HTTPStatus.OK and self.raise_for_status:
            try:
                response.raise_for_status()
            except requests.exceptions.HTTPError as error:
                msg = f'Error HTTP: {_error_message(response)}'
                raise ApiError(msg) from error
        return response


def _is_json_object(value: object) -> TypeGuard[dict[str, object]]:
    """
    Check whether the value is a dictionary (a JSON object).

    Unlike ``isinstance(value, dict)``, it tells the type checkers that the
    keys are strings, as in a JSON object.

    :param object value: Value to check.
    :return: Whether the value is a dictionary.
    :rtype: bool
    """
    return isinstance(value, dict)


def _error_message(response: requests.Response) -> object:
    """
    Get the error message of an HTTP error response.

    The message is looked up in the ``message``, ``exception`` and
    ``detail`` keys (the API uses the last one for errors like 404), in that
    order.

    :param requests.Response response: HTTP error response.
    :return: Error message of the API, or a description of the problem if
        the response does not include one.
    """
    try:
        body: object = response.json()
    except json.JSONDecodeError:
        return f'Error al decodificar los datos en JSON: {response.text}'
    if not _is_json_object(body):
        return 'Error desconocido.'
    return (
        body.get('message', '')
        or body.get('exception', '')
        or body.get('detail', '')
        or 'Error desconocido.'
    )


class ApiError(Exception):

    """
    Custom exception for errors in the API client.

    :param str message: Error message.
    :param int code: Error code (optional).
    :param dict params: Additional parameters of the error (optional).
    """

    def __init__(
        self,
        message: str,
        code: int | None = None,
        params: Mapping[str, object] | None = None,
    ) -> None:
        """
        Initialize the exception with its message, code and parameters.

        :param str message: Error message.
        :param int code: Error code (optional).
        :param dict params: Additional parameters of the error (optional).
        """
        self.message = message
        self.code = code
        self.params = params
        super().__init__(message)

    def __str__(self) -> str:
        """
        Return a string representation of the error.

        The representation gives a clear context of the problem: it includes
        the "[BHExpress]" prefix, followed by the error code if present, and
        the error message.

        If an error code is given, the format is:
        "[BHExpress] Error {code}: {message}"

        If no error code is given, the format is:
        "[BHExpress] {message}"

        :return: A string that represents the error in a clear and concise
            way.
        """
        if self.code is not None:
            return f'[BHExpress] Error {self.code}: {self.message}'
        return f'[BHExpress] {self.message}'


ApiException = ApiError
"""Previous name of :class:`ApiError`, kept for compatibility."""


class ApiBase:

    """
    Base class for the classes that consume the API (wrappers).

    :param str api_token: Authentication token of the API. If not given, it
        is taken from the BHEXPRESS_API_TOKEN environment variable.
    :param str api_url: Base URL of the API. If not given, it is taken from
        the BHEXPRESS_API_URL environment variable, or the default URL is
        used.
    :param str api_version: Version of the API. If not given, the default
        version is used.
    :param bool api_raise_for_status: Whether to raise an exception
        automatically for HTTP error responses. Default is True.
    """

    def __init__(
        self,
        api_token: str | None = None,
        api_url: str | None = None,
        api_version: str | None = None,
        api_raise_for_status: bool = True,
    ) -> None:
        """
        Initialize the API client used by the wrappers.

        :param str api_token: Authentication token of the API.
        :param str api_url: Base URL of the API.
        :param str api_version: Version of the API.
        :param bool api_raise_for_status: Whether to raise an exception
            automatically for HTTP error responses.
        """
        self.client = ApiClient(
            api_token,
            api_url,
            api_version,
            api_raise_for_status,
        )

    @staticmethod
    def _query(filtros: Mapping[str, object] | None) -> str:
        """
        Encode the filters as URL parameters (query string).

        :param dict filtros: Filters to encode, or None.
        :return: Encoded parameters, preceded by '?', or '' if there are no
            filters.
        :rtype: str
        """
        if not filtros:
            return ''
        return f'?{urlencode(filtros)}'

    @staticmethod
    def _json(response: requests.Response) -> dict[str, object]:
        """
        Return the JSON object of the API response.

        :param requests.Response response: API response.
        :return: JSON object of the response.
        :rtype: dict
        :raises ApiError: If the response is not JSON or not a JSON object.
        """
        try:
            body: object = response.json()
        except json.JSONDecodeError as error:
            msg = (
                'La respuesta de la API no es JSON válido '
                f'(HTTP {response.status_code}).'
            )
            raise ApiError(msg) from error
        if not _is_json_object(body):
            msg = (
                'La respuesta de la API no es un objeto JSON '
                f'(HTTP {response.status_code}).'
            )
            raise ApiError(msg)
        return body
