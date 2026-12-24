![Dice Goblin](images/banner.png)

# Dice Goblin

<img src="images/icon.png" alt="Dice Goblin" width="160" align="right">

A chaotic little Discord bot with mini-games. Rolls dice. Roasts friends. No regrets.

Made by Team Vexa for the Vexa's Lab server.

## Commands

| Command | What it does |
| --- | --- |
| `/coinflip` | Flips a coin: heads or tails |
| `/dice` | Rolls a die. 6 sides by default, or pick your own: `/dice 20` |
| `/8ball` | Ask a yes/no question and get a very wise answer |
| `/rps` | Rock, paper, scissors against the goblin |
| `/choose` | Can't decide? `/choose pizza, pasta, fries` and it picks for you |
| `/roast` | A gentle, nerdy roast of a friend, or yourself. Try roasting the goblin. |

## Privacy and safety

- Dice Goblin **saves nothing.** It answers your command and forgets it.
- It only needs two permissions: **Send Messages** and **Embed Links.**
- It **can't ping @everyone** or roles, even if someone types it into `/choose`.
- Roasts are nerdy jokes only. Nothing about looks or anyone's real life.
- Read the full [Privacy Policy](PRIVACY.md) and [Terms of Service](TERMS.md).

Built with [discord.py](https://discordpy.readthedocs.io). It runs 24/7 on a Raspberry Pi 4.

## Run it yourself

### 1. Make the bot

1. Go to the [Discord Developer Portal](https://discord.com/developers/applications) → **New Application**.
2. **Bot** → **Reset Token** → copy it. No intents needed. Leave them all off.
3. **OAuth2 → URL Generator**:
   - Scopes: **bot** and **applications.commands**
   - Bot permissions: **Send Messages** and **Embed Links**
4. Open the URL and add the bot to your server.

### 2. Get your server ID

Discord → **User Settings → Advanced → Developer Mode** on. Then right-click your server icon → **Copy Server ID**.

### 3. Set it up

```
cp .env.example .env
```

Put your token and server ID in `.env`. Then:

```
python3 -m venv venv
venv/bin/pip install -r requirements.txt
venv/bin/python bot.py
```

You should see `Logged in as Dice Goblin... 6 commands ready.` Type `/` in Discord to try them.

### 4. Run it forever (Linux / Raspberry Pi)

```
sudo cp games-bot.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now games-bot
```

The service file expects the bot in `/home/vexa/games-bot`. Change the paths and user if yours are different.

## Add your own roasts

The roasts and 8-ball answers are plain lists in `bot.py` (`ROASTS` and `EIGHT_BALL`). Add a line, then restart:

```
sudo systemctl restart games-bot
```

## Keep your secrets secret

- Your bot token goes in `.env` and nowhere else. `.env` is in `.gitignore`, so it won't end up on GitHub.
- Token leaked? Developer Portal → Bot → **Reset Token**. The old one stops working right away.

## Contact

Questions or found a bug? Email [teamvexa@proton.me](mailto:teamvexa@proton.me), or open an issue here.
