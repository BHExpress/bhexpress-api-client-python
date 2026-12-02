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

"""Wrapper for the BHE recipient resources of the API."""

from .. import ApiBase


class Receptores(ApiBase):

    """
    List recipients and get their detail.

    The recipients are those the user already interacted with when issuing
    BHEs.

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

    def receptores(self) -> dict[str, object]:
        """
        Get the list of recipients.

        Includes every recipient the user has ever interacted with when
        issuing BHEs.

        :return: JSON response with the list of recipients and their detail.
        :rtype: dict
        """
        return self._json(self.client.get('/bhe/receptores'))

    def detalle_receptor(
        self,
        rut: int | str | None = None,
        codigo: int | str | None = None,
    ) -> dict[str, object]:
        """
        Get the detail of a specific recipient.

        The recipient must be one the user already interacted with.

        :param int rut: RUT of the recipient to look up.
        :param int codigo: Code of the recipient. Used when there are more
            recipients registered with the same RUT (optional).
        :return: JSON response with the detail of the recipient.
        :rtype: dict
        """
        url = '/bhe/receptores'
        if rut is not None:
            url += f'/{rut}'
        if codigo is not None:
            url += f'/{codigo}'
        return self._json(self.client.get(url))
