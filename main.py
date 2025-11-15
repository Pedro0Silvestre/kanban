from core.database import Base,engine
from models.user import User
 
Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    print("Tabelas criadas no banco de dados!")