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

"""Tests of sending a BHE by email."""

from os import getenv

from bhexpress.api_client import ApiError
from tests.bhe.boletas.abstract_bhe import AbstractBhe


class TestEnviarEmailBhe(AbstractBhe):

    """Test class to send a BHE to an email."""

    def test_enviar_email_bhe(self) -> None:
        """Test sending a BHE to a recipient by email."""
        # Email of the recipient. It must be set as an environment variable.
        email_destinatario = getenv(
            'TEST_CORREO', 'correo@example.com',
        ).strip()
        lista_bhes = self._listar()
        # If the list is empty, the test is not run.
        if not lista_bhes:
            print('test_enviar_email_bhe(): No se probó funcionalidad.')
            return
        numero_bhe = self._identificador(lista_bhes[0], 'numero')

        try:
            email = self.client.email(numero_bhe, email_destinatario)
        except ApiError as e:
            self.fail(f'ApiError: {e}')

        self.assertTrue(email)

        if self.verbose:
            print('\ntest_enviar_email_bhe(): email', email, '\n')
