
import discord
import asyncio
import os
import time
import aiohttp
from colorama import Fore, init

init(autoreset=True)

TOKEN = "MTUwNDc0NjI4NzcxNzgxMDIwOA.G-HAlM.zzOFDXnsub9N4EX8bWM_EC1pczRPtFhZrWTPCM"
TARGET_USER_ID = "1484058759503544400"
LURK_CHANNEL_ID = "1507399744001937514"

main_client = None
session = None
state = {
    'lurking_channel_id': int(LURK_CHANNEL_ID)
}

async def get_tokens():
    return []

async def main():
    global main_client, session
    
    session = aiohttp.ClientSession()
    main_client = discord.Client()
    
    @main_client.event
    async def on_ready():
        print(f"{Fore.GREEN}[+] {main_client.user}")
    
    @main_client.event
    async def on_message(message):
        if message.author == main_client.user:
            return
        if state['lurking_channel_id'] is None:
            return
        if message.channel.id != state['lurking_channel_id']:
            return
        
        def parse_count(s):
            s = s.strip().lower()
            ordinal_suffixes = ['st', 'nd', 'rd', 'th']
            for suffix in ordinal_suffixes:
                if s.endswith(suffix):
                    s = s[:-len(suffix)]
            word_to_num = {
                'one': 1, 'two': 2, 'three': 3, 'four': 4,
                'five': 5
            }
            if s in word_to_num:
                return word_to_num[s]
            try:
                return int(s)
            except:
                return None
        
        msg_content = message.content.strip()
        count = parse_count(msg_content)
        if count is not None and 1 <= count <= 5:
            target_user = await main_client.fetch_user(int(TARGET_USER_ID))
            if target_user:
                await target_user.send("respond to afk check")

    await main_client.start(MAIN_TOKEN)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass

