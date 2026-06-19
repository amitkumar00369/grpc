from fastapi import FastAPI

import grpc

import user_pb2
import user_pb2_grpc

app = FastAPI()

print("hellllllo")
@app.get("/users/{id}")
def get_user(id: int):

    channel = grpc.insecure_channel(
        "localhost:50051"
    )

    stub = user_pb2_grpc.UserServiceStub(
        channel
    )

    response = stub.GetUser(
        user_pb2.GetUserRequest(id=id)
    )

    return {
        "id": response.id,
        "name": response.name,
        "email": response.email
    }