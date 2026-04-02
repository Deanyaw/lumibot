import os
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
import anthropic

SLACK_BOT_TOKEN = os.environ["SLACK_BOT_TOKEN"]
SLACK_APP_TOKEN = os.environ["SLACK_APP_TOKEN"]
ANTHROPIC_API_KEY = os.environ["ANTHROPIC_API_KEY"]

app = App(token=SLACK_BOT_TOKEN)
client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

@app.message("")
def handle_message(message, say):
    user_text = message.get("text", "")
    if not user_text:
        return

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        messages=[{"role": "user", "content": user_text}]
    )
    say(response.content[0].text)

if __name__ == "__main__":
    print("🤖 LumiBot is starting...")
    SocketModeHandler(app, SLACK_APP_TOKEN).start()
