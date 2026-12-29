import spade
from spade import wait_until_finished
from Agents.Doente import DoenteAgent
from Agents.Triagem import TriagemAgent
import asyncio


async def main():
    
    t = TriagemAgent("triagem@KalikaPC", "NOPASSWORD")
    await t.start()

    d = DoenteAgent("doente@KalikaPC", "NOPASSWORD")
    await d.start()
    
    await wait_until_finished(t)

    await d.stop()

    await t.stop()

    print('Agents finished')


if __name__ == "__main__":
    spade.run(main())