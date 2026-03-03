from pydantic import BaseModel,EmailStr,field_validator

# Définition d'une classe User qui hérite de BaseModel classe
class User(BaseModel):
    name: str
    #email: str
    email: EmailStr # on va vérifier bien le format email
    account_id: int

# Création d'une instance du modèle User
user = User(
    name = "Salah",
    email = "salah@gmail.com",
    account_id = 12345
)

# Pydantic vérifie le type et accepte la donnée = Données valides
print(user.name)
print(user.email)
print(user.account_id)

#Données invalides car account_id n’est pas un entier
user = User(name = 'Ali', email = 'ali@gmailcom', account_id = 'hello')
print(user)

user = User(name = 'Ali', email = 'ali', account_id = 1234)
print(user)


@field_validator("account_id")
#On va obliger account_id à être positif
def validate_account_id(cls, value):
    if value <= 0:
        raise ValueError(f"account_id must be positive: {value}")
    return value

# Ici account_id est négatif, Pydantic déclenche une erreur
user = User(name = 'Ali', email = 'ali', account_id = -12)
print(user)

# Transformer le model en JSON string
user_json_str = user.model_dump_json()
print(user_json_str)

# Transformer le model en dictionnaire Python
user_json_obj = user.model_dump()
print(user_json_obj)



