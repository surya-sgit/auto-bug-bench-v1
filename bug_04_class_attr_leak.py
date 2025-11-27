class ConnectionPool:
    connections = [] # BUG: Shared class attribute
    def __init__(self, db_name):
        self.db_name = db_name
    def add_connection(self, conn_id):
        self.connections.append(conn_id)