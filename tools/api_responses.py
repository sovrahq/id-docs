"""Respuestas, objetos y endpoints que las colecciones de Postman no traen.

Lo carga `build_openapi.py` con `runpy` (corre con `python3 -I`, así que no se
puede importar como módulo). Expone:

- SCHEMAS:     components.schemas (los objetos que devuelve la API).
- RESPONSES:   operationId -> respuestas de la operación.
- OVERRIDES:   operationId -> campos de la operación que pisan lo inferido.
- REQUEST_SCHEMAS: operationId -> esquema del cuerpo del request.
- PARAMS:      nombre del parámetro -> descripción / esquema.
- EXTRA:       operaciones que no están en ninguna colección.
- PUBLIC:      operationIds que no llevan API key.

Fuentes: las guías de referencia (docs/deprecated/guias-por-formato/*/0?-referencia-api.md)
y la spec en vivo del backend (GET {baseUrl}/openapi/api).
"""

UUID = {"type": "string", "format": "uuid"}
DATETIME = {"type": "string", "format": "date-time"}


def nullable(schema):
    out = dict(schema)
    out["type"] = [schema["type"], "null"]
    return out


def ref(name):
    return {"$ref": f"#/components/schemas/{name}"}


def described(schema, description):
    return {**schema, "description": description}


def obj(properties, required=None, description=None):
    out = {"type": "object", "properties": properties}
    if required:
        out["required"] = required
    if description:
        out["description"] = description
    return out


# --------------------------------------------------------------------------
# Ejemplos
# --------------------------------------------------------------------------

CLAIMS_EXAMPLE = [
    {"key": "full_name", "type": "string", "required": True, "disclosable": True, "label": "Nombre"},
    {"key": "licence_number", "type": "string", "required": True, "disclosable": True},
]

SCHEMA_CREATED_EXAMPLE = {
    "id": "0b9f2a64-3c1e-4d8a-9f27-5e6a1c3d7b90",
    "schema_id": "licencia_de_conducir",
    "credential_type": "DrivingLicence",
    "name": "Licencia de Conducir",
    "claims": CLAIMS_EXAMPLE,
    "validity_period": "1y",
    "kind": "credential",
    "format": "vc+sd-jwt",
    "registration_status": "pending",
    "registration_error": None,
    "doc_type": None,
    "namespace": None,
}

SCHEMA_REVISED_EXAMPLE = {
    **SCHEMA_CREATED_EXAMPLE,
    "id": "7a4d1f0e-52b9-4c36-8f1a-9d3e6b2c4a71",
    "claims": CLAIMS_EXAMPLE + [{"key": "categoria", "type": "string", "required": False, "disclosable": True}],
    "validity_period": "2y",
    "version": 2,
    "registration_status": "registered",
}

SCHEMA_LISTED_EXAMPLE = {
    **SCHEMA_CREATED_EXAMPLE,
    "version": 1,
    "registration_status": "registered",
    "layout": None,
}

DESIGN_EXAMPLE = {
    "id": "6d1c0e3a-9b2f-4f57-8e41-0a7c2b9d5e13",
    "credential_schema_id": "0b9f2a64-3c1e-4d8a-9f27-5e6a1c3d7b90",
    "name": "Licencia de Conducir",
    "description": "La licencia que lleva el ciudadano",
    "display": {
        "title": {"text": "Licencia de Conducir", "path": None, "schema": None, "fallback": None, "label": None},
        "subtitle": {"text": None, "path": ["$.full_name"], "schema": None, "fallback": "Titular", "label": None},
        "description": None,
        "properties": [
            {"text": None, "path": ["$.licence_number"], "schema": None, "fallback": None, "label": "N° de licencia"}
        ],
    },
    "styles": {"thumbnail": None, "hero": None, "background": {"color": "#112233"}, "text": {"color": "#ffffff"}},
    "back": None,
    "version": 1,
}

OFFER_EXAMPLE = {
    "credential_id": "b662aaad-d940-48fb-be9e-7194c76210ff",
    "offer_uri": "openid-credential-offer://?credential_offer=%7B%22credential_issuer%22...",
    "pre_authorized_code": "a3f1…",
    "expires_at": "2026-08-27T04:41:32Z",
    "credential": {
        "iss": "https://api.sovra.io/did:sovra:0xcda79e1ee5612c230a6faf68236e3679b0579bae",
        "iat": 1787719292,
        "exp": 1819255292,
        "vct": "VerifiableCredential",
        "full_name": "Ada Lovelace",
        "age_over_18": True,
    },
}

CREDENTIAL_EXAMPLE = {
    "id": "b662aaad-d940-48fb-be9e-7194c76210ff",
    "holder_did": "did:sovra:0x90833e201da2dd3c146619217f18a85bbd12f274",
    "status": "issued",
    "pending_status": None,
    "status_change_error": None,
    "issued_at": "2026-08-26T04:41:32Z",
    "expires_at": "2027-08-26T04:41:32Z",
    "schema": {
        "id": "0b9f2a64-3c1e-4d8a-9f27-5e6a1c3d7b90",
        "schema_id": "licencia_de_conducir",
        "credential_type": "DrivingLicence",
        "name": "Licencia de Conducir",
    },
}

CREDENTIAL_PENDING_EXAMPLE = {
    "id": "b662aaad-d940-48fb-be9e-7194c76210ff",
    "holder_did": None,
    "status": "pending",
    "issued_at": None,
    "expires_at": "2026-08-27T04:41:32Z",
    "schema": {
        "id": "0b9f2a64-3c1e-4d8a-9f27-5e6a1c3d7b90",
        "credential_type": "DrivingLicence",
        "name": "Licencia de Conducir",
    },
}

DCQL_EXAMPLE = {
    "credentials": [
        {"id": "training_v2", "format": "vc+sd-jwt", "claims": [{"path": ["email"]}]}
    ]
}

SESSION_CREATED_EXAMPLE = {
    "session_id": "e2d16450-42e8-46a9-ae92-d72af51a7435",
    "authorization_request_uri": "openid4vp://?client_id=verifier%3Abfe85e0d…&response_type=vp_token&…",
    "authorization_request_uri_ref": "openid4vp://?client_id=verifier%3Abfe85e0d…&request_uri=https%3A%2F%2Fapi.sovra.io%2Fwallet%2Fverifier%2Frequest%2Fe2d16450…",
    "status": "pending",
    "expires_at": "2026-08-26T04:57:31Z",
}

SESSION_EXAMPLE = {
    "session_id": "e2d16450-42e8-46a9-ae92-d72af51a7435",
    "status": "completed",
    "dcql_query": DCQL_EXAMPLE,
    "authorization_request_uri": None,
    "authorization_request_uri_ref": None,
    "holder_did": "did:sovra:0x90833e201da2dd3c146619217f18a85bbd12f274",
    "presentation_data": {
        "credentials": [
            {"id": "training_v2", "format": "vc+sd-jwt", "claims": {"email": "ada@example.com"}}
        ]
    },
    "error": None,
    "expires_at": "2026-08-26T04:57:31Z",
    "completed_at": "2026-08-26T04:47:31Z",
    "inserted_at": "2026-08-26T04:47:31Z",
}

