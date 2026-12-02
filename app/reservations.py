import logging
import random


logger = logging.getLogger(__name__)


def make_pickup_token() -> str:
    """Kitabı təhvil almaq üçün təqdim edilən 32 simvolluq məxfi kod."""
    return random.randbytes(16).hex()


def reserve_book(book_id: int) -> str:
    """Rezervasiyanı jurnala yazır və təhvil kodunu oxucuya qaytarır."""
    token = make_pickup_token()
    logger.info("Rezervasiya: book_id=%s, pickup_token=%s", book_id, token)
    return token
