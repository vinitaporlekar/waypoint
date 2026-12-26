from waypoint import db


def test_database_connection():
    with db.tx() as conn:
        row = conn.execute("SELECT 1 + 1 AS answer").fetchone()
    assert row["answer"] == 2