DOCUMENT_CLAIMS_EXAMPLE = {
    "date": "20-08-2026",
    "idDocument": 1234567,
    "content": "Contenido de Prueba",
    "isConfidential": False,
}

DOCUMENT_SCHEMA_CLAIMS_EXAMPLE = [
    {"key": "date", "type": "date", "required": True, "label": "Fecha"},
    {"key": "idDocument", "type": "number", "required": True, "label": "N° de documento"},
    {"key": "content", "type": "string", "required": True, "label": "Contenido"},
    {"key": "isConfidential", "type": "boolean", "required": False, "label": "Confidencial"},
]

DOCUMENT_ISSUER_EXAMPLE = {
    "did": "did:sovra:0xb516d2…",
    "name": "Lotería de San Juan",
    "address": "0xb516d2…",
}

DOCUMENT_ANCHORED_EXAMPLE = {
    "id": "63813a91-6986-46bf-9f23-128a6598cd82",
    "status": "anchored",
    "visibility": "private",
    "credential": "eyJhbGciOiJFUzI1NiIsInR5cCI6InZjK3Nk…~",
    "claims": DOCUMENT_CLAIMS_EXAMPLE,
    "digest": "1043…",
    "tx_hash": "0x9c93c1eec04ae7e4566b4ee394ac518b33c36b0ffd324276289e998eed72f8ca",
    "signed_at": "2026-08-21T14:12:34Z",
    "anchored_at": "2026-08-21T14:12:43Z",
    "revoked_at": None,
    "issuer": DOCUMENT_ISSUER_EXAMPLE,
    "schema": {
        "id": "3f2b…",
        "schema_id": "document_example",
        "credential_type": "Document",
        "name": "Document Example",
        "version": 1,
        "claims": DOCUMENT_SCHEMA_CLAIMS_EXAMPLE,
    },
}

DOCUMENT_SIGNED_EXAMPLE = {
    **DOCUMENT_ANCHORED_EXAMPLE,
    "status": "signed",
    "tx_hash": None,
    "anchored_at": None,
}

PUBLIC_DOCUMENT_EXAMPLE = {
    "id": "63813a91-6986-46bf-9f23-128a6598cd82",
    "credential": "eyJhbGciOiJFUzI1NiIsInR5cCI6InZjK3Nk…~",
    "issuer": DOCUMENT_ISSUER_EXAMPLE,
    "schema": {"name": "Document Example", "claims": DOCUMENT_SCHEMA_CLAIMS_EXAMPLE},
    "layout": {"page": {"width": 794, "height": 1123}, "elements": []},
    "anchor": {
        "status": "anchored",
        "tx_hash": "0x9c93c1eec04ae7e4566b4ee394ac518b33c36b0ffd324276289e998eed72f8ca",
        "anchored_at": "2026-08-21T14:12:43Z",
    },
}

# --------------------------------------------------------------------------
# Objetos (components.schemas)
# --------------------------------------------------------------------------

CLAIM_TYPES = [
    "string", "uri", "integer", "boolean", "number", "date", "datetime",
    "bytes", "driving_privileges", "attachment",
]

MAPPING_PROPS = {
    "text": described(nullable({"type": "string"}), "Un literal. Exactamente uno de `text` y `path` trae valor."),
    "path": described(
        nullable({"type": "array", "items": {"type": "string"}}),
        'Un claim del esquema, como `["$.<claim_key>"]`.',
    ),
    "schema": described(nullable({"type": "object"}), "Tipo del valor, para la wallet."),
    "fallback": described(nullable({"type": "string"}), "Lo que se muestra si el claim no vino."),
    "label": described(nullable({"type": "string"}), "Etiqueta de la propiedad."),
}

DISPLAY_PROPS = {
    "title": {"oneOf": [ref("DesignMapping"), {"type": "null"}], "description": "Título de la tarjeta."},
    "subtitle": {"oneOf": [ref("DesignMapping"), {"type": "null"}], "description": "Subtítulo."},
    "description": {"oneOf": [ref("DesignMapping"), {"type": "null"}], "description": "Descripción."},
    "properties": {"type": "array", "items": ref("DesignMapping"), "description": "Las filas de datos de la tarjeta."},
}

IMAGE = nullable(obj({"uri": {"type": "string"}, "alt": {"type": "string"}}))
COLOR = nullable(obj({"color": described({"type": "string"}, "`#rrggbb`.")}))

STYLES_PROPS = {
    "thumbnail": described(IMAGE, "`{uri, alt}`. La imagen pesa hasta 256 KB."),
    "hero": described(IMAGE, "`{uri, alt}`. La imagen pesa hasta 256 KB."),
    "background": described(COLOR, "`{color}`."),
    "text": described(COLOR, "`{color}`."),
}

SCHEMA_PROPS = {
    "id": described(UUID, "El id de **esta fila de versión**. Es el que toma `DELETE /issuer/schemas/{id}`."),
    "schema_id": described({"type": "string"}, "Tu identificador estable: el que toman la emisión y el diseño."),
    "credential_type": described({"type": "string"}, "El `vct` del SD-JWT y el id del tipo on-chain."),
    "name": described({"type": "string"}, "Nombre para mostrar."),
    "claims": {"type": "array", "items": ref("ClaimDefinition"), "description": "Las definiciones de claim."},
    "validity_period": described(
        nullable({"type": "string", "pattern": r"^[1-9]\d*(y|m|d)$"}),
        "`1y`, `6m`, `30d`; `null` si lo emitido no vence.",
    ),
    "version": described({"type": "integer", "minimum": 1}, "Arranca en 1. **Ausente en la respuesta de creación.**"),
    "kind": described({"type": "string", "enum": ["credential", "document"]}, "`credential` o `document`."),
    "format": described({"type": "string", "enum": ["vc+sd-jwt", "mso_mdoc"]}, "Inmutable de por vida."),
    "registration_status": described(
        {"type": "string", "enum": ["pending", "registered", "failed"]},
        "El registro on-chain del tipo de credencial. **Solo con `registered` se puede emitir.**",
    ),
    "registration_error": described(nullable({"type": "string"}), "Por qué falló el registro."),
    "doc_type": described(
        nullable({"type": "string"}),
        "Solo `mso_mdoc`: el docType, generado si no declaraste uno. `null` hasta que el workspace esté aprovisionado.",
    ),
    "namespace": described(
        nullable({"type": "string"}), "Solo `mso_mdoc`: el primer segmento de todo path DCQL de mdoc."
    ),
    "layout": described(
        nullable({"type": "object"}),
        "**Solo en el listado:** el layout de la hoja de un esquema `document`, definido en el dashboard.",
    ),
}

