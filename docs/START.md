# Установка с нуля
1. Скачайте [Raspberry Pi Imager](https://www.raspberrypi.com/software/) на Windows.
2. Выберите Raspberry Pi 5, Raspberry Pi OS Lite (64-bit), microSD. Запись удалит данные с выбранного носителя.
3. В настройках задайте имя robodog, своего пользователя, пароль, Wi-Fi и включите SSH (предпочтительно ключ).
4. Запишите и дождитесь проверки. Вставьте карту, подключите штатное питание USB-C и охлаждение.
5. В PowerShell: `ssh ИМЯ_ПОЛЬЗОВАТЕЛЯ@robodog.local` (замените имя на своё).
6. Выполните:
```bash
sudo apt update
sudo apt install -y git curl python3
git clone https://github.com/kevinglasser911-tech/ROBO-DOG-AI.git
cd ROBO-DOG-AI
bash install.sh
```
7. Запустите `python3 app.py`. На другом компьютере создайте SSH-туннель: `ssh -L 8080:127.0.0.1:8080 ИМЯ_ПОЛЬЗОВАТЕЛЯ@robodog.local`. Откройте http://localhost:8080.
8. Для ИИ установите Ollama по https://ollama.com/download/linux, затем `ollama pull qwen2.5:3b`. Проверьте `ollama run qwen2.5:3b`.
Интернет нужен для первоначальной установки. Пока приложение — симулятор без движения.
[Иллюстрированная инструкция производителя](https://www.raspberrypi.com/documentation/computers/imager.html).
