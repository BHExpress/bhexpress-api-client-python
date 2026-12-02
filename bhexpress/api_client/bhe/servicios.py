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

"""Wrapper for the provided services resources of the API."""

from collections.abc import Mapping

from .. import ApiBase


class Servicios(ApiBase):

    """
    List provided services and get their detail.

    The services are the ones registered in the BHExpress account.

    :param str api_token: Authentication token of the user. If not given,
        it is taken from the BHEXPRESS_API_TOKEN environment variable.
    :param str api_url: Base URL of the API. If not given, it is taken from
        the BHEXPRESS_API_URL environment variable, or the default URL is
        used.
    :param str api_version: Version of the API. If not given, the default
        version is used.
    :param bool api_raise_for_status: Whether to raise an exception
        automatically for HTTP error responses. Default is True.
    """

    def servicios(self) -> dict[str, object]:
        """
        Get the paginated list of every provided service.

        :return: JSON response with the list of provided services.
        :rtype: dict
        """
        return self._json(self.client.get('/bhe/servicios'))

    def detalle_servicio(
        self,
        codigo: int | str,
        filtros: Mapping[str, object] | None = None,
    ) -> dict[str, object]:
        """
        Get the detail of a specific service.

        The service is looked up by its code and other filters.

        :param str codigo: Code of the service.
        :param dict filtros: Additional filters (optional).
        :return: JSON response with the detail of the service.
        :rtype: dict
        """
        url = f'/bhe/servicios/{codigo}{self._query(filtros)}'
        return self._json(self.client.get(url))