DOCUMENT_ISSUER = obj(
    {
        "did": described({"type": "string"}, "El DID del emisor. No está firmado: el confiable es el `iss` del `credential`."),
        "name": described({"type": "string"}, "Nombre del workspace."),
        "address": described({"type": "string"}, "La dirección `0x…` del emisor."),
    },
    description="Quién firmó. Contexto para mostrar; no está cubierto por la firma.",
)

DOCUMENT_STATUS = {
    "type": "string",
    "enum": ["signed", "anchored", "failed", "revoked"],
    "description": "`signed` (firmado, sin anclar), `anchored`, `failed` o `revoked`. **Solo `anchored` es entregable.**",
}

SCHEMAS = {
    "Error": obj(
        {
            "error": described({"type": "string"}, "Código estable, pensado para que lo lea tu código."),
            "details": {
                "description": (
                    "Opcional. Según el error es un string, una lista de strings o un objeto campo → mensajes."
                ),
                "oneOf": [
                    {"type": "string"},
                    {"type": "array", "items": {"type": "string"}},
                    {"type": "object", "additionalProperties": {"type": "array", "items": {"type": "string"}}},
                    {"type": "null"},
                ],
            },
        },
        required=["error"],
        description="El sobre de error de los endpoints.",
    ),
    "FrameworkError": obj(
        {"errors": obj({"detail": {"type": "string"}}, required=["detail"])},
        required=["errors"],
        description=(
            "El sobre de los errores que se producen antes de que el endpoint corra: cuerpo JSON "
            "malformado (`400`), ruta inexistente (`404`), `Accept` incompatible (`406`), cuerpo de "
            "más de 8 MB (`413`) o error no manejado (`500`)."
        ),
    ),
    "ClaimDefinition": obj(
        {
            "key": described({"type": "string"}, "El nombre del claim en la credencial y en los mapas `claims`."),
            "type": described(
                {"type": "string", "enum": CLAIM_TYPES},
                "En `vc+sd-jwt` es indicativo, salvo `attachment`; en `mso_mdoc` se exige al codificar.",
            ),
            "required": described({"type": "boolean"}, "Si la clave falta al emitir → `missing_claims`."),
            "disclosable": described(
                {"type": "boolean"},
                "SD-JWT: el holder puede retenerlo al presentar. En mDoc, `false` es *always shared*.",
            ),
            "label": described({"type": "string"}, "Etiqueta legible."),
        },
        required=["key", "type"],
        description="La definición de un claim de un esquema.",
    ),
    "Schema": obj(SCHEMA_PROPS, description="Una versión de un esquema."),
    "SchemaList": obj(
        {
            "schemas": {
                "type": "array",
                "items": ref("Schema"),
                "description": "Una entrada **por versión**, de la más vieja a la más nueva.",
            }
        },
        required=["schemas"],
    ),
    "DesignMapping": obj(
        MAPPING_PROPS,
        description="Un mapping. Las respuestas traen todos los campos, con `null` donde no hay valor.",
    ),
    "Design": obj(
        {
            "id": described(UUID, "Id del diseño."),
            "credential_schema_id": described(UUID, "La fila de versión del esquema a la que pertenece."),
            "name": described({"type": "string"}, "Nombre para mostrar."),
            "description": nullable({"type": "string"}),
            "display": obj(DISPLAY_PROPS, description="La cara de la tarjeta."),
            "styles": obj(STYLES_PROPS, description="El aspecto."),
            "back": described(
                nullable(obj({"display": obj(DISPLAY_PROPS), "styles": obj(STYLES_PROPS)})),
                "El dorso: su propio `display` y sus propios `styles`.",
            ),
            "version": described({"type": "integer"}, "Se incrementa en cada actualización."),
        },
        description="Cómo se dibuja la credencial en la wallet.",
    ),
    "CredentialOffer": obj(
        {
            "credential_id": described(
                UUID,
                "El id de la credencial para toda su vida. Vuelve en el webhook `credential.issued` y es el "
                "que toman `GET /issuer/credentials/{id}` y los cambios de estado.",
            ),
            "offer_uri": described({"type": "string"}, "URI `openid-credential-offer://…` para el QR."),
            "pre_authorized_code": described(
                {"type": "string"},
                "El código de un solo uso que va dentro de `offer_uri`. Del lado servidor solo se guarda su hash.",
            ),
            "expires_at": described(DATETIME, "Cuándo deja de poder canjearse: 24 horas."),
            "credential": described(
                {"type": "object"},
                "Vista previa **sin firmar** del payload: sin holder y sin prueba. Los adjuntos se describen, "
                "no se devuelven. La credencial firmada llega en el webhook `credential.issued`.",
            ),
        },
        required=["credential_id", "offer_uri", "pre_authorized_code", "expires_at", "credential"],
    ),
    "Credential": obj(
        {
            "id": described(UUID, "El `credential_id`."),
            "holder_did": described(nullable({"type": "string"}), "`null` hasta el canje."),
            "status": described(
                {"type": "string", "enum": ["pending", "expired", "issued", "suspended", "revoked"]},
                "`issued`, `suspended` o `revoked`; en una oferta sin canjear, `pending` o `expired`.",
            ),
            "pending_status": described(
                nullable({"type": "string", "enum": ["issued", "revoked", "suspended", None]}),
                "El destino de un cambio de estado que todavía va camino a la cadena.",
            ),
            "status_change_error": described(
                nullable({"type": "string"}), "Por qué no llegó el último cambio de estado."
            ),
            "issued_at": described(nullable(DATETIME), "`null` hasta el canje."),
            "expires_at": described(
                nullable(DATETIME),
                "Vencimiento de la credencial. En una oferta sin canjear, el plazo para retirarla.",
            ),
            "schema": obj(
                {
                    "id": described(UUID, "La fila de versión del esquema."),
                    "schema_id": described({"type": "string"}, "No viene en una oferta sin canjear."),
                    "credential_type": {"type": "string"},
                    "name": {"type": "string"},
                },
                description="El esquema con el que se emitió.",
            ),
        },
        required=["id", "status"],
        description="Una credencial, canjeada o no. El SD-JWT firmado no se devuelve acá.",
    ),
    "CredentialList": obj(
        {
            "credentials": {
                "type": "array",
                "items": ref("Credential"),
                "description": "Las credenciales canjeadas, de la más nueva a la más vieja.",
            }
        },
        required=["credentials"],
    ),
    "CredentialStatusChange": obj(
        {
            "id": described(UUID, "El `credential_id`."),
            "status": described({"type": "string"}, "El estado actual: no cambia hasta que la transacción confirma."),
            "pending_status": described(
                nullable({"type": "string", "enum": ["issued", "revoked", "suspended", None]}),
                "El destino del cambio. `status` pasa a este valor cuando llega el webhook.",
            ),
        },
        required=["id", "status", "pending_status"],
    ),
    "DcqlQuery": obj(
        {
            "credentials": {
                "type": "array",
                "minItems": 1,
                "items": obj(
                    {
                        "id": described({"type": "string"}, "Etiqueta tuya; vuelve sin cambios en el resultado."),
                        "format": {"type": "string", "enum": ["dc+sd-jwt", "vc+sd-jwt", "mso_mdoc"]},
                        "meta": described({"type": "object"}, "Por ejemplo `vct_values` o `doctype_value`."),
                        "claims": {
                            "type": "array",
                            "items": obj({"path": {"type": "array", "items": {"type": "string"}}}),
                            "description": "Sin esta clave se pide la credencial completa.",
                        },
                    },
                    required=["id", "format"],
                ),
            }
        },
        required=["credentials"],
        description="La consulta DCQL. Todas las entradas comparten familia de formato (SD-JWT o mdoc).",
    ),
    "VerificationCreated": obj(
        {
            "session_id": described(UUID, "Es el `verification_id` de los webhooks. Guardalo."),
            "authorization_request_uri": described(
                {"type": "string"}, "URI `openid4vp://…` autocontenida, con la solicitud firmada adentro (por valor)."
            ),
            "authorization_request_uri_ref": described(
                {"type": "string"}, "URI por referencia. Más corta: el QR queda menos denso. **Usá esta.**"
            ),
            "status": described({"type": "string", "enum": ["pending"]}, "Siempre `pending` al crearse."),
            "expires_at": described(DATETIME, "Vencimiento: 10 minutos."),
        },
        required=["session_id", "authorization_request_uri", "authorization_request_uri_ref", "status", "expires_at"],
    ),
    "Verification": obj(
        {
            "session_id": described(UUID, "Identificador de la sesión."),
            "status": described(
                {"type": "string", "enum": ["pending", "completed", "failed", "expired"]},
                "`expired` lo pone un barrido que corre cada minuto.",
            ),
            "dcql_query": described(ref("DcqlQuery"), "La consulta tal como se mandó."),
            "authorization_request_uri": described(
                nullable({"type": "string"}),
                "Por valor. `null` una vez que la sesión se resolvió o pasó su `expires_at`.",
            ),
            "authorization_request_uri_ref": described(
                nullable({"type": "string"}), "Por referencia. `null` cuando lo está la otra."
            ),
            "holder_did": described(nullable({"type": "string"}), "Se conoce recién cuando el holder responde."),
            "presentation_data": described(
                nullable(
                    obj(
                        {
                            "credentials": {
                                "type": "array",
                                "items": obj(
                                    {
                                        "id": described({"type": "string"}, "El `id` de la entrada del DCQL."),
                                        "format": {"type": "string"},
                                        "claims": described(
                                            {"type": "object"},
                                            "Lo divulgado. En mdoc las claves vienen cualificadas por namespace.",
                                        ),
                                    }
                                ),
                            }
                        }
                    )
                ),
                "Solo si `completed`: lo que el holder presentó.",
            ),
            "error": described(nullable({"type": "string"}), "El código de error; solo si `failed`."),
            "expires_at": described(DATETIME, "Vencimiento (10 minutos desde la creación)."),
            "completed_at": described(nullable(DATETIME), "Cuándo terminó."),
            "inserted_at": described(DATETIME, "Cuándo se creó."),
        },
        required=["session_id", "status", "dcql_query", "expires_at", "inserted_at"],
        description="Una sesión de verificación OID4VP.",
    ),
    "VerificationList": obj(
        {
            "sessions": {"type": "array", "items": ref("Verification"), "description": "De la más nueva a la más vieja."},
            "limit": described({"type": "integer"}, "Lo que mandaste, **antes de acotarlo** a 1–200."),
            "offset": described({"type": "integer"}, "Lo que mandaste."),
        },
        required=["sessions", "limit", "offset"],
    ),
    "Document": obj(
        {
            "id": described(UUID, "Id del documento. Coincide con el claim `jti` del `credential`."),
            "status": DOCUMENT_STATUS,
            "visibility": described({"type": "string", "enum": ["public", "private"]}, "No es parte de la firma."),
            "credential": described(
                {"type": "string"},
                "**El documento en sí:** el SD-JWT sin disclosures (`<jwt>~`). Es lo único que se sostiene solo.",
            ),
            "claims": described({"type": "object"}, "Los claims decodificados, por comodidad."),
            "digest": described(
                {"type": "string"}, "SHA-256 del signing input: la clave bajo la cual la firma queda anclada."
            ),
            "tx_hash": described(
                nullable({"type": "string"}), "La transacción del anclaje. `null` hasta que el documento esté `anchored`."
            ),
            "signed_at": DATETIME,
            "anchored_at": described(nullable(DATETIME), "`null` hasta que el documento esté `anchored`."),
            "revoked_at": described(nullable(DATETIME), "Ningún endpoint lo setea: la baja se gestiona en el dashboard."),
            "issuer": DOCUMENT_ISSUER,
            "schema": obj(
                {
                    "id": UUID,
                    "schema_id": {"type": "string"},
                    "credential_type": {"type": "string"},
                    "name": {"type": "string"},
                    "version": {"type": "integer"},
                    "claims": {"type": "array", "items": ref("ClaimDefinition")},
                },
                description="La versión del esquema con la que se firmó.",
            ),
        },
        required=["id", "status", "visibility", "credential", "claims", "digest", "signed_at", "issuer", "schema"],
        description="Un documento firmado, visto por su emisor.",
    ),
    "DocumentList": obj(
        {
            "documents": {
                "type": "array",
                "items": ref("Document"),
                "description": "Todos los documentos del workspace, en todos los estados, del más nuevo al más viejo.",
            }
        },
        required=["documents"],
    ),
    "PublicDocument": obj(
        {
            "id": UUID,
            "credential": described(
                {"type": "string"},
                "**Lo único verificable de la respuesta.** El resto es contexto para mostrar, no para confiar.",
            ),
            "issuer": DOCUMENT_ISSUER,
            "schema": obj(
                {"name": {"type": "string"}, "claims": {"type": "array", "items": ref("ClaimDefinition")}}
            ),
            "layout": described(nullable({"type": "object"}), "La geometría de la hoja, para dibujarla."),
            "anchor": obj(
                {
                    "status": DOCUMENT_STATUS,
                    "tx_hash": nullable({"type": "string"}),
                    "anchored_at": nullable(DATETIME),
                },
                description="Los datos del anclaje.",
            ),
        },
        required=["id", "credential", "issuer", "schema", "anchor"],
        description="Un documento firmado, visto por quien recibió el enlace.",
    ),
}

