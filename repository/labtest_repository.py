from config.db_connection import get_cursor


def create(test_name, test_result, test_cost, test_date):
    with get_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO labtest(test_name, test_result, test_cost, test_date) VALUES (%s, %s, %s, %s)",
            (test_name, test_result, test_cost, test_date),
        )


def find_all():
    with get_cursor() as cursor:
        cursor.execute("SELECT * FROM labtest")
        return cursor.fetchall()


def find_by_id(labtest_id):
    with get_cursor() as cursor:
        cursor.execute("SELECT * FROM labtest WHERE id=%s", (labtest_id,))
        return cursor.fetchone()


def update(labtest_id, test_name, test_result, test_cost, test_date):
    with get_cursor(commit=True) as cursor:
        cursor.execute(
            "UPDATE labtest SET test_name=%s, test_result=%s, test_cost=%s, test_date=%s WHERE id=%s",
            (test_name, test_result, test_cost, test_date, labtest_id),
        )


def delete(labtest_id):
    with get_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM labtest WHERE id=%s", (labtest_id,))
