"""Arma un OpenAPI 3.1 a partir de las colecciones de Postman de sovrahq/id-docs.

Uso: python3 -I build_openapi.py <resources_dir> <out.json>

Las colecciones traen el request pero no las respuestas. Las respuestas, los
objetos que devuelve la API y los endpoints que ninguna colección cubre salen de
`api_responses.py`. Los esquemas del cuerpo del request se infieren del ejemplo.
"""
import json
import os
import re
import runpy
import sys

res, out = sys.argv[1], sys.argv[2]

# Con `python3 -I` el directorio del script no está en sys.path: se carga por ruta.
overlay = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "api_responses.py"))
SCHEMAS, RESPONSES, OVERRIDES = overlay["SCHEMAS"], overlay["RESPONSES"], overlay["OVERRIDES"]
PARAMS, EXTRA, PUBLIC = overlay["PARAMS"], overlay["EXTRA"], overlay["PUBLIC"]
REQUEST_SCHEMAS = overlay["REQUEST_SCHEMAS"]
UNAUTHORIZED, FORBIDDEN = overlay["UNAUTHORIZED"], overlay["FORBIDDEN"]

TAGS = {
    "issuer": ("Credenciales", "Ciclo de vida de emisión de credenciales, acotado al workspace de la API key."),
    "schemas": ("Esquemas", "Creación y consulta de esquemas de credenciales."),
    "verifier": ("Verificaciones", "Sesiones de verificación OID4VP, acotadas al workspace de la API key."),
    "documents": ("Documentos firmados", "Emisión, visibilidad, listado y lectura pública de documentos firmados."),
    "status": ("Listas de estado", "Listas de estado de revocación y suspensión. No requieren autenticación."),
}

OP_IDS = {
    ("post", "/api/v1/issuer/credential-offer"): "createCredentialOffer",
    ("get", "/api/v1/issuer/credentials"): "listCredentials",
    ("get", "/api/v1/issuer/credentials/{credentialId}"): "getCredential",
    ("put", "/api/v1/issuer/credentials/{credentialId}/status/revoked"): "revokeCredential",
    ("put", "/api/v1/issuer/credentials/{credentialId}/status/suspended"): "suspendCredential",
    ("put", "/api/v1/issuer/credentials/{credentialId}/status/issued"): "reactivateCredential",
    ("post", "/api/v1/verifier/verifications"): "createVerification",
    ("get", "/api/v1/verifier/verifications"): "listVerifications",
    ("get", "/api/v1/verifier/verifications/{verificationId}"): "getVerification",
    ("get", "/api/v1/status/{issuerDid}/revocation"): "getRevocationStatusList",
    ("get", "/api/v1/status/{issuerDid}/suspension"): "getSuspensionStatusList",
    ("post", "/api/v1/issuer/schemas"): "createSchema",
    ("get", "/api/v1/issuer/schemas"): "listSchemas",
    ("post", "/api/v1/issuer/documents"): "issueDocument",
    ("put", "/api/v1/issuer/documents/{documentId}/visibility/public"): "makeDocumentPublic",
    ("put", "/api/v1/issuer/documents/{documentId}/visibility/private"): "makeDocumentPrivate",
    ("get", "/api/v1/issuer/documents"): "listDocuments",
    ("get", "/api/v1/documents/{documentId}"): "getPublicDocument",
}


def camel(name):
    parts = name.split("_")
    return parts[0] + "".join(p.capitalize() for p in parts[1:])


def tag_for(path):
    if "/schemas" in path:
        return "schemas"
    if "/documents" in path:
        return "documents"
    if "/status/" in path and "/issuer/" not in path:
        return "status"
    if "/verifier/" in path:
        return "verifier"
    return "issuer"


def infer(value):
    if isinstance(value, bool):
        return {"type": "boolean"}
    if isinstance(value, int):
        return {"type": "integer"}
    if isinstance(value, float):
        return {"type": "number"}
    if isinstance(value, str):
        return {"type": "string"}
    if value is None:
        return {}
    if isinstance(value, list):
        return {"type": "array", "items": infer(value[0]) if value else {}}
    return {"type": "object", "properties": {k: infer(v) for k, v in value.items()}}


def responses_for(op_id):
    """Las respuestas de la operación, más 401/403 si lleva API key, ordenadas por código."""
    responses = dict(RESPONSES[op_id])
    if op_id not in PUBLIC:
        responses.setdefault("401", UNAUTHORIZED)
        responses.setdefault("403", FORBIDDEN)
    return dict(sorted(responses.items()))


def requests(items):
    for it in items:
        if "item" in it:
            yield from requests(it["item"])
        else:
            yield it


