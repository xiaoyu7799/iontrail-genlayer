# Ion Trail

**[Open live app](https://xiaoyu7799.github.io/iontrail-genlayer/)** · GenLayer Studionet · Select **Public record** to read on-chain data without connecting a wallet.

**Projects · Games**

A classroom can compare puzzle runs without accepting a score supplied by a browser. Players submit only five atomic numbers. GenLayer validators recover the board, and the contract computes a personal best under the signing address.

![Game board and public score](preview.png)

## Play

Choose five distinct elements from Li through Ar that total 51. First stay in the same period, then stay in the same group, repeating the pair. The board highlights legal next moves. Score is the sum of squared differences between consecutive IUPAC group numbers. The jump from group 2 to group 13 matters even when tiles appear adjacent.

Try Li → C → Si → Ar → Ne for 185. Then N → Be → Mg → Ar → Ne earns 425. Use **Record best** after each run. A tie or regression reverts. **Public record** loads the example player before wallet connection.

## Contract

- Write `play("[3,6,14,18,10]")`. The JSON string contains atomic numbers only.
- Read `best(player)` for the path, points, count of record improvements and board snapshot. Empty history returns `{}`.
- Each validator extracts atomic number, period and group from [Periodic Table JSON](https://github.com/Bowserinator/Periodic-Table-JSON), checks coverage and uniqueness and compares the sorted 16-cell projection using strict equality. The supplied client mirrors those positions for immediate hints. Only a chain write can update the record.

This is an open puzzle. It cannot distinguish a human solution from a search program. Use it for practice, not prizes. The upstream branch is mutable. A change to positions requires reviewing the board and redeploying for a comparable season.

## Verify on Studionet

Chain 61999 · contract `0x4F20F2Da9C80256d3ca3058Cc6eBd3d0B04c6828`

The [evidence file](evidence.json) contains 3 finalized transactions and the observed state. Its owner field is the example signer. It has no contract-wide authority. The read-only verifier checks finality, successful execution, sender, target, consensus mode and current state. A network reset or later state change can invalidate the snapshot.

Use Python 3.12 and Node 22 or newer from this directory.

```sh
python -B -m unittest -v
npm ci
node verify.mjs
npm run build
npm run dev
```

Offline tests replace the VM and web reads with fixtures. Live verification uses the public RPC without a signing key. To redeploy, open [GenLayer Studio](https://studio.genlayer.com/), paste contract.py unchanged, use an empty constructor and wait for finality. The bundled evidence refers to the original deployment.

For a new deployment set VITE_CONTRACT in .env.local and restart Vite. Open the local URL printed by Vite. Writes use MetaMask with GenLayer Snap. Review the network and fee prompt before signing. The app saves the pending transaction hash in browser storage. After a timeout or reload, resume the receipt before resubmitting.

Browser checks covered the public read, missing wallet and desktop/mobile layouts. Evidence writes used genlayer-js with an independent Studionet signer. The interactive MetaMask flow still needs an end-to-end check.