# --------------------------------------------------------------------------
# Respuestas
# --------------------------------------------------------------------------


def ok(description, schema, example=None, examples=None):
    media = {"schema": schema}
    if examples:
        media["examples"] = {k: {"summary": s, "value": v} for k, (s, v) in examples.items()}
    elif example is not None:
        media["example"] = example
    return {"description": description, "content": {"application/json": media}}


def err(*codes):
    """Una respuesta de error: `codes` son pares (código, causa[, details])."""
    lines = [f"- `{c[0]}`: {c[1]}" for c in codes]
    examples = {}
    for c in codes:
        value = {"error": c[0]}
        if len(c) > 2:
            value["details"] = c[2]
        examples[c[0]] = {"summary": c[0], "value": value}
    return {
        "description": "\n".join(lines),
        "content": {"application/json": {"schema": ref("Error"), "examples": examples}},
    }


def framework_error(description, detail="Bad Request"):
    return {
        "description": description,
        "content": {
            "application/json": {
                "schema": ref("FrameworkError"),
                "example": {"errors": {"detail": detail}},
            }
        },
    }


NO_CONTENT = {"description": "Sin cuerpo."}

UNAUTHORIZED = err(
    ("invalid_api_key", "Sin cabecera `Authorization`, malformada (el esquema `Bearer` es sensible a mayúsculas), o clave desconocida o revocada."),
)
FORBIDDEN = err(
    ("workspace_inactive", "El workspace de la clave está desactivado."),
    ("organization_inactive", "La organización del workspace está desactivada."),
)

