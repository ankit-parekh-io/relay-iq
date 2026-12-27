# RelayIQ

**ContextCon · Challenge 1 · One Memory, Every Coding Agent**

A Python API generator and a TypeScript SDK generator use one Meko datapack to agree on issue pagination. A review agent checks the handoff against actual responses. These are custom, deterministic coding tools. No hosted model or commercial IDE is involved.

[Design](DESIGN.md) · [Live verification](https://github.com/ankit-parekh-io/relay-iq/actions/runs/52142488416) · [Merged implementation](https://github.com/ankit-parekh-io/relay-iq/pull/1)

Download [RelayIQ.zip](./RelayIQ.zip), extract it and open RelayIQ.html locally. Compare Before handoff and After handoff, toggle the source and inspect the final page. The viewer is a recorded comparison. For the live workflow use the commands below.

## Experiment

The task is to return two issue titles followed by an empty terminal page. The normal SDK defaults in this example intentionally use a different vocabulary. Without the decision, three field checks fail on each page. With the shared decision, both pages pass. Missing and null are distinct. The review checks for the presence of each key as well as equality of its value.

| Decoded result | Independent SDK key | Retrieved API key | First page | Final page |
|---|---|---|---|---|
| items | results | items | Two titles | Empty array |
| next | nextToken | next_cursor | p2 | null |
| trace | correlationId | request_id | req-1 | req-2 |

Six failing comparisons fell to zero on this controlled fixture. The comparison measures this contract only. It does not establish a general improvement across projects.

## What the live run verified

1. The driver created one fresh datapack, indexed DESIGN.md and saved a searchable standards record.
2. api_agent.py retrieved the standards, resolved ticket.json against an allowed vocabulary, wrote ADR-17 to Meko and generated server.py.
3. A separate Node process ran sdk_agent.mts with only the datapack name. It searched Meko for ADR-17, validated the retrieved keys, generated client.mts and saved an SDK receipt. The live SDK path reads neither the ticket nor the Python file.
4. verify.py obtained both records from Meko and compared them. check.mts ran the generated clients against the same two real Python outputs. live.json contains the responses, failure list, search ranks and generated sources.
5. The two generated files matched the verified evidence byte for byte and were merged through PR #1. The temporary verification workflow was removed.

## Reproduce

Python 3.10+ and Node.js 24 are required. No pip or npm packages. Run in a fresh copy because the tools overwrite generated files.

    python3 -m unittest
    python3 verify.py
    python3 dashboard.py

The offline smoke test passes the schema directly and writes fixture.json. The dashboard always uses the recorded live.json. To test the actual shared handoff, start [Meko](https://docs.mekodata.ai/quick-start/) with meko-cli on PATH. The verified run used Linux x64 Meko 1.20261215.0.

    python3 verify.py --live
    python3 dashboard.py

Live mode leaves a new datapack for inspection, replaces live.json on success and has no offline fallback. Both processes use one local Meko identity. A missing or ambiguous decision stops generation. The feature uses explicit field vocabularies to keep arbitrary retrieved text out of generated code.
