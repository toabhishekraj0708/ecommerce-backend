from pydantic import BaseModel


class UserDTO(BaseModel):

    id: str
    username: str
    name: str
    password: str
    address: str
    language: str
    email: str
    number: str
    
    
        