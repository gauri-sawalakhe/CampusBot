from pathlib import Path

from streamlit.testing.v1 import AppTest


APP_PATH = Path(__file__).parents[1] / "app.py"


def test_streamlit_app_starts_without_an_faq_dataset():
    app = AppTest.from_file(str(APP_PATH)).run()

    assert not app.exception
    assert any("Welcome to CampusBot" in title.value for title in app.title)
    assert any("No FAQ dataset is connected yet" in info.value for info in app.info)
