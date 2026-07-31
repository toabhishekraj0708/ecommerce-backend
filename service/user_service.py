
import bcrypt
import uuid
from dao.user_repository import UserRepository
from model.dto.user_dto import UserDTO
from model.user import User


class UserService:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def create_user_with_fields(
        self,
        username,
        password,
        name,
        address,
        language,
        email,
        number
    ):
       
    
        user_id = str(uuid.uuid4())
        hashed_password = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")
        user_data = User(
            id=user_id,
            name=name,
            username=username,
            password=hashed_password,
            address=address,
            language=language,
            email=email,
            number=number

        )
        return self.user_repository.create_user(user_data)

    def create_user(self,user_dto:UserDTO):
        return self.create_user_with_fields(
            user_dto.username,
            user_dto.password,
            user_dto.name,
            user_dto.address,
            user_dto.language,
            user_dto.email,
            user_dto.number )

    def update_user_with_fields(
        self,
        user_id,
        username,
        password,
        name,
        address,
        language,
        email,
        number
    ):
        user_data = User(
            id=user_id,
            name=name,
            username=username,
            password=password,
            address=address,
            language=language,
            email=email,
            number=number
        )

        return self.user_repository.update_user(
            user_id,
            user_data
        )
    
    def update_user(self,user_dto:UserDTO):
        return self.update_user_with_fields(
           user_dto.user_id,
        user_dto.username,
        user_dto.password,
        user_dto.name,
        user_dto.address,
        user_dto.language,
        user_dto.email,
        user_dto.number
 )
    


    def delete_user(self, user_id):
        return self.user_repository.delete_user(user_id)
    

    def get_user_by_num(self, number):
        return self.user_repository.get_user_by_num(number)

    def get_all_users(self):
        return self.user_repository.get_all_users()

    def get_user_by_username(self, username):
        return self.user_repository.get_user_by_username(username)

    def get_user_by_id(self, user_id):
        return self.user_repository.get_user_by_id(user_id)
    
    def get_user_by_email(self, email):
        return self.user_repository.get_user_by_email(email)

    def verify_user(self, username, password):
        user = self.user_repository.get_user_by_username(username)

        if user is None:
            return None

        try:
            password_matches = bcrypt.checkpw(
                password.encode("utf-8"),
                user.password.encode("utf-8")
            )
        except ValueError:
            # Older rows may contain passwords that are not valid bcrypt hashes.
            return None

        return user if password_matches else None
    




