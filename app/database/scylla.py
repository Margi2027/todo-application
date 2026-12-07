#from cassandra.cluster import Cluster
#from app.core.config import settings

#cluster = Cluster([settings.SCYLLA_HOST])

#session = cluster.connect()


#def initialize_database():

#    session.set_keyspace(
#        settings.SCYLLA_KEYSPACE
#    )

#    session.execute("""
#    CREATE TABLE IF NOT EXISTS todos(
#        id UUID PRIMARY KEY,
#        title TEXT,
#        description TEXT,
#        completed BOOLEAN,
#        created_at TIMESTAMP
#    )
#    """)

#    print("Scylla table ready")


import time

from cassandra.cluster import Cluster
from app.core.config import settings


def create_session():

    for attempt in range(30):

        try:

            print(
                f"Connecting to ScyllaDB (attempt {attempt+1})"
            )

            cluster = Cluster(
                [settings.SCYLLA_HOST]
            )

            session = cluster.connect()

            print(
                "Connected to ScyllaDB"
            )

            return session

        except Exception as e:

            print(
                f"Connection failed: {e}"
            )

            time.sleep(5)

    raise Exception(
        "Unable to connect to ScyllaDB"
    )


session = create_session()


def initialize_database():

    try:

        session.execute(f"""
        CREATE KEYSPACE IF NOT EXISTS
        {settings.SCYLLA_KEYSPACE}
        WITH REPLICATION = {{
          'class': 'NetworkTopologyStrategy',
          'replication_factor': 1
        }}
        """)

        session.set_keyspace(
            settings.SCYLLA_KEYSPACE
        )

        session.execute("""
        CREATE TABLE IF NOT EXISTS todos(
            id UUID PRIMARY KEY,
            title TEXT,
            description TEXT,
            completed BOOLEAN,
            created_at TIMESTAMP
        )
        """)

        print("Scylla table ready")

    except Exception as e:

        print(
            f"Database initialization error: {e}"
        )
        raise
