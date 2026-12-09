import os
from flask import Flask, request, abort
from linebot.v3 import WebhookHandler
from linebot.v3.exceptions import InvalidSignatureError
from linebot.v3.messaging import Configuration, ApiClient, MessagingApi, ReplyMessageRequest, TextMessage
from linebot.v3.webhooks import MessageEvent, TextMessageContent

app = Flask(__name__)

# 請確認前後沒有空白鍵，且保留雙引號
CHANNEL_ACCESS_TOKEN = "dvGgTJoW3foaGqfk+bpPHqMtP/cNYbpkQuC81xEvRc5hwplZzKsFzZ0IPiSYWYWkVqw43d2rgK6IAVuZWzx7eD8UmBIteKVmkOEpBExACJODv3Z92Sxk7Hc9e6CKZfQp4mhIq693W6yfFpKBjAsZGgdB04t89/1O/w1cDnyilFU=".strip()
CHANNEL_SECRET = "21dbb6465dd9b690c560956b9420cdcf".strip()

configuration = Configuration(access_token=CHANNEL_ACCESS_TOKEN)
handler = WebhookHandler(CHANNEL_SECRET)

@app.route("/callback", methods=['POST'])
def callback():
    signature = request.headers.get('X-Line-Signature', '')
    body = request.get_data(as_text=True)
    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        print(f"【密碼驗證失敗】目前程式裡的 Secret 長度為: {len(CHANNEL_SECRET)}，前4碼為: {CHANNEL_SECRET[:4]}")
        abort(400)
    return 'OK'

@handler.add(MessageEvent, message=TextMessageContent)
def handle_message(event):
    with ApiClient(configuration) as api_client:
        line_bot_api = MessagingApi(api_client)
        line_bot_api.reply_message_with_http_info(
            ReplyMessageRequest(
                reply_token=event.reply_token,
                messages=[TextMessage(text=event.message.text)]
            )
        )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
