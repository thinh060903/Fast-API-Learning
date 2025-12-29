from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
import database, models, token_service # Bỏ dấu ..
from hashing import Hash # Bỏ dấu ..
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm # Thêm Security tools


router = APIRouter(
    tags = ['Authentication']
)

get_db = database.get_db

@router.post('/login')
def login(request:OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == request.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Invalid Credentials")
    if not Hash.verify(str(user.password), request.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Incorrect password")
 
    access_token = token_service.create_access_token(
        data={"sub": user.email}
    )
    return {"access_token":access_token, "token_type":"bearer"}