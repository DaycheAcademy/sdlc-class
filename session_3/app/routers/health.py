from fastapi import APIRouter

router = APIRouter(tags=['health'])

# liveness, readiness
@router.get('/health')
def health():
    return {'status': 'ok'}

