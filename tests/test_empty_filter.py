from itertools import product
from pathlib import Path

from streamlit.testing.v1 import AppTest

APP_PATH = Path(__file__).resolve().parents[1] / "app.py"


def _combo_with_no_customers(df):
    present = set(zip(df["job"], df["education"], df["contact"], df["poutcome"]))
    all_combos = product(
        df["job"].unique(), df["education"].unique(),
        df["contact"].unique(), df["poutcome"].unique(),
    )
    return next(c for c in all_combos if c not in present)


def test_empty_filter_shows_message_and_no_nan(df):
    job, edu, contact, pout = _combo_with_no_customers(df)
    at = AppTest.from_file(APP_PATH, default_timeout=30).run()
    at.sidebar.selectbox[0].set_value(job)      # 1. Job
    at.sidebar.selectbox[2].set_value(edu)      # 3. Education
    at.sidebar.selectbox[3].set_value(contact)  # 4. Contact method
    at.sidebar.selectbox[4].set_value(pout)     # 5. Previous outcome
    at.run()

    assert not at.exception
    assert not at.error  # app.py catches errors and shows st.error instead
    assert any("No customers match these filters" in i.value for i in at.info)
    assert not any("nan" in m.value.lower() for m in at.metric)