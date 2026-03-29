from django.db import connection


def fetch_all_tasks():
    """Retrieve all tasks ordered by ID descending."""
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM tasks ORDER BY id DESC")
        columns = [col[0] for col in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]


def get_task_by_id(task_id):
    """Retrieve a single task by its ID."""
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM tasks WHERE id = %s", [task_id])
        row = cursor.fetchone()
        if not row:
            return None
        columns = [col[0] for col in cursor.description]
        return dict(zip(columns, row))


def create_task(title, description, due_date, status):
    """Insert a new task into the database."""
    with connection.cursor() as cursor:
        cursor.execute(
            """
            INSERT INTO tasks (title, description, due_date, status)
            VALUES (%s, %s, %s, %s)
            """,
            [title, description, due_date, status]
        )


def update_task(task_id, title, description, due_date, status):
    """Update all fields of an existing task."""
    with connection.cursor() as cursor:
        cursor.execute(
            """
            UPDATE tasks
            SET title = %s, description = %s, due_date = %s, status = %s
            WHERE id = %s
            """,
            [title, description, due_date, status, task_id]
        )


def delete_task(task_id):
    """Delete a task from the database by ID."""
    with connection.cursor() as cursor:
        cursor.execute("DELETE FROM tasks WHERE id = %s", [task_id])
        return cursor.rowcount > 0