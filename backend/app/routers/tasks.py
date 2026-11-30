from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.auth import get_current_user
from app.database import get_db
from app.models import Task
from app.schemas import TaskCreate, TaskRead, TaskUpdate

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("", response_model=list[TaskRead])
def list_tasks(
    include_completed: bool = Query(default=True),
    user_id: str = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    statement = select(Task).where(Task.owner_id == user_id)
    if not include_completed:
        statement = statement.where(Task.done.is_(False))
    return db.scalars(statement.order_by(Task.created_at.desc())).all()


@router.post("", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(
    payload: TaskCreate,
    user_id: str = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    task = Task(owner_id=user_id, title=payload.title.strip(),
                description=payload.description, done=False)
    if not task.title:
        raise HTTPException(status_code=422, detail="Task title cannot be blank")
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


@router.patch("/{task_id}", response_model=TaskRead)
def update_task(
    task_id: int,
    payload: TaskUpdate,
    user_id: str = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    task = db.scalar(
        select(Task).where(Task.id == task_id, Task.owner_id == user_id)
    )
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    changes = payload.model_dump(exclude_unset=True)
    if "title" in changes and changes["title"] is not None:
        changes["title"] = changes["title"].strip()
        if not changes["title"]:
            raise HTTPException(status_code=422, detail="Task title cannot be blank")
    for field, value in changes.items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    user_id: str = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    task = db.scalar(
        select(Task).where(Task.id == task_id, Task.owner_id == user_id)
    )
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(task)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
