"""Tests for jlynn_website.web — Flask routes and application factory."""

import pytest
from flask.testing import FlaskClient

from jlynn_website.web import create_app


@pytest.fixture()
def client() -> FlaskClient:
    """Return a test client for the Flask app."""
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


class TestIndex:
    """Tests for GET /."""

    def test_returns_200(self, client: FlaskClient) -> None:
        """Home page should respond with HTTP 200."""
        response = client.get("/")
        assert response.status_code == 200

    def test_content_type_is_html(self, client: FlaskClient) -> None:
        """Home page should be served as HTML."""
        response = client.get("/")
        assert "text/html" in response.content_type

    def test_page_contains_therapist_name(self, client: FlaskClient) -> None:
        """Page should mention the therapist's full name and credential."""
        body = response_text(client.get("/"))
        assert "Jennifer Lynn" in body
        assert "LCSW" in body

    def test_page_contains_nav_links(self, client: FlaskClient) -> None:
        """Page should include navigation anchor links for all major sections."""
        body = response_text(client.get("/"))
        anchors = ("#about", "#classes", "#resources", "#presentations", "#schedule", "#contact")
        for anchor in anchors:
            assert anchor in body, f"Expected anchor {anchor!r} in page"

    def test_page_contains_contact_form(self, client: FlaskClient) -> None:
        """Page should contain a contact form element."""
        body = response_text(client.get("/"))
        assert 'id="contact-form"' in body

    def test_page_contains_thank_you_element(self, client: FlaskClient) -> None:
        """Page should include the hidden thank-you element used by JavaScript."""
        body = response_text(client.get("/"))
        assert 'id="contact-thanks"' in body

    def test_page_references_stylesheet(self, client: FlaskClient) -> None:
        """Page should link to the site stylesheet."""
        body = response_text(client.get("/"))
        assert "style.css" in body

    def test_page_references_javascript(self, client: FlaskClient) -> None:
        """Page should include the main JavaScript bundle."""
        body = response_text(client.get("/"))
        assert "main.js" in body

    def test_sections_present(self, client: FlaskClient) -> None:
        """All expected section IDs should appear in the rendered HTML."""
        body = response_text(client.get("/"))
        sections = ("hero", "about", "classes", "resources", "presentations", "schedule", "contact")
        for section_id in sections:
            assert f'id="{section_id}"' in body, f"Expected section id={section_id!r}"


class TestStaticAssets:
    """Tests for static file serving."""

    def test_css_served(self, client: FlaskClient) -> None:
        """CSS file should be accessible at its static URL."""
        response = client.get("/static/css/style.css")
        assert response.status_code == 200
        assert "text/css" in response.content_type

    def test_js_served(self, client: FlaskClient) -> None:
        """JS file should be accessible at its static URL."""
        response = client.get("/static/js/main.js")
        assert response.status_code == 200
        assert "javascript" in response.content_type


class TestCreateApp:
    """Tests for the application factory."""

    def test_returns_flask_app(self) -> None:
        """create_app() should return a Flask application instance."""
        from flask import Flask

        app = create_app()
        assert isinstance(app, Flask)

    def test_index_route_registered(self) -> None:
        """The '/' route should be registered on the returned app."""
        app = create_app()
        rules = [rule.rule for rule in app.url_map.iter_rules()]
        assert "/" in rules


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def response_text(response: object) -> str:
    """Decode a Flask test response to a plain string."""
    return response.data.decode("utf-8")  # type: ignore[attr-defined]
