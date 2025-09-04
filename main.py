# import discord
# from discord.ext import commands
# import os
# from dotenv import load_dotenv

# # لتحميل المتغيرات من ملف .env
# load_dotenv()

# # تعريف Intents لتحديد الصلاحيات التي يحتاجها البوت
# intents = discord.Intents.all()

# # تعريف البوت.
# bot = commands.Bot(command_prefix="!", intents=intents)

# @bot.event
# async def on_ready():
#     """يتم تشغيل هذه الدالة عند اتصال البوت بنجاح."""
#     print(f'Logged in as {bot.user.name} ({bot.user.id})')
#     print('Bot is ready!')

#     # التحميل التلقائي لجميع الكوجات
#     for filename in os.listdir('./cogs'):
#         if filename.endswith('.py'):
#             try:
#                 # نحول اسم الملف (مثال: help.py) إلى مسار (مثال: cogs.help)
#                 await bot.load_extension(f'cogs.{filename[:-3]}')
#                 print(f"Successfully loaded extension: cogs.{filename[:-3]}")
#             except Exception as e:
#                 print(f"Failed to load extension {filename}: {e}")

#     # مزامنة أوامر السلاش مع ديسكورد
#     try:
#         synced = await bot.tree.sync()
#         print(f"Synced {len(synced)} slash commands.")
#     except Exception as e:
#         print(f"Failed to sync slash commands: {e}")

# @bot.event
# async def on_message(message):
#     """هذه الدالة تتعامل مع رسائل المستخدمين."""
#     if message.author.bot:
#         return

#     # إذا كانت الرسالة من سيرفر، نقوم بتفعيل كوج الأمان
#     if message.guild:
#         security_cog = bot.get_cog("Security")
#         if security_cog:
#             is_violation = await security_cog.check_message(message)
#             if is_violation:
#                 return

#     # إذا كانت الرسالة خاصة (DM)، نقوم بتفعيل كوج الردود الخاصة
#     if message.guild is None:
#         dm_handler_cog = bot.get_cog("DMHandler")
#         if dm_handler_cog:
#             await dm_handler_cog.on_message(message)
    
#     await bot.process_commands(message)

# # تشغيل البوت باستخدام التوكن من ملف .env
# bot.run(os.getenv("BOT_TOKEN"))
import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
import asyncio

# --- تحميل الإعدادات من ملف .env ---
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

# --- تحديد صلاحيات البوت (Intents) ---
intents = discord.Intents.all()

# --- إنشاء كائن البوت ---
bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

# --- حدث عند جاهزية البوت ---
@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name} ({bot.user.id})')
    print('------')
    print('Bot is ready!')

    # التحميل التلقائي لجميع الكوجات
    for filename in os.listdir('./cogs'):
        if filename.endswith('.py'):
            try:
                # تحويل اسم الملف (مثال: help.py) إلى مسار (مثال: cogs.help)
                await bot.load_extension(f'cogs.{filename[:-3]}')
                print(f"Successfully loaded extension: cogs.{filename[:-3]}")
            except Exception as e:
                print(f"Failed to load extension {filename}: {e}")

    # مزامنة أوامر السلاش مع ديسكورد
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} slash commands.")
    except Exception as e:
        print(f"Failed to sync slash commands: {e}")

# --- تشغيل البوت ---
bot.run(BOT_TOKEN)