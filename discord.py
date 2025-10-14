import discord
from discord import app_commands
from discord.ext import commands
import asyncio
from datetime import datetime

# Botインスタンスの作成
intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# スラッシュコマンドの登録に使うTree
tree = bot.tree

# ボット起動時の処理
@bot.event
async def on_ready():
    await tree.sync()  # スラッシュコマンドをDiscordに同期
    print(f"ログイン成功: {bot.user}")

# スラッシュコマンド: /remind
@tree.command(name="remind", description="指定した日時にリマインダーを送信します")
@app_commands.describe(
    date="日付を YYYY-MM-DD 形式で入力してください",
    time="時刻を HH:MM 形式（24時間表記）で入力してください",
    message="送信するリマインダーの内容"
)
async def remind(interaction: discord.Interaction, date: str, time: str, message: str):
    # 入力された日付と時刻を結合し、datetimeに変換
    try:
        remind_time = datetime.strptime(f"{date} {time}", "%Y-%m-%d %H:%M")
    except ValueError:
        await interaction.response.send_message("⛔ 日付または時刻のフォーマットが間違っています。例: 2025-10-14 14:30", ephemeral=True)
        return

    now = datetime.now()
    if remind_time <= now:
        await interaction.response.send_message("⛔ 過去の日時は指定できません。未来の日時を入力してください。", ephemeral=True)
        return

    wait_seconds = (remind_time - now).total_seconds()

    await interaction.response.send_message(
        f"✅ リマインダーを設定しました！ {remind_time.strftime('%Y-%m-%d %H:%M')} に通知します。",
        ephemeral=True  # 自分にだけ見えるように
    )

    # 指定時間待ってDM送信
    await asyncio.sleep(wait_seconds)
    try:
        await interaction.user.send(f"⏰ リマインダー: {message}")
    except discord.Forbidden:
        print(f"{interaction.user} にDMを送れませんでした。")

# ボットを起動（トークンを自分のものに置き換える）
bot.run("YOUR_BOT_TOKEN")
