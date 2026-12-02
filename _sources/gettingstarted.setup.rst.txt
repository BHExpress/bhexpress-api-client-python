Setup
=====

See the examples for more details. What is shown here is only a brief
overview.

The simplest and recommended way is to use an environment variable with the
`user token <https://app.bhexpress.cl/usuarios/perfil#token>`_, which the
client reads automatically:

.. code:: python

    from bhexpress.api_client.bhe.boletas import Boleta

    client = Boleta()

    boletas = client.listar()
    print(boletas)

The previous example lists the issued BHEs and prints the result on the
console.

The token, the URL and the API version can also be given when creating the
client, instead of using environment variables:

.. code:: python

    client = Boleta(api_token='your-token', api_url='https://app.bhexpress.cl')

Environment variables
---------------------

The library and the tests use environment variables. On Windows they are set
with:

.. code:: shell

    set BHEXPRESS_API_URL="https://app.bhexpress.cl"
    set BHEXPRESS_API_TOKEN="" # the token from https://app.bhexpress.cl/usuarios/perfil#token
    set BHEXPRESS_EMISOR_RUT="" # the RUT of the issuer of the BHEs

On Linux and macOS:

.. code:: shell

    export BHEXPRESS_API_URL="https://app.bhexpress.cl"
    export BHEXPRESS_API_TOKEN="" # the token from https://app.bhexpress.cl/usuarios/perfil#token
    export BHEXPRESS_EMISOR_RUT="" # the RUT of the issuer of the BHEs

``BHEXPRESS_API_URL`` is optional: by default ``https://app.bhexpress.cl`` is
used.
