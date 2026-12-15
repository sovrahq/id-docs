# tools

| Script | Entrada | Salida |
|---|---|---|
| `build_openapi.py` | `docs/resources/*.postman_collection.json` + `api_responses.py` | `packages/openapi/openapi.json` |

```sh
npm run openapi   # colecciones de Postman → OpenAPI
```

`build_openapi.py` arma el spec desde las colecciones de Postman, que traen los
requests pero no las respuestas. Todo lo demás sale de `api_responses.py`: las
respuestas de cada operación (éxito y errores, con ejemplos), los objetos que
devuelve la API (`components.schemas`), los esquemas del cuerpo de los requests
principales y los endpoints que ninguna colección cubre (revisar y borrar un
esquema, el diseño, la página HTML de un documento).

Al agregar un endpoint a una colección, sumá su `operationId` en `OP_IDS` y sus
respuestas en `RESPONSES`: sin respuestas, el generador falla. Para contrastar,
la spec en vivo del backend está en `GET {baseUrl}/openapi/api`.
