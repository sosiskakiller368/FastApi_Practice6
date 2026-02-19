#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Модуль моделей данных для приложения Todo.
Содержит структуру задачи и временное хранилище в памяти.
"""

from pydantic import BaseModel
from typing import Optional, Dict

class TodoItem(BaseModel):
    """
    Модель задачи.
    id – уникальный идентификатор (строка UUID)
    title – заголовок задачи (обязательный)
    description – подробное описание (необязательное)
    """
    id: str
    title: str
    description: Optional[str] = ""

# Временное хранилище задач (в памяти)
# Ключ – id задачи, значение – объект TodoItem
todos: Dict[str, TodoItem] = {}

# Для тестирования можно добавить пример задачи:
# todos["example"] = TodoItem(id="example", title="Пример задачи", description="Описание примера")