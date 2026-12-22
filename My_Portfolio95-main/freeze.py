from flask_frozen import Freezer

from app import app


# Export static files and the homepage. The homepage links to a POST-only
# contact endpoint, so template links must not become export targets.
freezer = Freezer(app, with_no_argument_rules=False, log_url_for=False)


@freezer.register_generator
def portfolio_pages():
    yield "/"


if __name__ == "__main__":
    freezer.freeze()
