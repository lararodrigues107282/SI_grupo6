import spade
import random
from spade import wait_until_finished
from Agents.Doente import DoenteAgent
from Agents.Triagem import TriagemAgent
import asyncio


async def main():
    
    t = TriagemAgent("triagem@KalikaPC", "NOPASSWORD")
    await t.start()

    doentes = []
    for i in range(1, 11):
        d = DoenteAgent(f"doente{i}@KalikaPC", "NOPASSWORD")
        await d.start()
        doentes.append(d)
        await asyncio.sleep(random.uniform(1, 3))
    
    await wait_until_finished(t)

    for d in doentes:
        await d.stop()
    await t.stop()

    print('Agents finished')


if __name__ == "__main__":
    spade.run(main())