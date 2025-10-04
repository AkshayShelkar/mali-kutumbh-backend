# from fastapi import FastAPI, APIRouter
# from config import collection
# from database.schema import People
# app = FastAPI()
# router = APIRouter()

# app.include_router(router)


# # @router.get('/')
# # async def getFullList():
# #     return

# @router.post("/create", response_model=People,description='Create entry for new person')
# async def createentery(request:People):


# # @app.get("/")
# # async def homepage():
# #     return { 'Message' : 'Hello Akshay'}


from fastapi import FastAPI, APIRouter, HTTPException
from config import collection
from database.schema import People
from datetime import datetime
from fastapi.encoders import jsonable_encoder

app = FastAPI()


router = APIRouter()


@router.post("/create", response_model=People, description="Create entry for new person")
async def create_entry(request: People):
    last = collection.find_one(sort=[("id", -1)])
    new_id = (last["id"] + 1) if last else 1

    if request.Phone and collection.find_one({"Phone": request.Phone}):
        raise HTTPException(status_code=400, detail="Phone already exists")

    data = jsonable_encoder(request)
    data["id"] = new_id
    data["CreatedOn"] = datetime.utcnow()

    result = collection.insert_one(data)
    if not result.inserted_id:
        raise HTTPException(status_code=500, detail="Insert failed")

    return data


@router.get("/", description="List all people")
async def get_all():
    return list(collection.find({}, {"_id": 0}))


app.include_router(router)

