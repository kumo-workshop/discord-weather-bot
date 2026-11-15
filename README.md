# discord-weather-bot

毎朝の天気をDiscordに流すだけの小さいbot。
Open-Meteoから天気を取ってきて、Webhookで投稿します。ログはS3に置いてます。

## 使い方
```
pip install -r requirements.txt
# .env を作って中身を書く
python bot.py
```
