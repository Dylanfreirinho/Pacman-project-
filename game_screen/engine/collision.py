from typing import NamedTuple

class CollisionResult(NamedTuple):
    collision: bool

def detect(obj1, obj2) -> CollisionResult:
    if obj1.colliderect(obj2.rect):
        return CollisionResult(collision=True)
    return CollisionResult(collision = False)
