import uuid

from app.database.scylla import session


class TodoRepository:

    def create_todo(self, title, description):

        todo_id = uuid.uuid4()

        session.execute(
            """
            INSERT INTO todos
            (id,title,description,completed,created_at)
            VALUES (%s,%s,%s,%s,toTimestamp(now()))
            """,
            (todo_id, title, description, False)
        )

        return str(todo_id)

    def get_todo(self, todo_id):

        row = session.execute(
            """
            SELECT * FROM todos
            WHERE id=%s
            """,
            (uuid.UUID(todo_id),)
        ).one()

        return row

    def delete_todo(self, todo_id):

        session.execute(
            """
            DELETE FROM todos
            WHERE id=%s
            """,
            (uuid.UUID(todo_id),)
        )

    def get_all_todos(self):

        rows = session.execute(
            "SELECT * FROM todos"
        )

        return rows

    def update_todo(
            self,
            todo_id,
            title,
            description,
            completed):

        session.execute(
            """
            UPDATE todos
            SET title=%s,
                description=%s,
                completed=%s
            WHERE id=%s
            """,
            (
                title,
                description,
                completed,
                uuid.UUID(todo_id)
            )
        )
