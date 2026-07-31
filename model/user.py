class User:
    def __init__(self,id,name, username, password, address, language, email, number):
        self.id = id
        self.name = name
        self.username = username
        self.password = password
        self.address = address
        self.language = language
        self.email = email
        self.number = number
        

    def __str__(self):
            return f"""User(name={self.name},
            id={self.id},
            username={self.username},
            password={self.password},
            address={self.address}, 
            language={self.language}, 
            email={self.email}, 
            number={self.number})"""
    
    
        
      