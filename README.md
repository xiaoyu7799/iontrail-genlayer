# Ion Trail v2

**[Play on Studionet](https://xiaoyu7799.github.io/iontrail-genlayer/) · Projects · Games**

A chemistry game where getting the symbol right is only half the challenge. Explain why an ion forms or why an atom resists ionization. A correct choice with a false causal explanation cannot unlock the next round.

![Game and on-chain example](preview.png)

## Try it

Select **Public record** to see a completed run without connecting a wallet. The example does not advance your game. Choose **Link player** for your own progress. Pick a tile, explain the outer electrons in 12–480 characters and submit. Answers and addresses are public. Use your own words and avoid personal information.

| Challenge | What must be explained |
|---|---|
| Lose one | Electron loss, resulting shell and +1 charge |
| Lose two | Why losing two electrons with unchanged proton count gives +2 |
| Stay full | A filled valence shell and the energetic cost of forming a simple ion |

Each round starts at 100 points. An unsuccessful attempt costs ten potential points down to 40. The [recorded run](evidence.json) started with a false electron-gain claim for Na, retried successfully and completed all three rounds for 290 points. The public fixture is a worked example, not an anonymous leaderboard.

## Why GenLayer

V1 scored paths with arithmetic. Here each validator retrieves the reference element from [Periodic Table JSON](https://github.com/Bowserinator/Periodic-Table-JSON) and grades the student's explanation against a fixed rubric and electron configuration. The data source is a community reference. It cannot substitute for grading the reasoning.

The contract normalizes votes to the element facts and one category. Distinct rationales are equivalent when those fields match. A conflicting category cannot be silently averaged into a pass. SOUND advances the wallet's level and banks points. PARTIAL, WRONG and a symbol mismatch keep the current level and count a retry. No backend holds a grading key.

## Integrate

- Write `explain(symbol, answer)` for the signer's current round. Symbols are case-sensitive.
- Read `best(player)` for the current level, score, retry count, solved explanations and last assessment. An empty object means no attempts.
- A completed address cannot replay a round. Reload your progress before signing. Avoid concurrent submissions from the same wallet.

Consensus cannot eliminate model mistakes, prompt injection or copying. Questions and rubrics are public. Use this for practice without financial rewards. A failed reference fetch, malformed vote or unresolved disagreement can abort scoring. A public run does not prove independent student work.

## Deployment and verification

- Studionet 61999 · `0x7Aa709360267075e814f690ADEdC326A667A4202`
- Example signer · `0xAb5e4Dc21f939b289c614C48c8f0BfB6c52Ddb6F`
- [Transaction hashes, inputs and state snapshots](evidence.json) · [Contract](contract.py) · [Offline tests](test_contract.py)

Run in this directory with Python 3.12 and Node 22 or newer.

```sh
python -B -m unittest -v
npm ci
node verify.mjs
npm run build
npm run dev
```

Tests emulate storage and two independent executions with fixtures. The read-only verifier checks chain ID, finality, execution, signer, destination, multi-validator mode and current state against the saved example. Later writes or a Studionet reset can change snapshots. Inspect hashes separately if a snapshot has changed.

To deploy a fresh instance, paste contract.py into [GenLayer Studio](https://studio.genlayer.com/) and deploy without constructor arguments. V2 starts with empty state. The prior version remains available in Git history.

The default frontend uses the address above. To target a fresh deployment, set VITE_CONTRACT in .env.local and rebuild. The public example belongs to the original deployment. Use MetaMask with GenLayer Snap for writes. Review permissions, network and estimated deposit. The app records the hash locally so a pending receipt can be resumed. An execution failure is distinct from a negative application verdict. No private key is needed for public reads.
