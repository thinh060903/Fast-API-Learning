from fastapi import FastAPI
import models  # Không có dấu chấm
from database import engine  # Không có dấu chấm
from routers import blog, user, authentication  # Không có dấu chấm

app = FastAPI()

# Tạo database tables (SQLAlchemy)
models.Base.metadata.create_all(engine)

# Đăng ký các Router từ thư mục routers
app.include_router(authentication.router)
app.include_router(blog.router)
app.include_router(user.router)