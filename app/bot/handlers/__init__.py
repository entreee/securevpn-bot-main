"""
Handlers routers
"""
from aiogram import Router

from .start import router as start_router
from .buy import router as buy_router

handlers_routers = [
    start_router,
    buy_router,
]

