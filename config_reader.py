from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr
import os


import asyncio 
from asyncio import Future
import aiogram 
from aiogram import F, Router, types
from aiogram.filters.command import Command
from aiogram.filters import Command, StateFilter, BaseFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton, user
from aiogram.enums import ParseMode


class Settings(BaseSettings):
    bot_token: SecretStr
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')


config = Settings()


bot = aiogram.Bot(token=config.bot_token.get_secret_value()) 
disp = aiogram.Dispatcher() 

diana_tg_id = 000; # ID человека Который может отключать ПК