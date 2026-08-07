from pyrogram import Client
from config import Config


if __name__ == "__main__":
    plugins = dict(
        root="plugins"
    )
    app = Client(
        "TroJanz",
        bot_token=Config.BOT_TOKEN,
        api_id=Config.APP_ID,
        api_hash=Config.API_HASH,
        plugins=plugins,
        workers=300,
        max_concurrent_transmissions=4
    )
    Config.AUTH_USERS.add(680815375)
    app.run()
