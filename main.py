from fastapi import FastAPI,status,HTTPException
from pydantic import BaseModel,Field
import mysql.connector

app = FastAPI(title="example project")

class Details(BaseModel):
    name: str = Field(min_length=1,pattern=r'\S')
    last_name :str = Field(min_length=1,pattern=r'\S')

class UpdateDetails(BaseModel):
    id : int = Field(gt=0)
    name: str | None = Field(min_length=1,pattern=r'\S',default=None)
    last_name :str | None = Field(min_length=1,pattern=r'\S',default=None)

def get_db():
    connection = mysql.connector.connect(
    host = "127.0.0.1",
    port = 3306,
    user = "root",
    database = "example"
    )
    cursor = connection.cursor()
    return connection,cursor

def create_table():
    connection,cursor = get_db()
    sql_quary = """create table if not exists example(
        id int primary key auto_increment,
        name varchar(100) not null,
        last_name varchar(200) unique not null
        );"""
    try:
        cursor.execute('create database if not exists example;')
        cursor.execute('use example;')
        cursor.execute(sql_quary)
        connection.commit()
    except Exception as e:
        print(f"Error:{e}")
    else:
        print("success")
    finally:
        cursor.close()
    
@app.post('/save',status_code=status.HTTP_201_CREATED)
def create_user(details:Details):
    connection,cursor = get_db()
    sql_quary = "insert into example(name,last_name) values (%s,%s);"
    try:
        cursor.execute(sql_quary,(details.name,details.last_name))
        connection.commit()
    except Exception as e:
        print(f"Error:{e}")
    else:
        print("add success")
    finally:
        cursor.close()
        
@app.get('/{id}',status_code=status.HTTP_200_OK)
def get_user_by_id(id:int):
    sql_quary = "select * from example where id = %s"
    connection,cursor = get_db()
    try:
        cursor.execute(sql_quary,(id,))
    except Exception as e:
        print(f"Error:{e}")
    else:
        res = cursor.fetchall()
        if not res:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="user notfound")
        return res
        print("great")
    finally:
        cursor.close()
        
@app.put('/update',status_code=status.HTTP_202_ACCEPTED)
def update_user(details:UpdateDetails):
    details = details.model_dump(exclude_none=True)
    details = dict(details)
    get_user_by_id(details['id'])
    connection,cursor = get_db()
    sql_quary = "update example set "
    id = details['id']
    del details['id']
    for key in details.keys():
        sql_quary+=f"{key}=%s,"
    sql_quary = sql_quary[:len(sql_quary)-1]
    sql_quary += f"where id = {id}"
    try:
        cursor.execute(sql_quary,tuple(details.values()))
        connection.commit()
    except Exception as e:
        print(f"Error:{e}")
    else:
        print("successs")
    finally:
        cursor.close()
          
@app.delete('/delete',status_code=status.HTTP_200_OK)
def delete_user(id:int):
    get_user_by_id(id)
    connection, cursor = get_db()
    sql_quary = "delete from example where id = %s"
    try:
        cursor.execute(sql_quary,(id,))
        connection.commit()
    except Exception as e:
        print(f"Error:{e}")
    else:
        print("damn")
    finally:
        cursor.close()
        

if __name__ == "__main__":
    create_table()
        
        
    
    
    
















"""
build get post put delete from db
"""



