from fastapi import APIRouter

router = APIRouter(prefix='/machines', tags=['machines'])

@router.get('/{machine_id}')
def get_machine(machine_id: int):
    return {'machine_id': machine_id}