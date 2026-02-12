# -*-  coding: utf-8 -*-

import telebot
import serverchan
import yaml
import sys

try:
        with open("notify.yaml", "r", encoding="utf-8") as f:
            config = yaml.safe_load(f)
            notify_cfg = config["notify"]
            
            telegram_token=config["notify"]["bot_token"]
            telegram_chat_id=config["notify"]["chat_id"]
            proxy=config["notify"]["proxy"]
            serverchan_key =config["notify"]["serverchan_key"]
            serverchan_channel =config["notify"]["serverchan_channel"]
            
except (FileNotFoundError, yaml.YAMLError) as e:
        print(f"配置加载失败: {str(e)}")
        sys.exit(1)

telegram_bot = telebot.TeleBot(token=telegram_token)

msg="MAA正在操作，请等待"

try:
    telegram_bot.send_message(chat_id=telegram_chat_id, text=msg)
except:
    try:
        serverchan.send(key=serverchan_key, title=msg,channel=serverchan_channel)
    except:
        print("ServerChan 发送通知失败")
    print("Telegram Bot 发送通知失败")
