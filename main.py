from fastapi import FastAPI

app = FastAPI()

trips = []

@app.get("/")
def root():
    return {"message": "Travel App API"}

@app.get("/trips")
def get_trips():
    return trips

@app.post("/trips")
def create_trip(trip: dict):
    trips.append(trip)
    return {"status": "trip added"}