WORKSPACE_NOT_PROVISIONED = ("workspace_not_provisioned", "El DID y las claves del workspace todavía no están listos.")
SCHEMA_NOT_FOUND = ("schema_not_found", "No hay esquema con ese `schema_id` en este workspace.")
SCHEMA_PENDING = (
    "schema_registration_pending",
    "El tipo de credencial se sigue registrando on-chain. Reintentá en unos segundos.",
)
SCHEMA_FAILED = (
    "schema_registration_failed",
    "El tipo no pudo registrarse: con ese esquema no se puede emitir nada.",
)
INVALID_VALID_UNTIL = ("invalid_valid_until", "`valid_until` es `null`, está malformado o quedó en el pasado.")
CREDENTIAL_NOT_FOUND = (
    "credential_not_found",
    "Id inexistente, de otro workspace, o que no es un UUID.",
)
DOCUMENT_NOT_FOUND = ("document_not_found", "Id inexistente, malformado, o de otro workspace.")


def status_change(target, example_status):
    return {
        "202": ok(
            "Cambio **aceptado**, todavía no aplicado: `status` sigue como estaba y el destino va en "
            "`pending_status`. Cuando la transacción confirma llega el webhook `credential.revoked`, "
            "`credential.suspended` o `credential.unsuspended`; si no confirma, "
            "`credential.status-change-failed`. Hasta entonces los verificadores ven el estado anterior.",
            ref("CredentialStatusChange"),
            {"id": CREDENTIAL_EXAMPLE["id"], "status": example_status, "pending_status": target},
        ),
        "404": err(CREDENTIAL_NOT_FOUND),
        "409": err(
            WORKSPACE_NOT_PROVISIONED,
            ("status_change_pending", "Otro cambio de esta credencial no confirmó todavía. Un cambio a la vez."),
        ),
        "422": err(
            ("credential_not_yet_issued", "El id es una oferta que el holder no canjeó."),
            (
                "invalid_status_transition",
                "Cualquier cambio desde `revoked`, suspender una credencial ya suspendida, o reactivar una "
                "que no está suspendida.",
            ),
        ),
    }


def status_list():
    return {
        "200": {
            "description": (
                "La Bitstring Status List firmada: un VC-JWT (JWS ES256 compacto). Trae `ETag` y "
                "`Cache-Control: public, max-age=300`."
            ),
            "headers": {
                "ETag": {"schema": {"type": "string"}, "description": "Para revalidar con `If-None-Match`."},
                "Cache-Control": {"schema": {"type": "string"}, "description": "`public, max-age=300`."},
            },
            "content": {
                "application/jwt": {
                    "schema": {"type": "string"},
                    "example": "eyJhbGciOiJFUzI1NiIsInR5cCI6InZjK2p3dCJ9.eyJpc3MiOiJkaWQ6c292cmE6MHhjZGE3…",
                }
            },
        },
        "304": {"description": "`If-None-Match` coincide con el `ETag` actual. Sin cuerpo."},
        "404": err(("issuer_not_found", "No hay workspace con ese DID.")),
        "406": framework_error(
            "`Accept: application/jwt` a secas. Mandá `*/*` o `application/json`, aunque la respuesta sea un JWT.",
            "Not Acceptable",
        ),
        "500": {
            "description": "El bitmap on-chain no pudo leerse, o la lista no pudo firmarse. `error` trae el motivo.",
            "content": {"application/json": {"schema": ref("Error")}},
        },
    }


def visibility(value):
    return {
        "200": ok(
            "El documento, con `visibility` actualizada. La visibilidad no es parte de la firma: `digest`, "
            "`credential` y `tx_hash` no se tocan.",
            ref("Document"),
            {**DOCUMENT_ANCHORED_EXAMPLE, "visibility": value},
        ),
        "404": err(DOCUMENT_NOT_FOUND),
    }


SCHEMA_VALIDATION = (
    "validation_error",
    "Campo faltante o inválido; `details` lo nombra. Omitir la clave `validity_period` cae acá. Un "
    "`schema_id` duplicado se reporta sobre `issuer_id` como `has already been taken`.",
    {"validity_period": ["has invalid format"]},
)

