from fastapi import FastAPI, status, HTTPException, Request
from fastapi.responses import JSONResponse

from data import promo_codes_db
from schemas import PromoPublic
from response_utils import build_envelope

app = FastAPI()


@app.exception_handler(HTTPException)
def http_exception_handler(request: Request, exc: HTTPException):
    envelope = build_envelope(
        status_code=exc.status_code,
        message=exc.detail,
        data=None,
        error=exc.detail,
        path=request.url.path
    )
    return JSONResponse(status_code=exc.status_code, content=envelope)


@app.get("/promos/{code}", response_model=PromoPublic, status_code=status.HTTP_200_OK, tags=["Promo"])
def get_promo(code: str):
    if code not in promo_codes_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ma giam gia khong ton tai"
        )

    promo = promo_codes_db[code]

    if promo["is_active"] == False:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Ma giam gia da het han su dung"
        )

    return promo
