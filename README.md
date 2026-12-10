# ROBO-DOG AI
Автономная четвероногая роботизированная платформа на Raspberry Pi 5.

**V0.1 Alpha — диагностический прототип, без управления двигателями.**

![Схема](docs/images/architecture.svg)

## Руководство
- [Установка Raspberry Pi и локального ИИ](docs/START.md)
- [Электроника, пайка и механика](docs/HARDWARE.md)
- [Прошивка ESP32](docs/FIRMWARE.md)
- [Архитектура и безопасность](docs/ARCHITECTURE.md)

## Быстрый старт
После установки Raspberry Pi OS 64-bit:
```bash
sudo apt update
sudo apt install -y git python3 curl
git clone https://github.com/kevinglasser911-tech/ROBO-DOG-AI.git
cd ROBO-DOG-AI
bash install.sh
python3 app.py
```
Панель доступна на localhost:8080. Для удаленного доступа используйте SSH-туннель из руководства. Ollama и модель qwen2.5:3b устанавливаются отдельно.

## Статус
- [x] Проектная документация и функциональная схема
- [x] Исходник диагностической прошивки ESP32
- [x] Прототип веб-чата с Ollama
- [ ] Проверка на физической Raspberry Pi и ESP32
- [ ] Машинное зрение и голос
- [ ] Выбор приводов, CAD и монтажные схемы
- [ ] ROS 2, походка, навигация, Home Assistant

Не подключайте двигатели к диагностическому прототипу.

## Интерактивное демо V0.2
[Исходник автономной HTML-демонстрации](docs/index.html). Скачайте и откройте в браузере или включите GitHub Pages: Settings → Pages → Deploy from a branch → main → /docs → Save. После публикации: https://kevinglasser911-tech.github.io/ROBO-DOG-AI/ . Движение, заряд, зрение и ответы имитационные; физическое управление отсутствует.