RESPONSES = {
    "createSchema": {
        "201": ok(
            "El esquema, versión 1, en `registration_status: \"pending\"`. La respuesta **no trae `version` "
            "ni `layout`**. No hay webhook de registro: consultá `GET /issuer/schemas` hasta ver `registered` "
            "antes de emitir.",
            ref("Schema"),
            SCHEMA_CREATED_EXAMPLE,
        ),
        "409": err(
            WORKSPACE_NOT_PROVISIONED,
            ("document_signer_required", "Hay `doc_type`, pero el workspace no tiene document signer registrado."),
        ),
        "422": err(SCHEMA_VALIDATION),
        "500": err(("internal_error", "Falla inesperada.")),
    },
    "listSchemas": {
        "200": ok(
            "Todos los esquemas del workspace, **una entrada por versión**, del más viejo al más nuevo. "
            "Es el único lugar donde se ve `registration_status`.",
            ref("SchemaList"),
            {"schemas": [SCHEMA_LISTED_EXAMPLE]},
        ),
    },
    "updateSchema": {
        "201": ok(
            "La versión nueva: el mismo objeto que al crear, más `version`. Hereda el diseño, el layout y "
            "el estado de registro de la anterior.",
            ref("Schema"),
            SCHEMA_REVISED_EXAMPLE,
        ),
        "404": err(SCHEMA_NOT_FOUND),
        "409": err(
            ("schema_revision_conflict", "Existe una versión más nueva que `base_version`. Volvé a leer y reintentá.")
        ),
        "422": err(
            (
                "validation_error",
                "Campo inválido. Un `base_version` que no sea un entero ≥ 1 se reporta sobre `base_version`.",
                {"base_version": ["must be a positive integer"]},
            )
        ),
    },
    "deleteSchema": {
        "204": NO_CONTENT,
        "404": err(("schema_not_found", "Id inexistente, de otro workspace, o que no es un UUID.")),
        "409": err(("schema_in_use", "Alguna versión tiene ofertas o credenciales emitidas, sea cual sea su estado.")),
    },
    "putSchemaDesign": {
        "200": ok(
            "El diseño guardado. **Crearlo también responde `200`**, no `201`.",
            ref("Design"),
            DESIGN_EXAMPLE,
        ),
        "404": err(SCHEMA_NOT_FOUND),
        "422": err(
            (
                "validation_error",
                "Un mapping con los dos o con ninguno de `text` y `path`; un `path` que no tenga la forma "
                "`$.<claim_key>` o que nombre un claim inexistente; un color mal formado; una imagen de más "
                "de 256 KB; `display` o `styles` faltantes al crear.",
            )
        ),
    },
    "getSchemaDesign": {
        "200": ok("El diseño de la última versión del esquema.", ref("Design"), DESIGN_EXAMPLE),
        "404": err(("not_found", "El esquema no existe o no tiene diseño.")),
    },
    "deleteSchemaDesign": {
        "204": NO_CONTENT,
        "404": err(("not_found", "El esquema no existe o no tiene diseño.")),
    },
    "createCredentialOffer": {
        "201": ok(
            "La oferta. El holder tiene **24 horas** para canjearla; cuando lo hace llega el webhook "
            "`credential.issued` con la credencial firmada, que se entrega una sola vez y Sovra no guarda.",
            ref("CredentialOffer"),
            OFFER_EXAMPLE,
        ),
        "404": err(SCHEMA_NOT_FOUND),
        "409": err(WORKSPACE_NOT_PROVISIONED, SCHEMA_PENDING, SCHEMA_FAILED),
        "422": err(
            INVALID_VALID_UNTIL,
            ("wrong_schema_kind", "El esquema es de kind `document`."),
            (
                "document_signer_required",
                "El esquema declara su propio docType y el workspace no tiene document signer registrado.",
            ),
            ("missing_claims", "Faltan claims requeridos. `details` lista las claves.", ["licence_number"]),
            (
                "invalid_claim_values",
                "Un adjunto no es un data URI de PDF válido, o es demasiado grande. `details` lista "
                "`\"<key>: <motivo>\"`.",
            ),
            (
                "unencodable_claims",
                "`mso_mdoc`: valores que no se pueden codificar en CBOR (números no enteros, fechas que no son ISO).",
            ),
            ("bitmap_exhausted", "La lista de estado del workspace está llena."),
        ),
        "429": err(
            (
                "too_many_requests",
                "Más de 120 solicitudes por minuto desde la misma IP. No se envía `Retry-After` ni cabeceras "
                "`X-RateLimit-*`: esperá y reintentá.",
            )
        ),
        "500": framework_error(
            "Faltó `schema_id`, o `claims` no es un objeto.", "Internal Server Error"
        ),
    },
    "listCredentials": {
        "200": ok(
            "Las credenciales **efectivamente canjeadas**, de la más nueva a la más vieja. Las ofertas sin "
            "canjear no aparecen: se consultan por id. Sin paginación.",
            ref("CredentialList"),
            {"credentials": [CREDENTIAL_EXAMPLE]},
        ),
    },
    "getCredential": {
        "200": ok(
            "La credencial. Antes del canje `status` es `pending` (o `expired`, pasada la ventana de 24 h), "
            "con `holder_did` e `issued_at` en `null`. El SD-JWT firmado no se devuelve acá.",
            ref("Credential"),
            examples={
                "emitida": ("Credencial canjeada", CREDENTIAL_EXAMPLE),
                "pendiente": ("Oferta sin canjear", CREDENTIAL_PENDING_EXAMPLE),
            },
        ),
        "404": err(CREDENTIAL_NOT_FOUND),
    },
    "revokeCredential": status_change("revoked", "issued"),
    "suspendCredential": status_change("suspended", "issued"),
    "reactivateCredential": status_change("issued", "suspended"),
    "createVerification": {
        "201": ok(
            "La sesión, que vive **10 minutos**. Mostrá `authorization_request_uri_ref` como QR. El resultado "
            "llega por webhook (`presentation.verified` o `presentation.failed`) o consultando la sesión.",
            ref("VerificationCreated"),
            SESSION_CREATED_EXAMPLE,
        ),
        "400": err(
            ("missing_dcql_query", "No vino `dcql_query`."),
            ("invalid_dcql_query", "No es un objeto, o no trae un array `credentials` no vacío."),
            ("unsupported_dcql_format", "El `format` de una entrada falta o no está soportado."),
            ("mixed_dcql_formats", "SD-JWT y mdoc en la misma consulta. Consultalos por separado."),
            ("invalid_mdoc_claim_path", "Un `path` de claim `mso_mdoc` no es `[namespace, element_identifier]`."),
        ),
        "404": err(("workspace_not_found", "La API key no resuelve a un workspace.")),
        "409": err(WORKSPACE_NOT_PROVISIONED),
        "422": err(("validation_error", "La sesión no pudo guardarse.")),
        "502": err(("signer_unavailable", "El objeto de la solicitud no pudo firmarse. Reintentá.")),
    },
    "listVerifications": {
        "200": ok(
            "Las sesiones del workspace, de la más nueva a la más vieja. Es el único listado que pagina.",
            ref("VerificationList"),
            {"sessions": [SESSION_EXAMPLE], "limit": 50, "offset": 0},
        ),
    },
    "getVerification": {
        "200": ok(
            "La sesión. `presentation_data` viene solo si `completed`; `error`, solo si `failed`.",
            ref("Verification"),
            examples={
                "completada": ("Sesión completada", SESSION_EXAMPLE),
                "pendiente": (
                    "Sesión pendiente",
                    {
                        **SESSION_EXAMPLE,
                        "status": "pending",
                        "authorization_request_uri": SESSION_CREATED_EXAMPLE["authorization_request_uri"],
                        "authorization_request_uri_ref": SESSION_CREATED_EXAMPLE["authorization_request_uri_ref"],
                        "holder_did": None,
                        "presentation_data": None,
                        "completed_at": None,
                    },
                ),
                "fallida": (
                    "Sesión fallida",
                    {
                        **SESSION_EXAMPLE,
                        "status": "failed",
                        "presentation_data": None,
                        "error": "credential_revoked",
                    },
                ),
            },
        ),
        "400": framework_error("`{id}` no es un UUID. Es un error del framework, con otro sobre."),
        "404": err(("session_not_found", "Id inexistente o de otro workspace.")),
    },
    "getRevocationStatusList": status_list(),
    "getSuspensionStatusList": status_list(),
    "issueDocument": {
        "201": ok(
            "El documento, con **`status: \"signed\"` y `tx_hash: null`**. El anclaje corre en segundo plano: "
            "el documento pasa después a `anchored` o a `failed` (5 intentos), y cada transición emite "
            "`document.status-changed`. Un verificador rechaza un documento que no esté `anchored`.",
            ref("Document"),
            DOCUMENT_SIGNED_EXAMPLE,
        ),
        "404": err(SCHEMA_NOT_FOUND),
        "409": err(WORKSPACE_NOT_PROVISIONED, SCHEMA_PENDING, SCHEMA_FAILED),
        "422": err(
            ("wrong_schema_kind", "El esquema es de kind `credential`, no `document`."),
            ("missing_claims", "Falta un claim requerido. `details` lista cuáles.", ["content"]),
            ("invalid_visibility", "`visibility` no es `public` ni `private`."),
            INVALID_VALID_UNTIL,
            ("validation_error", "El documento no pudo guardarse. `details` nombra el campo."),
        ),
        "500": framework_error("Faltó `schema_id`, o `claims` no es un objeto.", "Internal Server Error"),
        "503": err(
            (
                "chain_not_configured",
                "No hay registro de firmas configurado: se niega a firmar algo que no podría anclar.",
            )
        ),
    },
    "listDocuments": {
        "200": ok(
            "Todos los documentos del workspace. Cada entrada tiene la misma forma que la respuesta de "
            "emisión. Sin paginación ni filtros: los query params se ignoran.",
            ref("DocumentList"),
            {"documents": [DOCUMENT_ANCHORED_EXAMPLE]},
        ),
        "409": err(WORKSPACE_NOT_PROVISIONED),
    },
    "makeDocumentPublic": visibility("public"),
    "makeDocumentPrivate": visibility("private"),
    "getPublicDocument": {
        "200": ok(
            "El documento. No trae `claims` decodificados, `visibility`, `signed_at` ni `revoked_at`: los "
            "valores salen del `credential`. Responde `Access-Control-Allow-Origin: *`.",
            ref("PublicDocument"),
            PUBLIC_DOCUMENT_EXAMPLE,
        ),
        "401": err(
            (
                "authentication_required",
                "El documento es privado y no hay sesión del dashboard válida. Se devuelve **incluso con "
                "una API key**: una integración lee sus documentos por `GET /issuer/documents`.",
            )
        ),
        "404": err(("document_not_found", "Id inexistente o malformado. No distingue los casos, a propósito.")),
    },
    "getPublicDocumentPage": {
        "200": {
            "description": (
                "La hoja A4 autocontenida: el layout del emisor, un pie de procedencia y un QR con la "
                "credencial completa. Es una representación de los claims, no la fuente de verdad. Se envía "
                "con una CSP estricta que prohíbe scripts y embebido."
            ),
            "content": {"text/html": {"schema": {"type": "string"}}},
        },
        "401": {
            "description": "El documento es privado y no hay sesión del dashboard válida.",
            "content": {"text/html": {"schema": {"type": "string"}}},
        },
        "404": {
            "description": "No hay documento con ese id.",
            "content": {"text/html": {"schema": {"type": "string"}}},
        },
    },
}

