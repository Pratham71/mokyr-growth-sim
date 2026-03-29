from pathlib import Path


def test_readme_mentions_mokyr_and_streamlit():
    readme = Path("README.md").read_text(encoding="utf-8")

    assert "Mokyr" in readme
    assert "streamlit run app.py" in readme
