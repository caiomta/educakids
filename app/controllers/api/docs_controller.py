"""
Controller for serving the OpenAPI 3.0.3 specification and the interactive Swagger UI
documentation for the EducaKids API.
"""

from pathlib import Path

from flask import Response, render_template, url_for

from app.controllers.blueprints import api

OPENAPI_SPEC_PATH = Path(__file__).resolve().parent / "openapi.json"


@api.get("/openapi.json")
def openapi_spec():
    """
    GET endpoint to serve the OpenAPI 3.0.3 JSON specification.

    :return: The OpenAPI specification document with application/json content type.
    """

    spec_content = OPENAPI_SPEC_PATH.read_text(encoding="utf-8")
    return Response(spec_content, mimetype="application/json")


@api.get("/docs")
def swagger_ui():
    """
    GET endpoint to render the interactive Swagger UI page for the API documentation.

    :return: Rendered HTML page loading the OpenAPI specification.
    """

    return render_template("swagger-ui.html", spec_url=url_for("api.openapi_spec"))
