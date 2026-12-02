Example
=======

To use the BHExpress API client, you must set the API token and the RUT of the issuer as environment variables.

.. seealso::
    For more information about this step, see the Setup guide.

The following is a basic example of how to issue a BHE using the API client.

.. code-block:: python

    # Imports of the BHExpress API client
    from datetime import datetime
    from bhexpress.api_client import ApiError
    from bhexpress.api_client.bhe.boletas import Boleta

    # Client instance.
    client = Boleta()
    # RUT of the issuer.
    rut_emisor = "12345678-9"
    # Issue date of the BHE.
    fecha_emision = datetime.now().strftime('%Y-%m-%d')

    # Data of the BHE to issue.
    datos = {
        'Encabezado': {
            'IdDoc': {
                'FchEmis': fecha_emision,
                'TipoRetencion': 1
            },
            'Emisor': {
                'RUTEmisor': rut_emisor
            },
            'Receptor': {
                'RUTRecep': '66666666-6',
                'RznSocRecep': 'Receptor generico',
                'DirRecep': 'Santa Cruz',
                'CmnaRecep': 'Santa Cruz'
            }
        },
        'Detalle': [
            {
                'CdgItem': 0,
                'NmbItem': 'Se agrega código y cantidad al item (se indica precio unitario)',
                'QtyItem': 1,
                'PrcItem': 1000
            },
            {
                'NmbItem': 'Se agrega cantidad al item (se indica precio unitario)',
                'QtyItem': 2,
                'PrcItem': 2500
            },
            {
                'CdgItem': 2,
                'NmbItem': 'Caso más completo, con código, cantidad, precio y descuento porcentual',
                'QtyItem': 2,
                'PrcItem': 700,
                'DescuentoPct': 10
            },
            {
                'CdgItem': 3,
                'NmbItem': 'Caso más completo, con código, cantidad, precio y descuento fijo',
                'QtyItem': 2,
                'PrcItem': 700,
                'DescuentoMonto': 600
            }
        ]
    }

    # Response of the HTTP request (POST) that issues the BHE.
    try:
        response = client.emitir(datos)
    except ApiError as error:
        print(error)
    else:
        # Show the result.
        print("Issued BHE:", response)

.. seealso::
    To learn more about the possible parameters and how to consume the API, see the `BHExpress documentation <https://www.bhexpress.cl/docs/api>`_.
