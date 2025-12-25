@echo off
cd /d "d:\Programming\WEB DEVELOPMENT\PROJECTS\React projects\DermaScan\ml_service"
call venv\Scripts\activate.bat
python train_model.py
pause
