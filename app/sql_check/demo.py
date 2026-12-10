from sqlalchemy import create_engine
import pymysql


db_config = {
    'host': '15.235.85.18',
    'user': 'root',
    'password': 'actowiz',
}

db_name = 'marriott_vacation'
table_name = f'listing_data'

listing_connection = pymysql.connect(**db_config)
fields = {
    'cal1': 'TEXT',
    'cal2': 'TEXT',
}

cursor = listing_connection.cursor()


cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name};")
column = ["cal1", "cal2"]
values = ["data1", "data2"]

cursor.execute(f"USE {db_name};")
# Construct the field definitions string from the dictionary
fields_str = ", ".join([f"{field} {type}" for field, type in fields.items()])
# SQL query to create the table
create_table_sql = f"""
CREATE TABLE IF NOT EXISTS {table_name} (
id INT AUTO_INCREMENT PRIMARY KEY,
{fields_str}
);
"""
cursor.execute(create_table_sql)
listing_connection.commit()

cursor.execute(f"USE {db_name};")
# Construct the column names and values for the SQL query
columns_str = ", ".join(column)
values_str = ", ".join(["%s"] * len(values))  # For parameterized query
# Construct the insert SQL query
insert_sql = f"""
INSERT INTO {table_name} ({columns_str})
VALUES ({values_str});
"""
# Execute the query with the actual values
cursor.execute(insert_sql, tuple(values))
listing_connection.commit()










