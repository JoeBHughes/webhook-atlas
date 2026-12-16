# Webhook Atlas

Developer docs for receiving webhooks from two media platforms, Mux and Twitch, built as a system: generated reference, tested code, a contract check between official sources and a docs health dashboard.

Site: https://joebhughes.github.io/webhook-atlas/

## What a webhook is

A webhook is a message one service sends to another the moment something happens.

You give a platform like Mux or Twitch a web address that belongs to you. When an event occurs, the platform sends a short message to that address, and your system acts on it. Think of a doorbell. Without one, you'd check the front door every few minutes. That's called polling. A webhook rings when someone's there.

Here's what that looks like on these two platforms:

| When this happens | The platform sends | What your system can do |
|---|---|---|
| A video finishes processing | Mux `video.asset.ready` | Publish the video on your site |
| Processing fails | Mux `video.asset.errored` | Mark the upload as failed and alert support |
| A live stream starts | Mux `video.live_stream.active` or Twitch `stream.online` | Notify followers, or switch a page to "live now" |
| A live stream ends | Mux `video.asset.live_stream_completed` or Twitch `stream.offline` | Publish the recording |
| Someone follows a channel | Twitch `channel.follow` | Thank them on screen or update a dashboard |
| A user removes your app's access | Twitch `user.authorization.revoke` | Stop using their data |

Because the web address is public, anyone could send it a fake message. Each platform signs its messages with a secret so your system can check they're genuine, and most of these docs are about doing that check correctly. For more, including notes for admins, see [What a webhook is and when to use one](docs/concepts/what-is-a-webhook.md).

## Why it exists

Partner developers integrating with a media platform hit the same wall: every platform signs, wraps and retries webhooks a little differently. Mux signs a timestamp and the body. Twitch signs a message ID, a timestamp and the body, and adds a verification challenge and revocations. Docs that treat each platform as a one-off drift, and the drift shows up as broken integrations.

Webhook Atlas treats the docs like product infrastructure. Scripts generate the reference from each platform's own code. People write the guides. CI checks both on every change.

## What's in it

| Part | What it does |
|---|---|
| Reference | 197 Mux event types, 49 Twitch EventSub subscription types, 48 endpoint groups and Mux's playback asset URLs, generated from the Mux Node SDK and the Twitch CLI |
| Guides | 6 how-to guides, 2 concept pages and a troubleshooting table for signature failures |
| Tested code | Signature verification in Python and Node, a two-platform receiver and a Mux publish flow. 20 signature test vectors, 10 receiver tests |
| Contract check | Compares each platform's CLI examples with its SDK types on every build |
| Content model | A front matter schema, page templates and stable IDs that link events to the endpoints that manage the same object |
| For AI agents | `llms.txt`, `index.json` with the event-to-endpoint graph, a Markdown copy of every page and the JSON Schemas |
| Health dashboard | Coverage, check results, test results and the agent build test, built from CI reports |
| Agent build test | Asks a model to build a receiver with and without these docs, then scores each one with the receiver tests. First run: 50 out of 50 tests passed either way |

## What the contract check found

The Mux CLI's example events and the Mux SDK's webhook types disagree in 9 places that break a strict validator:

- The CLI sends a static rendition's `filesize` as a string. The SDK's webhook types say number. The SDK's own REST type for the same field says string.
- For `video.live_stream.connected`, `recording` and `disconnected`, the CLI sets `data.status` to the event name. The SDK allows only `active`, `idle` or `disabled`.
- For `video.live_stream.simulcast_target.deleted`, the CLI sends a status the SDK doesn't allow.

The CLI can also send only 43 of the SDK's 197 event types, so partners can't test the other 154 locally. Every finding, with file and line evidence, is on the [contract check page](docs/reference/contract-findings.md).

These are differences between two official sources. They don't say which one matches what Mux's servers send.

## How it's built

```
data/                 extracted specs, schemas and example payloads
docs/                 the pages: written ones and generated ones
  _model/             front matter schema
  _templates/         templates for written pages
snippets/             the code shown in the guides, as real files
tests/                signature vectors, snippet tests, receiver tests
scripts/              extract, generate, check and build
agent_test/           the agent build test
reports/              check results the dashboard reads
```

The build runs in this order: extract, rebuild examples, contract check, findings page, reference pages, indexes, test vectors, docs checks, tests, site.

```bash
pip install -r requirements.txt
python scripts/build_all.py
node --test tests/test_snippets.mjs
```

To re-extract from fresh copies of the sources:

```bash
git clone --depth 1 https://github.com/muxinc/mux-node-sdk vendor/mux-node-sdk
git clone --depth 1 https://github.com/twitchdev/twitch-cli vendor/twitch-cli
python scripts/build_mux_schema.py vendor/mux-node-sdk
python scripts/build_all.py --refresh vendor/mux-node-sdk vendor/twitch-cli
```

CI does this every Monday. If a new SDK release breaks a CLI example in a way no reviewer has explained, the build fails.

## What the agent build test found

A Claude model (claude-sonnet-5-5) built 5 receivers without the docs and 5 with them. All 10 passed all 10 receiver tests: 50 out of 50 tests without the docs and 50 out of 50 with them.

So this test doesn't show the docs helping. The model already knows how Mux and Twitch sign webhooks, because both platforms are well documented in public. A test that measures docs needs tasks a model can't solve from memory. The contract findings are a good candidate: a receiver that adds up Mux file sizes, or routes live stream events on `data.status`, would break on what the CLI actually sends.

## Run the agent build test

You need an Anthropic API key. The test runs model-written code on your machine. It only listens on `127.0.0.1`, but read `agent_test/runs/` before you share anything.

```bash
python agent_test/run_agent_test.py --trials 5
python scripts/build_site.py
```

Results go to `reports/agent-test.json` and the dashboard.

## Sources

Extracted from public, official repositories:

- [muxinc/mux-node-sdk](https://github.com/muxinc/mux-node-sdk) at `608582f`, Apache-2.0
- [muxinc/cli](https://github.com/muxinc/cli) at `0352a3d`, for the example events in `scripts/mux_examples.py`
- [twitchdev/twitch-cli](https://github.com/twitchdev/twitch-cli) at `fd7dac6`, Apache-2.0

Platform behavior comes from [Mux: Verify webhook signatures](https://www.mux.com/docs/core/verify-webhook-signatures), [Mux: Listen for webhooks](https://www.mux.com/docs/core/listen-for-webhooks), [Twitch: Handling webhook events](https://dev.twitch.tv/docs/eventsub/handling-webhook-events) and [Twitch: Managing subscriptions](https://dev.twitch.tv/docs/eventsub/manage-subscriptions/).

This is an independent project. It isn't affiliated with Mux or Twitch.

## License

MIT
