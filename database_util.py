class Database:
    def __init__(self, conn):
        """
        Initializes the Database class with a connection.

        Parameters:
        conn : Connection to the Oracle database.
        """
        self.conn = conn

    def get_table_names(self):
        """
        Retrieves the names of all tables accessible to the current user in the database.
        
        Returns:
        List of table names.
        """
        query = "SELECT table_name FROM user_tables"  # Retrieves all tables accessible to the current user
        return [table[0] for table in self.execute(query)]

    def get_column_names(self, table_name):
        """
        Retrieves the names of all columns for a given table accessible by the user.
        
        Parameters:
        table_name : Name of the table.
        
        Returns:
        List of column names.
        """
        query = f"SELECT column_name FROM user_tab_columns WHERE table_name = '{table_name.upper()}'"
        return [column[0] for column in self.execute(query)]

    def get_column_specs(self, table_name):
        """
        Retrieves specifications of all columns for a given table including data type.
        
        Parameters:
        table_name : Name of the table.
        
        Returns:
        List of column specifications.
        """
        query = f"""
        SELECT column_name, data_type
        FROM user_tab_columns 
        WHERE table_name = '{table_name.upper()}'
        """
        return [spec for spec in self.execute(query)]

    def get_foreign_keys(self, table_name):
        """
        Retrieves all foreign keys for a given table accessible by the user.
        
        Parameters:
        table_name : Name of the table.
        
        Returns:
        List of foreign keys.
        """
        query = f"""
        SELECT a.constraint_name, a.column_name, b.table_name AS referenced_table_name, b.column_name AS referenced_column_name
        FROM user_cons_columns a
        JOIN user_constraints c ON a.constraint_name = c.constraint_name
        JOIN user_cons_columns b ON c.r_constraint_name = b.constraint_name
        WHERE c.constraint_type = 'R' AND a.table_name = '{table_name.upper()}'
        """
        return [key for key in self.execute(query)]

    def get_database_info(self):
        """
        Compiles comprehensive database information including table structures, column details, and foreign keys.
        
        Returns:
        Comprehensive list of database metadata.
        """
        database_info = []
        for table_name in self.get_table_names():
            database_info.append({
                "table_name": table_name,
                "column_names": self.get_column_names(table_name),
                "column_specs": self.get_column_specs(table_name),
                "foreign_keys": self.get_foreign_keys(table_name)
            })
        return database_info

    def execute(self, query):
        """
        Executes a SQL query and returns the results.
        
        Parameters:
        query : SQL query string.
        
        Returns:
        Results of the query execution.
        """
        cursor = self.conn.cursor()
        cursor.execute(query)
        results = cursor.fetchall()
        cursor.close()
        return results

    def close(self):
        """
        Closes the database connection.
        """
        if self.conn:
            self.conn.close()
