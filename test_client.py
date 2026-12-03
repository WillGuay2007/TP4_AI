import asyncio
from pathlib import Path

from fastmcp import Client

#Ce test sert à voire si analyze_sign run pendant le training. De mon coté c'est refusé donc c'est ok
async def main () -> None:
    img = "C:/Users/willb/Downloads/gtsrb/3/00000_00000.ppm"
    async with Client(Path("mcp_server.py")) as client:
        train = asyncio.create_task(
            client.call_tool("train_sign", {"image_path": img, "expected_category": 3})
        )
        await asyncio.sleep(0.4) #attendre un peu avant analyze sign pour etre sur que c'est deja en training
        print(await client.call_tool("analyze_sign", {"image_path": img}))
        print(await train)

asyncio.run(main())