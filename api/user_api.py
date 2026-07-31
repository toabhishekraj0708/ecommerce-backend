from fastapi import APIRouter, Depends, HTTPException, status
from db.database import database
from model.dto.auth_dto import LoginDTO, TokenDTO
from model.dto.user_dto import UserDTO
from service.auth_service import create_access_token, require_authenticated_user
from service.user_service import UserService
from dao.user_repository import UserRepository

user_service = UserService(UserRepository(database))

user = APIRouter(
    prefix="/users",
    tags=['User']
)

# Read all users
@user.get("/", dependencies=[Depends(require_authenticated_user)])
def get_user():
    return user_service.get_all_users()


# Read a specific user

# Create a User
@user.post("/", dependencies=[Depends(require_authenticated_user)])
async def create_user(user_dto:UserDTO):
    return user_service.create_user(user_dto)


@user.post("/login", response_model=TokenDTO)
def login(login_dto: LoginDTO):
    authenticated_user = user_service.verify_user(
        login_dto.username,
        login_dto.password,
    )
    if authenticated_user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return TokenDTO(
        access_token=create_access_token(
            authenticated_user.id,
            authenticated_user.username,
        )
    )


# Update a User
 
