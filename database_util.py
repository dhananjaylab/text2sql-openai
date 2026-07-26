from uuid import uuid4
import pandas as pd
from pathlib import Path
import oracledb
from fastapi import HTTPException
from build_index import create_faiss_index
from database_schema import get_basic_table_details, get_foreign_key_info
current_directory = Path(__file__).parent

class DatabaseIndexing:
    def __init__(self, conn):
        """
        Initializes the Database class with a connection.
        Raises HTTPException if the connection is not established.

        Parameters:
        conn : Connection to the Oracle database.
        """
        if not conn:
            raise HTTPException(status_code=500, detail="Failed to establish a connection to the database.")
        self.conn = conn

    def close_connection(self):
        """
        Closes the database connection if it is open.
        """
        if self.conn:
            try:
                self.conn.close()
            except oracledb.DatabaseError as e:
                raise HTTPException(status_code=500, detail=f"Failed to close the database connection: {str(e)}")
            finally:
                self.conn = None

    def switch_connection(self, new_conn):
        """
        Switches the current database connection to a new one.
        Closes the existing connection if it is open before switching.

        Parameters:
        new_conn : New connection to an Oracle database.
        """
        self.close_connection()
        if not new_conn:
            raise HTTPException(status_code=500, detail="Failed to establish a new connection to the database.")
        self.conn = new_conn
    
    def create_vectors(self,filename):
        create_faiss_index(filename,"text_combined")

    def get_database_info(self):
        self.unique_id = str(uuid4()).replace("-", "_")
        cursor = self.conn.cursor()
        tables_and_columns = get_basic_table_details(cursor)
        df = pd.DataFrame(tables_and_columns, columns=['table_name', 'column_name', 'data_type', 'comments'])
        filename_t = 'csvs/tables_' + self.unique_id + '.csv'
        df.to_csv(filename_t, index=False)
        
        foreign_keys = get_foreign_key_info(cursor)
        df = pd.DataFrame(foreign_keys, columns=['table_name', 'foreign_key', 'foreign_key_details', 'referred_table', 'referred_columns'])
        filename_fk = 'csvs/foreign_keys_' + self.unique_id + '.csv'
        df.to_csv(filename_fk, index=False)

        fk_df = pd.read_csv(filename_fk)
        table_df = pd.read_csv(filename_t)

        # Merge the dataframes on 'table_name'
        combined_df = pd.merge(table_df, fk_df, on="table_name", how="outer")

        # Define a function to combine columns with their names
        def combine_columns_with_names(row):
            return (
                f"table_name: {row['table_name']}, "
                f"column_name: {row['column_name']}, "
                f"data_type: {row['data_type']}, "
                f"comments: {row['comments']}, "
                f"foreign_key: {row['foreign_key']}, "
                f"foreign_key_details: {row['foreign_key_details']}, "
                f"referred_table: {row['referred_table']}, "
                f"referred_columns: {row['referred_columns']}"
            )

        # Apply the function to each row to create the combined text
        combined_df['text_combined'] = combined_df.apply(combine_columns_with_names, axis=1)

        # Display the first item in the combined text column to verify the output
        filename_comb = 'csvs/conb_text_' + self.unique_id + '.csv'
        combined_df.to_csv(filename_comb,index=False)

        # self.create_vectors(filename_comb, "./index/tables_" + self.unique_id)
        self.create_vectors(filename_comb)

        cursor.close()
        self.conn.close()
        return self.unique_id