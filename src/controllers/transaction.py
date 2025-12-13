from fastapi import APIRouter, Depends, status
from typing import Annotated

from src.schemas.transaction import TransactionIn
from src.libs.security import login_required
from src.services.transaction import TransactionService
from src.views.transaction import TransactionOut

router = APIRouter(prefix="/transactions", dependencies=[Depends(login_required)])

service = TransactionService()


@router.post("", status_code=status.HTTP_201_CREATED, response_model=TransactionOut)
async def create_transaction(
    transaction: TransactionIn,
    user: Annotated[dict[str, int], Depends(login_required)],
):
    return await service.create(user["user_id"], transaction)