PUBLIC = {
    "getRevocationStatusList",
    "getSuspensionStatusList",
    "getPublicDocument",
    "getPublicDocumentPage",
}

# --------------------------------------------------------------------------
# Parámetros
# --------------------------------------------------------------------------

PARAMS = {
    "credentialId": {"description": "El `credential_id` que devolvió la oferta.", "schema": UUID},
    "verificationId": {"description": "El `session_id` que devolvió la creación.", "schema": UUID},
    "documentId": {"description": "El `id` que devolvió la emisión.", "schema": UUID},
    "issuerDid": {"description": "El DID del emisor (`did:sovra:0x…`).", "schema": {"type": "string"}},
    "schemaId": {
        "description": "Tu `schema_id` de string (el slug), **no** el UUID.",
        "schema": {"type": "string"},
    },
    "id": {
        "description": "El **UUID** de cualquier fila de versión (el `id` del objeto Schema), no el slug.",
        "schema": UUID,
    },
    "status": {
        "description": "`pending`, `completed`, `failed` o `expired`. Cualquier otro valor se ignora y se devuelven todas.",
        "schema": {"type": "string", "enum": ["pending", "completed", "failed", "expired"]},
    },
    "limit": {
        "description": "Se acota a 1–200. Un valor no entero se ignora.",
        "schema": {"type": "integer", "default": 50, "minimum": 1, "maximum": 200},
    },
    "offset": {
        "description": "Un negativo cuenta como 0.",
        "schema": {"type": "integer", "default": 0, "minimum": 0},
    },
}

# --------------------------------------------------------------------------
# Ajustes sobre lo que sale de Postman
# --------------------------------------------------------------------------

OVERRIDES = {
    "createSchema": {
        "summary": "Crear esquema",
        "description": (
            "Crea la **versión 1** del esquema y encola su registro on-chain. El mismo endpoint sirve para "
            "esquemas de credencial SD-JWT (`format: \"vc+sd-jwt\"`, el default), mDoc "
            "(`format: \"mso_mdoc\"`) y de documento (`kind: \"document\"`).\n\n"
            "La clave `validity_period` tiene que estar presente, aunque sea en `null`: omitirla es un `422`."
        ),
    },
    "listSchemas": {
        "summary": "Listar esquemas",
        "description": (
            "Todos los esquemas del workspace, una entrada por versión. La emisión usa siempre la versión "
            "más alta. Es el endpoint que hay que consultar después de crear un esquema, antes de emitir: "
            "ahí se ven `registration_status`, `registration_error` y el `doc_type` generado."
        ),
    },
}

# Esquemas del cuerpo del request: pisan lo que se infiere del ejemplo de Postman.
VALID_UNTIL = described(
    DATETIME,
    "Vencimiento absoluto, a futuro, que pisa el `validity_period` del esquema. Omitilo para usar el del "
    "esquema: **`null` se rechaza**.",
)

