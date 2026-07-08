from fastapi import FastAPI, status, HTTPException
from fastapi.requests import Request 
from fastapi.responses import JSONResponse
from database import Base, engine, data_base 
from model import DiscountModel 
from schema import RespondModelAPI
from typing import cast, Any
from datetime import datetime, timezone
from super_service import delete_soft


get_the_system_time = lambda: datetime.now(timezone.utc).isoformat()

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.exception_handler(HTTPException)
def http_handler_error(request: Request, exc: HTTPException):
    if isinstance(exc.detail, dict):
        detail = cast(dict[str, Any], exc.detail)
        message = detail["message"]
        error = detail["error"]
    else: 
        message = exc.detail
        error = None
    return JSONResponse(
        status_code=exc.status_code,
        content=RespondModelAPI[None](
            status_code=exc.status_code,
            message=message,
            data= None,
            error= error,
            timestamp=get_the_system_time(),
            path=request.url.path
        ).model_dump(mode="json")
    )
    
@app.delete("/discounts/{discount_id}", response_model=RespondModelAPI[None], status_code=status.HTTP_202_ACCEPTED)
def delete_soft_discount(request:Request,discount_id:int,db:data_base):
    check = delete_soft(db, discount_id)
    if check == 400:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "message": "Lỗi không thể xóa với mã đang còn hoạt động !",
                "error": "ERROR CAN'T DELETE THIS"
            }
        )
    if check == 409:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "message": "Lỗi không thể xóa với mã đang ngừng hoạt động",
                "error": "ERROR ! CAN'T DELETE THIS ANYMORE !"
            }
        )
    if not check:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "message": "Lỗi ! Không thể tìm thấy mã discount đó !",
                "error": "NOT FIND THIS DISCOUNT CODE"
            }
        )
    return RespondModelAPI[None](
        status_code=status.HTTP_202_ACCEPTED,
        message="Xóa thành công !",
        data= None,
        error= None,
        timestamp=get_the_system_time(),
        path=request.url.path
    )