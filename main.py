#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Основной модуль FastAPI приложения для управления задачами (todo list).
Использует Jinja2 для рендеринга HTML-шаблонов.
"""

from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from models import todos, TodoItem  # импортируем временное хранилище и модель
import uuid

# Создаём экземпляр приложения
app = FastAPI(title="Todo App", description="Простое приложение для списка задач")

# Настраиваем папку с шаблонами
templates = Jinja2Templates(directory="templates")

@app.get("/")
async def home(request: Request):
    """
    Главная страница – отображает список всех задач.
    Шаблон: home.html
    """
    return templates.TemplateResponse(
        "home.html",
        {"request": request, "todos": list(todos.values())}
    )

@app.post("/todos/")
async def create_todo(
    title: str = Form(...),
    description: str = Form("")
):
    """
    Обработчик POST-запроса для создания новой задачи.
    Данные берутся из формы (Form).
    После создания перенаправляет на главную страницу.
    """
    # Генерируем уникальный идентификатор
    todo_id = str(uuid.uuid4())
    new_todo = TodoItem(id=todo_id, title=title, description=description)
    todos[todo_id] = new_todo
    return RedirectResponse(url="/", status_code=303)

@app.get("/todos/{todo_id}")
async def get_todo(request: Request, todo_id: str):
    """
    Страница детального просмотра одной задачи.
    Если задача не найдена – выбрасывается 404 ошибка.
    """
    todo = todos.get(todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return templates.TemplateResponse(
        "todo.html",
        {"request": request, "todo": todo}
    )