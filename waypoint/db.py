import os
from contextlib import contextmanager

from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool

# The database address: postgresql://user:password@host:port/database
DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "postgresql://waypoint:waypoint@localhost:5432/waypoint",
)

# Keeps a few connections open and reuses them (faster than reconnecting every time)
pool = ConnectionPool(
    DATABASE_URL,
    min_size=1,
    max_size=10,
    kwargs={"row_factory": dict_row},  # results come back as dictionaries
    open=True,
)


@contextmanager
def tx():
    """One transaction: saves everything if it works, undoes everything if there's an error."""
    with pool.connection() as conn:
        with conn.transaction():
            yield conn