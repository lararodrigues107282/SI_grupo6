import spade
import random
from spade import wait_until_finished
from Agents.Doente import DoenteAgent
from Agents.Triagem import TriagemAgent
import asyncio

from config import TRIAGEM_JID
from config import jid_doente
from config import PASSWORD


async def main():
    
    t = TriagemAgent(TRIAGEM_JID, PASSWORD)
    await t.start()

    doentes = []
    for i in range(1, 11):
        d = DoenteAgent(jid_doente(i), PASSWORD)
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