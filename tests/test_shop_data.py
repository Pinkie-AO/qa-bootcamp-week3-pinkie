import pytest


@pytest.mark.xfail(
    strict=True,
    reason="Known data-quality defect: three orders reference customers that do not exist, identified by the SQL integrity query."
)
def test_every_order_has_a_customer(db):
    query = """
    SELECT o.*
    FROM orders o
    LEFT JOIN customers c ON o.customer_id = c.id
    WHERE c.id IS NULL;
    """

    rows = db.execute(query).fetchall()

    assert rows == []


@pytest.mark.xfail(
    strict=True,
    reason="Known data-quality defect: two customer email addresses have duplicate records, identified by the SQL integrity query."
)
def test_no_duplicate_customer_emails(db):
    query = """
    SELECT email, COUNT(*)
    FROM customers
    GROUP BY email
    HAVING COUNT(*) > 1;
    """

    rows = db.execute(query).fetchall()

    assert rows == []
