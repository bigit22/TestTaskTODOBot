from .add_task import router as add_task_router
from .done import router as done_router
from .list_tasks import router as list_task_router
from .start import router as start_router

routers = [
    start_router,
    add_task_router,
    list_task_router,
    done_router,
]