REQUEST_SCHEMAS = {
    "createSchema": obj(
        {
            "schema_id": described(
                {"type": "string"},
                "Tu identificador estable, único en el workspace. Para `mso_mdoc`, `^[a-z0-9][a-z0-9_-]*$`.",
            ),
            "credential_type": SCHEMA_PROPS["credential_type"],
            "name": SCHEMA_PROPS["name"],
            "claims": {
                "type": "array",
                "items": ref("ClaimDefinition"),
                "description": "Los claims. Un claim `attachment` solo va en `vc+sd-jwt`, es `disclosable` y hay uno por esquema.",
            },
            "validity_period": described(
                SCHEMA_PROPS["validity_period"],
                "`1y`, `6m`, `30d`, o `null` para que lo emitido no venza. **La clave tiene que estar:** omitirla es un `422`.",
            ),
            "kind": described(
                {"type": "string", "enum": ["credential", "document"], "default": "credential"},
                "Los de kind `document` alimentan `POST /issuer/documents`.",
            ),
            "format": described(
                {"type": "string", "enum": ["vc+sd-jwt", "mso_mdoc"], "default": "vc+sd-jwt"},
                "`mso_mdoc` solo con `kind: credential`. **Inmutable de por vida.**",
            ),
            "doc_type": described(
                {"type": "string"},
                "Solo `mso_mdoc`, en DNS inverso (p. ej. `org.iso.18013.5.1.mDL`). Exige un document signer "
                "registrado. Si lo omitís, se genera.",
            ),
            "namespace": described(
                {"type": "string"},
                "Solo `mso_mdoc`, en DNS inverso: el namespace de los elementos, cuando difiere del docType.",
            ),
        },
        required=["schema_id", "credential_type", "name", "claims", "validity_period"],
    ),
    "createCredentialOffer": obj(
        {
            "schema_id": described(
                {"type": "string"},
                "El slug de un esquema de `kind: credential` en estado `registered`; se usa su última versión.",
            ),
            "claims": described(
                {"type": "object", "additionalProperties": True},
                "Valores `key` → valor, con todos los claims `required` presentes. En `mso_mdoc` van en "
                "estructura plana y tienen que respetar el tipo declarado.",
            ),
            "valid_until": VALID_UNTIL,
        },
        required=["schema_id"],
    ),
    "createVerification": obj({"dcql_query": ref("DcqlQuery")}, required=["dcql_query"]),
    "issueDocument": obj(
        {
            "schema_id": described(
                {"type": "string"},
                "El `schema_id` de un esquema de `kind: document` (no el UUID). Se usa su última versión.",
            ),
            "claims": described(
                {"type": "object", "additionalProperties": True},
                "Un par `key: valor` por claim. Las claves que el esquema no declara se descartan antes de "
                "firmar, y los valores se firman tal como los mandás: `\"42\"` y `42` son documentos distintos.",
            ),
            "visibility": {"type": "string", "enum": ["public", "private"], "default": "private"},
            "valid_until": described(
                DATETIME, "A futuro. Se firma como `exp` y pisa el `validity_period` del esquema. **`null` se rechaza.**"
            ),
        },
        required=["schema_id"],
    ),
}

# --------------------------------------------------------------------------
# Operaciones que no están en las colecciones
# --------------------------------------------------------------------------


def path_param(name):
    return {"name": name, "in": "path", "required": True, **PARAMS[name]}


def json_body(schema, example):
    return {"required": True, "content": {"application/json": {"schema": schema, "example": example}}}


DESIGN_BODY = obj(
    {
        "name": described({"type": "string"}, "Nombre para mostrar."),
        "description": {"type": "string"},
        "display": obj(DISPLAY_PROPS, description="La cara de la tarjeta. Obligatorio al crear."),
        "styles": obj(STYLES_PROPS, description="El aspecto. Obligatorio al crear."),
        "back": obj(
            {"display": obj(DISPLAY_PROPS), "styles": obj(STYLES_PROPS)},
            description="El dorso de la tarjeta, con las mismas reglas.",
        ),
    },
    required=["name"],
)

EXTRA = {
    ("put", "/api/v1/issuer/schemas/{schemaId}"): {
        "operationId": "updateSchema",
        "summary": "Revisar esquema (nueva versión)",
        "description": (
            "Agrega una **versión nueva**. Las anteriores, y todo lo emitido con ellas, quedan como están.\n\n"
            "`schema_id`, `credential_type`, `kind`, `format`, `doc_type` y `namespace` no se pueden cambiar: "
            "si van en el body, se ignoran. `base_version` es control de concurrencia optimista: si alguien "
            "publicó una versión más nueva, la llamada responde `409`."
        ),
        "tag": "schemas",
        "parameters": [path_param("schemaId")],
        "requestBody": json_body(
            obj(
                {
                    "name": described({"type": "string"}, "Nombre para mostrar."),
                    "claims": {
                        "type": "array",
                        "items": ref("ClaimDefinition"),
                        "description": "**La lista completa** de claims nueva, no un parche.",
                    },
                    "validity_period": SCHEMA_PROPS["validity_period"],
                    "base_version": described(
                        {"type": "integer", "minimum": 1},
                        "La versión desde la que empezaste a editar. Tiene que seguir siendo la última.",
                    ),
                },
                required=["name", "claims", "validity_period", "base_version"],
            ),
            {
                "name": "Licencia de Conducir",
                "base_version": 1,
                "validity_period": "2y",
                "claims": SCHEMA_REVISED_EXAMPLE["claims"],
            },
        ),
    },
    ("delete", "/api/v1/issuer/schemas/{id}"): {
        "operationId": "deleteSchema",
        "summary": "Borrar esquema",
        "description": (
            "Borra **todas las versiones** del esquema al que pertenece la fila indicada, de forma atómica. "
            "Se rechaza si cualquiera de sus versiones tiene una oferta o una credencial emitida."
        ),
        "tag": "schemas",
        "parameters": [path_param("id")],
    },
    ("put", "/api/v1/issuer/schemas/{schemaId}/design"): {
        "operationId": "putSchemaDesign",
        "summary": "Crear o reemplazar el diseño",
        "description": (
            "Define cómo se dibuja la credencial en la wallet. Actúa siempre sobre la última versión del "
            "esquema. **No es un parche:** lo que no mandás, no queda.\n\n"
            "Un mapping tiene exactamente uno de `text` (un literal) y `path` (`[\"$.<claim_key>\"]`). "
            "No aplica a esquemas de kind `document`."
        ),
        "tag": "schemas",
        "parameters": [path_param("schemaId")],
        "requestBody": json_body(
            DESIGN_BODY,
            {
                "name": "Licencia de Conducir",
                "description": "La licencia que lleva el ciudadano",
                "display": {
                    "title": {"text": "Licencia de Conducir"},
                    "subtitle": {"path": ["$.full_name"], "fallback": "Titular"},
                    "properties": [{"label": "N° de licencia", "path": ["$.licence_number"]}],
                },
                "styles": {"background": {"color": "#112233"}, "text": {"color": "#ffffff"}},
            },
        ),
    },
    ("get", "/api/v1/issuer/schemas/{schemaId}/design"): {
        "operationId": "getSchemaDesign",
        "summary": "Consultar el diseño",
        "description": "El diseño asociado a la última versión del esquema.",
        "tag": "schemas",
        "parameters": [path_param("schemaId")],
    },
    ("delete", "/api/v1/issuer/schemas/{schemaId}/design"): {
        "operationId": "deleteSchemaDesign",
        "summary": "Borrar el diseño",
        "description": "Borra el diseño del esquema. Las credenciales ya emitidas no cambian.",
        "tag": "schemas",
        "parameters": [path_param("schemaId")],
    },
    ("get", "/api/v1/documents/{documentId}/page"): {
        "operationId": "getPublicDocumentPage",
        "summary": "Obtener documento (página HTML)",
        "description": (
            "El documento dibujado como una hoja A4 lista para imprimir. Igual que la versión JSON: un "
            "documento público solo necesita el id; uno privado exige una sesión del dashboard."
        ),
        "tag": "documents",
        "parameters": [
            path_param("documentId"),
            {
                "name": "print",
                "in": "query",
                "required": False,
                "description": "`1` o `true` abre el diálogo de impresión al cargar: de ahí sale el PDF.",
                "schema": {"type": "string", "enum": ["1", "true"]},
            },
        ],
    },
}
