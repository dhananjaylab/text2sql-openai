def get_basic_table_details(cursor):
    query = """
    SELECT 
        utc.table_name,         
        utc.column_name,        
        utc.data_type,          
        ucc.comments            
    FROM 
        user_tab_columns utc   
    LEFT JOIN 
        user_col_comments ucc  
    ON 
        utc.table_name = ucc.table_name AND 
        utc.column_name = ucc.column_name
    ORDER BY 
        utc.table_name, utc.column_name    
    """
    cursor.execute(query)
    return cursor.fetchall()

def get_foreign_key_info(cursor):
    query = """
    SELECT ac.table_name,
        ac.constraint_name AS foreign_key,
        ac.r_constraint_name AS referenced_constraint,
        atc.table_name AS referred_table,
        LISTAGG(SUBSTR(atc2.column_name, 1, 15), ', ') WITHIN GROUP (ORDER BY atc2.position) AS referred_columns
    FROM all_constraints ac
    JOIN all_constraints atc ON ac.r_constraint_name = atc.constraint_name AND atc.owner = ac.owner
    LEFT JOIN all_cons_columns atc2 ON atc2.constraint_name = atc.constraint_name AND atc2.owner = atc.owner
    WHERE ac.constraint_type = 'R' AND ac.owner = USER
    GROUP BY ac.table_name, ac.constraint_name, ac.r_constraint_name, atc.table_name
    ORDER BY ac.table_name, ac.constraint_name
    """
    cursor.execute(query)
    return cursor.fetchall()