paths = {}
skipped = []
collections = [
    "sovra-credenciales.postman_collection.json",
    "sovra-documentos-firmados.postman_collection.json",
    "sovra-mdoc-custom.postman_collection.json",
]
for fname in collections:
    col = json.load(open(os.path.join(res, fname), encoding="utf-8"))
    variables = {v.get("key"): str(v.get("value") or "") for v in col.get("variable", [])}
    for it in requests(col["item"]):
        r = it["request"]
        url = r["url"]
        raw = url["raw"] if isinstance(url, dict) else url
        path = re.sub(r"^\{\{[^}]+\}\}", "", raw).split("?")[0]
        path = re.sub(r"\{\{([^}]+)\}\}", lambda m: "{" + camel(m.group(1)) + "}", path)
        method = r["method"].lower()
        if not path.startswith("/api/v1/"):
            skipped.append(f"{method.upper()} {path}")
            continue
        desc = r.get("description") or ""
        if isinstance(desc, dict):
            desc = desc.get("content", "")
        body = (r.get("body") or {}).get("raw")
        if body:
            # Variables de Postman ({{schemaId}}) -> su valor en la colección, o <schemaId>.
            body = re.sub(r"\{\{([^}]+)\}\}", lambda m: variables.get(m.group(1)) or f"<{m.group(1)}>", body)
        example = None
        if body:
            try:
                example = json.loads(body)
            except ValueError:
                example = None

        op = paths.setdefault(path, {}).get(method)
        if op is None:
            tag = tag_for(path)
            op = {
                "operationId": OP_IDS[(method, path)],
                "summary": it["name"],
                "description": desc,
                "tags": [TAGS[tag][0]],
                "parameters": [
                    {"name": p, "in": "path", "required": True, **PARAMS[p]}
                    for p in re.findall(r"\{([^}]+)\}", path)
                ],
                "responses": responses_for(OP_IDS[(method, path)]),
            }
            op.update(OVERRIDES.get(op["operationId"], {}))
            if isinstance(url, dict):
                for q in url.get("query") or []:
                    param = {
                        "name": q["key"], "in": "query", "required": False,
                        "description": q.get("description") or "",
                        "schema": {"type": "integer" if str(q.get("value", "")).isdigit() else "string"},
                    }
                    param.update(PARAMS.get(q["key"], {}))
                    if q.get("value"):
                        param["example"] = int(q["value"]) if str(q["value"]).isdigit() else q["value"]
                    op["parameters"].append(param)
            if not op["parameters"]:
                del op["parameters"]
            if tag == "status" or (tag == "documents" and "/issuer/" not in path):
                op["security"] = []
            if example is not None:
                op["requestBody"] = {
                    "required": True,
                    "content": {
                        "application/json": {
                            "schema": REQUEST_SCHEMAS.get(op["operationId"]) or infer(example),
                            "examples": {},
                        }
                    },
                }
            paths[path][method] = op
        if example is not None and "requestBody" in op:
            examples = op["requestBody"]["content"]["application/json"]["examples"]
            key = f"ejemplo{len(examples) + 1}"
            examples[key] = {"summary": it["name"], "value": example}

for (method, path), extra in EXTRA.items():
    op = {k: v for k, v in extra.items() if k != "tag"}
    op["tags"] = [TAGS[extra["tag"]][0]]
    op["responses"] = responses_for(op["operationId"])
    if op["operationId"] in PUBLIC:
        op["security"] = []
    paths.setdefault(path, {})[method] = op

documented = {op["operationId"] for item in paths.values() for op in item.values()}
unused = sorted(set(RESPONSES) - documented)
if unused:
    sys.exit(f"api_responses.py tiene respuestas sin operación: {unused}")

spec = {
    "openapi": "3.1.0",
    "info": {
        "title": "Sovra ID API",
        "version": "v1",
        "description": (
            "API servidor-a-servidor de Sovra ID. Las zonas `issuer` y `verifier` se autentican con una "
            "API key de workspace (`Authorization: Bearer sovra_sk_...`).\n\n"
            "**Errores.** Los errores de un endpoint comparten el sobre `{\"error\": \"<código>\", \"details\": …}`: "
            "`error` es un código estable y `details` es opcional. Los errores del framework, que se producen "
            "antes de que el endpoint corra, usan otro: `{\"errors\": {\"detail\": \"Bad Request\"}}` "
            "(`400` cuerpo JSON malformado, `404` ruta inexistente, `406` `Accept` incompatible, `413` cuerpo de "
            "más de 8 MB, `500` error no manejado). Cualquier endpoint con API key puede responder además "
            "`401 invalid_api_key`, `403 workspace_inactive` y `403 organization_inactive`. Un recurso de otro "
            "workspace responde `404`, nunca `403`.\n\n"
            "**Resultados asincrónicos.** Emitir un documento, cambiar el estado de una credencial, crear una "
            "oferta y crear una verificación devuelven antes de que su desenlace sea definitivo: el resultado "
            "llega por webhook.\n\n"
            "Los requests de esta referencia salen de las colecciones de Postman del repositorio "
            "`sovrahq/id-docs`. La especificación en vivo se publica en `GET {baseUrl}/openapi/api`."
        ),
    },
    "servers": [
        {"url": "https://test-api-sovra.flagonsa.com", "description": "Test"},
        {"url": "https://api.sovra.io", "description": "Producción"},
    ],
    "tags": [{"name": n, "description": d} for n, d in TAGS.values()],
    "security": [{"apiKey": []}],
    "paths": paths,
    "components": {
        "schemas": SCHEMAS,
        "securitySchemes": {
            "apiKey": {
                "type": "http",
                "scheme": "bearer",
                "description": "API key de workspace con prefijo `sovra_sk_`. Se crea en el dashboard (Settings → API keys).",
            }
        }
    },
}
with open(out, "w", encoding="utf-8") as f:
    json.dump(spec, f, ensure_ascii=False, indent=2)
n = sum(len(v) for v in paths.values())
print(f"{n} operaciones en {len(paths)} rutas; omitidas: {skipped}")
