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

"""Wrapper for the electronic fee receipt (BHE) resources of the API."""

from collections.abc import Mapping

from .. import ApiBase


class Boleta(ApiBase):

    """
    Manage issued BHEs and calculate amounts.

    Lists, gets the detail, issues, downloads the PDF, sends by email and
    cancels BHEs, and calculates gross and net amounts.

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

    def listar(
        self,
        filtros: Mapping[str, object] | None = None,
    ) -> dict[str, object]:
        """
        Get the paginated list of the issued BHEs.

        :param dict filtros: Search filters (optional), for example
            ``periodo`` (YYYYMM), ``fecha_desde`` and ``fecha_hasta``
            (YYYY-MM-DD).
        :return: JSON response with the list of issued BHEs.
        :rtype: dict
        :raises ApiError: If the filters are wrong, there is a connection
            error or the response is not a JSON object.
        """
        url = f'/bhe/boletas{self._query(filtros)}'
        return self._json(self.client.get(url))

    def detalle(self, numero_bhe: int | str) -> dict[str, object]:
        """
        Get the detail of an issued BHE.

        :param int numero_bhe: Number of the BHE to look up.
        :return: JSON response with the detail of the issued BHE.
        :rtype: dict
        """
        url = f'/bhe/boletas/{numero_bhe}'
        return self._json(self.client.get(url))

    def emitir(self, boleta: Mapping[str, object]) -> dict[str, object]:
        """
        Issue a new electronic fee receipt (BHE).

        :param dict boleta: Detailed information of the BHE to issue.
        :return: JSON response with the header and detail of the issued BHE.
        :rtype: dict
        """
        return self._json(self.client.post('/bhe/emitir', data=boleta))

    def pdf(self, numero_bhe: int | str) -> bytes:
        """
        Get the PDF of an issued BHE.

        :param int numero_bhe: Number of the BHE registered in BHExpress.
        :return: Content of the PDF of the BHE.
        :rtype: bytes
        """
        url = f'/bhe/pdf/{numero_bhe}'
        return self.client.get(url).content

    def email(self, numero_bhe: int | str, email: str) -> dict[str, object]:
        """
        Send a BHE by email.

        :param int numero_bhe: Number of the BHE registered in BHExpress.
        :param str email: Email of the recipient.
        :return: JSON response with the confirmation of the email sending.
        :rtype: dict
        """
        url = f'/bhe/email/{numero_bhe}'
        body = {
            'destinatario': {
                'email': email,
            },
        }
        return self._json(self.client.post(url, data=body))

    def anular(self, numero_bhe: int | str, causa: int) -> dict[str, object]:
        """
        Cancel a specific BHE.

        :param int numero_bhe: Number of the BHE registered in BHExpress.
        :param int causa: Reason for cancelling the BHE.
        :return: JSON response with the header of the cancelled BHE.
        :rtype: dict
        """
        url = f'/bhe/anular/{numero_bhe}'
        body = {
            'causa': causa,
        }
        return self._json(self.client.post(url, data=body))

    def monto_liquido(
        self,
        bruto: int,
        periodo: int | str,
    ) -> dict[str, object]:
        """
        Calculate the net amount from a gross amount.

        :param int bruto: Gross amount to convert.
        :param str periodo: Period to use. Format "YYYYMM".
        :return: JSON response with the calculated amounts, withholdings,
            rates and periods.
        :rtype: dict
        """
        url = f'/bhe/liquido/{bruto}/{periodo}'
        return self._json(self.client.get(url))

    def monto_bruto(
        self,
        liquido: int,
        periodo: int | str,
    ) -> dict[str, object]:
        """
        Calculate the gross amount from a net amount.

        :param int liquido: Net amount to convert.
        :param str periodo: Period to use. Format "YYYYMM".
        :return: JSON response with the calculated amounts, withholdings,
            rates and periods.
        :rtype: dict
        """
        url = f'/bhe/bruto/{liquido}/{periodo}'
        return self._json(self.client.get(url))
