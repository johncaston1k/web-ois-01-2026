from fastapi import APIRouter, HTTPException, status

from app import storage
from app.schemas import ClubCreate, Club, ErrorResponse, Room

router = APIRouter(prefix="/api", tags=["Справочники"])


@router.get("/clubs", response_model=list[Club], summary="Клубы")
def list_clubs():
    return list(storage.CLUBS.values())


@router.get(
    "/clubs/{club_id}",
    response_model=Club,
    responses={404: {"model": ErrorResponse, "description": "Клуб не найден"}},
    summary="Один клуб",
)
def get_club(club_id: int):
    club = storage.CLUBS.get(club_id)
    if club is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Клуб не найден")
    return club


@router.get("/rooms", response_model=list[Room], summary="Аудитории")
def list_rooms():
    return list(storage.ROOMS.values())


ERRORS = {
    404: {"model": ErrorResponse, "description": "Нет такого клуба"},
    409: {"model": ErrorResponse, "description": "Название занято или есть мероприятия"},
    422: {"model": ErrorResponse, "description": "Ошибка в названии или идентификаторе"},
}


def check_name(name: str, current: int | None = None):
    for club in storage.CLUBS.values():
        if club["id"] != current and club["name"].casefold() == name.casefold():
            raise HTTPException(409, "Название клуба уже занято")


@router.post("/clubs", status_code=201, response_model=Club, summary="Создать клуб",
             responses={k: ERRORS[k] for k in (409, 422)})
async def create_club(payload: ClubCreate):
    """Название должно быть уникальным без учёта регистра и пробелов по краям."""
    check_name(payload.name)
    club_id = storage.next_club_id()
    storage.CLUBS[club_id] = {"id": club_id, "name": payload.name}
    return storage.CLUBS[club_id]


@router.patch("/clubs/{club_id}", response_model=Club, summary="Переименовать клуб", responses=ERRORS)
async def rename_club(club_id: int, payload: ClubCreate):
    """Меняет название клуба с сохранением идентификатора и всех мероприятий."""
    club = get_club(club_id)
    check_name(payload.name, club_id)
    club["name"] = payload.name
    return club


@router.delete("/clubs/{club_id}", status_code=204, summary="Удалить клуб", responses=ERRORS)
async def delete_club(club_id: int):
    """Удаляет клуб, если на него не ссылается ни одно мероприятие."""
    get_club(club_id)
    count = sum(e["club_id"] == club_id for e in storage.EVENTS.values())
    if count:
        raise HTTPException(409, f"Нельзя удалить клуб. Связанных мероприятий: {count}")
    del storage.CLUBS[club_id]
