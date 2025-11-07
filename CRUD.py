import sqlite3
from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
conn = sqlite3.connect("test1.db",check_same_thread=False)
cursor=conn.cursor()
# cursor.execute('''
#     create table if not exists items(
#         item_id integer primary key autoincrement,
#         item_name text not null,
#         description text
#     )
# ''')
# conn.commit()

app = FastAPI()

class item(BaseModel):
    name:str
    des:str

@app.post('/item/create')
def item_insert(i:item):
    try:
        conn.execute("insert into items(item_name,description) values(?,?)", (i.name, i.des))
        conn.commit()
        return {"Message": "Item received successfully"}
    except Exception as e:
        raise HTTPException(status_code=400,detail=f"Unable to store {e}")

@app.get('/item/read')
def item_read():
    try:
        cursor.execute("select * from items")
        result = cursor.fetchall()
        return [{"id":r[0],"item_name":r[1],"description":r[2]} for r in result]
    except Exception as e:
        raise HTTPException(status_code=400,detail=f"Unable to read {e}")

@app.get('/item/readone/{name}')
def read_one(name : str):
    try:
        cursor.execute("select * from items where item_name = ?",(name,))
        row = cursor.fetchone()
        if row is None:
            raise HTTPException(status_code=404,detail="Item not found")
        return {"id":row[0],"item_name":row[1],"description":row[2]}
    except Exception as e:
        raise HTTPException(status_code=400,detail=f"Unable to read {e}")

@app.put('/item/update/{item_id}')
def update(item_id:int,i:item):
    try:
        cursor.execute("update items set item_name = ?, description = ? where item_id = ?",(i.name,i.des,item_id))
        conn.commit()
        return {'Message':"Item updated successfully"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Unable to update {e}")

@app.delete('/item/delete/{name}')
def delete_item(name : str):
    try:
        cursor.execute("delete from items where item_name = ?",(name,))
        conn.commit()
        return {"Message":"Item deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Unable to delete {e}")