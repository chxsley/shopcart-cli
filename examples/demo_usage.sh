#!/bin/bash
# Примеры запуска shopcart-cli (выполнять из корня проекта)

echo "--- справка"
python main.py --help

echo "--- process: скидка 10%"
python main.py -i data/input.json --percent 10

echo "--- process: только электроника, скидка и налог, подробный вывод"
python main.py -i data/input.json --category электроника --percent 10 --rate 0.2 -v

echo "--- analyze: применение через анализатор, история операций"
python main.py -i data/input.json --mode analyze --percent 10 --rate 0.2

echo "--- stats: сводная статистика"
python main.py -i data/input.json --mode stats

echo "--- ошибка: файла нет (код выхода 1)"
python main.py -i missing.json
echo "код выхода: $?"
