Installation and upgrade
========================

.. important::
  The library requires Python 3.11 or later.

Install using a virtual environment and PIP with:

.. code:: shell

    python3 -m venv venv
    source venv/bin/activate
    pip install bhexpress

Upgrade using PIP with:

.. code:: shell

    pip install bhexpress --upgrade

Changes in version 3.0.0
------------------------

Version 3.0.0 is not compatible with code written for version 2:

- It requires Python 3.11 or later.
- The camelCase methods and parameters are now snake_case:

  ============================================  ============================================
  Version 2                                     Version 3
  ============================================  ============================================
  ``Boleta.montoLiquido()``                     ``Boleta.monto_liquido()``
  ``Boleta.montoBruto()``                       ``Boleta.monto_bruto()``
  ``Boleta.detalle(numeroBhe=...)``             ``Boleta.detalle(numero_bhe=...)``
  ``Receptores.detalleReceptor()``              ``Receptores.detalle_receptor()``
  ``Servicios.detalleServicio()``               ``Servicios.detalle_servicio()``
  ============================================  ============================================

- The exception is named ``ApiError``. ``ApiException`` is still available as
  another name of the same class, so ``except ApiException`` still works.
- If the API response is not a JSON object, the methods that return a
  ``dict`` raise ``ApiError`` (before, the ``requests`` error was raised).
- ``Boleta.listar()`` sends the given filters (before, it ignored them).
- HTTP errors show the message the API sends in ``detail`` (before, "Error
  desconocido." was shown).
- The default API URL is ``https://app.bhexpress.cl``.
- ``Boleta``, ``Receptores`` and ``Servicios`` accept ``api_token``,
  ``api_url``, ``api_version`` and ``api_raise_for_status``, as their
  documentation says.
