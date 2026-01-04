import streamlit as st
import csv
import os
from datetime import datetime, date

# ログファイルのパス（フォルダ内に作る）
FILE_NAME = "log.csv"

# ログ読み込み
def load_logs():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        return list(csv.reader(f))

# 今日すでに入力済みか（端末ごと）
def already_input(device_name):
    today = date.today().strftime("%Y-%m-%d")
    for r in load_logs():
        if r[0] == today and r[1] == device_name:
            return True
    return False

# ログ保存
def save_log(device_name, status):
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(FILE_NAME, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([date.today().strftime("%Y-%m-%d"), device_name, status, now])

# Streamlit画面
st.title("生活見守りアプリ")

device_name = st.text_input("端末名を入力してください（例：自分の名前）")

col1, col2, col3 = st.columns(3)

if col1.button("元気"):
    if not device_name:
        st.error("端末名を入力してください")
    elif already_input(device_name):
        st.warning("今日はこの端末で既に入力済みです")
    else:
        save_log(device_name, "元気")
        st.success(f"{device_name} さんの記録を保存しました")

if col2.button("普通"):
    if not device_name:
        st.error("端末名を入力してください")
    elif already_input(device_name):
        st.warning("今日はこの端末で既に入力済みです")
    else:
        save_log(device_name, "普通")
        st.success(f"{device_name} さんの記録を保存しました")

if col3.button("不調"):
    if not device_name:
        st.error("端末名を入力してください")
    elif already_input(device_name):
        st.warning("今日はこの端末で既に入力済みです")
    else:
        save_log(device_name, "不調")
        st.success(f"{device_name} さんの記録を保存しました")

# 今日の入力を表示
today_status = [r[2] for r in load_logs() if r[0] == date.today().strftime("%Y-%m-%d") and r[1] == device_name]
if today_status:
    st.info(f"今日の記録：{today_status[0]}")
else:
    st.info("今日の記録：未入力")
