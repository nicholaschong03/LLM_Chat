@echo off
cd /d %~dp0
call env\Scripts\activate
uvicorn app:app --reload --port 8000