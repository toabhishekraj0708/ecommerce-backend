import _sqlite3
import sqlite3
from model.user import User
class UserRepository:
    def __init__(self, db:sqlite3.Connection):
        self.db = db

    def create_user(self, user_data):
        cursor = self.db.cursor()
        cursor.execute("""
            INSERT INTO user_details
            (id, name, username, password, address, language, email, number)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                user_data.id,
                user_data.name,
                user_data.username,
                user_data.password,
                user_data.address,
                user_data.language,
                user_data.email,
                user_data.number
            )
        )
        self.db.commit()


    def update_user(self, user_id, user_data):
        cursor = self.db.cursor()
        cursor.execute("""
            UPDATE user_details
            SET name = ?, username = ?, password = ?, address = ?, language = ?, email = ?, number = ?
            WHERE id = ?
            """,
            (
                user_data.name,
                user_data.username,
                user_data.password,
                user_data.address,
                user_data.language,
                user_data.email,
                user_data.number,
                user_id
            )
        )
        self.db.commit()



    def delete_user(self, user_id):
       cursor = self.db.cursor()

       cursor.execute(
        "DELETE FROM user_details WHERE id = ?",
        (user_id,)
    )

       self.db.commit()

       return cursor.rowcount



    def get_user_by_num(self, number):
     cursor = self.db.cursor()

     cursor.execute(
        "SELECT * FROM user_details WHERE number = ?",
        (number,)
    )

     row = cursor.fetchone()

     if row:
        return User(
            id=row[0],
            name=row[1],
            username=row[2],
            password=row[3],
            address=row[4],
            language=row[5],
            email=row[6],
            number=row[7]
        )
     return None
    


    def get_all_users(self):
        cursor = self.db.cursor()
        cursor.execute("SELECT * FROM user_details")
        rows = cursor.fetchall()
        users = []
        for row in rows:
            user_data = User(row[0],row[1], row[2], row[3], row[4], row[5], row[6], row[7])
            users.append(user_data)
        return users
    


    def verify_username(self, username):
        cursor = self.db.cursor()
        cursor.execute("SELECT * FROM user_details WHERE username = ?", (username,))
        row = cursor.fetchone()

        if row:
         return User(
            id=row[0],
            name=row[1],
            username=row[2],
            password=row[3],
            address=row[4],
            language=row[5],
            email=row[6],
            number=row[7]
        )
        return None

    def get_user_by_username(self,username):
        cursor = self.db.cursor()
        cursor.execute("SELECT * FROM user_details WHERE username = ?", (username,))
        row = cursor.fetchone()
        if row:
            return User(row[0],row[1], row[2], row[3], row[4], row[5], row[6], row[7])
        else:
            return None
        


    def get_user_by_id(self,id):
        cursor = self.db.cursor()
        cursor.execute("SELECT * FROM user_details WHERE id = ?", (id,))
        row = cursor.fetchone()
        if row:
            return User(row[0],row[1], row[2], row[3], row[4], row[5], row[6], row[7])
        else:
            return None
        


    def get_user_by_email(self,email):
        cursor = self.db.cursor()
        cursor.execute("SELECT * FROM user_details WHERE email = ?", (email,))
        
        row = cursor.fetchone()

        if row:
         return User(
            id=row[0],
            name=row[1],
            username=row[2],
            password=row[3],
            address=row[4],
            language=row[5],
            email=row[6],
            number=row[7]
        )
        return None
    


   