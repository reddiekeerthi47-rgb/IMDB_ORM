from fastapi import (FastAPI,
                     Request)
from sql_session_maker import SessionMaker
from models import IMDB

app=FastAPI()
session=SessionMaker().get_session()

@app.put("/insert-data-into-db")
async def insert_data_into_db(requst:Request):
    _data=await request.json()
    session_obj=session()
    for rec in _data:

        session_obj.add(IMDB(
            IMDB_id=rec["_id"],
            genre=str(rec.get("genre")),
            director=rec.get("director"),        
            name=rec.get("name"),
            imdb_score=rec.get("imdb_score"),
            popularity=rec.get("99popularity"),
            awards_won=rec.get("awards_won"),
            runtime_minutes=rec.get("runtime_minutes")            
        ))
        session_obj.commit()
    session_obj.close()
    return {'message':"sucesss"}

if __name__=="__main__":
    app.run(debug=True)

