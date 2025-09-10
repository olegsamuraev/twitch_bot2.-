# Twitch Bot на Render

## 🚀 Запуск на Render
1. Сделайте форк или загрузите этот репозиторий на GitHub.
2. Подключите его к Render → **New Web Service**.
3. Настройки:
   - Environment: **Python 3**
   - Build Command:
     ```
     pip install -r requirements.txt
     ```
   - Start Command:
     ```
     bash start.sh
     ```
4. В разделе **Environment Variables** добавьте:
   - `TWITCH_OAUTH_TOKEN` → qgdhhqgtc2w9snphx33zj2947o2h5c
   - `TWITCH_CHANNEL` → o_LILIT_o
