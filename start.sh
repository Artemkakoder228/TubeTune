#!/bin/bash

# 1. Візуальна частина (як ти хотів)
clear
if command -v figlet &> /dev/null
then
    echo -e "\e[36m" # Робимо колір бірюзовим
    figlet TubeTune
    echo -e "\e[0m"
else
    echo "=============================="
    echo "          TUBE TUNE        "
    echo "=============================="
    echo ""
    echo "   ____________________       ____________________"
    echo "  /\                   \     /\                   \\"
    echo "  \:\___________________\    \:\___________________\\"
    echo "   \/__________/\_______/     \/__________/\ ______/"
    echo "              \:\ \                     \:\ \ "
    echo "               \:\ \                     \:\ \ "
    echo "                \:\ \                     \:\ \ "
    echo "                 \:\ \                     \:\ \ "
    echo "                  \:\ \                     \:\ \ "
    echo "                   \:\__\                    \:\__\ "
    echo "                    \/__/UBE                  \/__/UNE"
    echo ""
fi

# Виклик neofetch для краси
if command -v neofetch &> /dev/null
then
    neofetch
fi

echo -e "\e[33m[+]\e[0m Ініціалізація компонентів..."

# 2. Активуємо віртуальне середовище (якщо воно у тебе є)
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# 3. Запуск Flask-додатка у ФОНІ
echo -e "\e[32m[+]\e[0m Запуск YouTube Loader (app.py)..."
python3 app.py &

# Зберігаємо ID процесу пітона, щоб потім можна було його вимкнути
PYTHON_PID=$!

# Даємо пітону 2 секунди "прокинутися" перед запуском тунелю
sleep 2

# 4. Запуск ngrok
echo -e "\e[32m[+]\e[0m Запуск тунелю ngrok..."
echo "------------------------------------------"
/usr/local/bin/ngrok http --authtoken 3AlV5grlgitetLK9YZw2s5wh6kD_oFMD1KNuYSmAYtiZPtxj --domain 3AlV5grlgitetLK9YZw2s5wh6kD_oFMD1KNuYSmAYtiZPtxi.ngrok-free.app 5000

# 5. Коли ти натиснеш Ctrl+C, щоб вимкнути ngrok, цей рядок вб'є і фоновий процес пітона
kill $PYTHON_PID
echo -e "\n\e[31m[!]\e[0m Сервер зупинено."
