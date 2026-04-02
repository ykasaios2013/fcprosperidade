import requests
import hashlib
import os
import json

URL = "https://sc.footballnavi.jp/fc_prosperidade/schedule.php?curY=2026&curM=4&stno=&smno="
STATE_FILE = "state.txt"

# ページ取得
html = requests.get(URL).text

# ハッシュ生成
hash_now = hashlib.md5(html.encode()).hexdigest()

# 前回状態
if os.path.exists(STATE_FILE):
    with open(STATE_FILE) as f:
        hash_old = f.read()
else:
    hash_old = ""

changed = hash_now != hash_old

# 状態保存
with open(STATE_FILE,"w") as f:
    f.write(hash_now)

# 変更あればLINE通知
if changed:
    token = os.environ["LINE_TOKEN"]

    requests.post(
        "https://notify-api.line.me/api/notify",
        headers={"Authorization":f"Bearer {token}"},
        data={"message":"Webページが更新されました"}
    )
