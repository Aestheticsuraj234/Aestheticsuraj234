<picture><source media="(max-width: 767px)" srcset="assets/header-mobile.svg"><img src="assets/header.svg" width="100%" alt="Suraj Kumar Jha. I rebuild famous software to show how it works."></picture>

I'm a full-stack and AI engineer, and I teach. I pick software people use every day, build a working version, and publish the code. I teach these builds on [YouTube](https://youtube.com/@codebysuraj) and at [ChaiCode](https://chaicode.com).

## Press a key

Each one opens the repo where I rebuilt it.

<p>
<a href="https://github.com/Aestheticsuraj234/chai-gpt-build"><picture><source media="(max-width: 767px)" srcset="assets/keys/chatgpt-mobile.svg"><img src="assets/keys/chatgpt.svg" width="30%" align="top" alt="ChatGPT, rebuilt in chai-gpt-build"></picture></a><a href="https://github.com/Aestheticsuraj234/chai0-clone-build"><picture><source media="(max-width: 767px)" srcset="assets/keys/v0-mobile.svg"><img src="assets/keys/v0.svg" width="32%" align="top" alt="v0, rebuilt in chai0-clone-build"></picture></a><a href="https://github.com/Aestheticsuraj234/perplexity-clone"><picture><source media="(max-width: 767px)" srcset="assets/keys/perplexity-mobile.svg"><img src="assets/keys/perplexity.svg" width="38%" align="top" alt="Perplexity, rebuilt in perplexity-clone"></picture></a><br>
<a href="https://github.com/Aestheticsuraj234/postman-clone"><picture><source media="(max-width: 767px)" srcset="assets/keys/postman-mobile.svg"><img src="assets/keys/postman.svg" width="36%" align="top" alt="Postman, rebuilt in postman-clone"></picture></a><a href="https://github.com/Aestheticsuraj234/leetlab"><picture><source media="(max-width: 767px)" srcset="assets/keys/leetcode-mobile.svg"><img src="assets/keys/leetcode.svg" width="34%" align="top" alt="LeetCode, rebuilt in leetlab"></picture></a><a href="https://github.com/Aestheticsuraj234/discord"><picture><source media="(max-width: 767px)" srcset="assets/keys/discord-mobile.svg"><img src="assets/keys/discord.svg" width="30%" align="top" alt="Discord, rebuilt in discord"></picture></a><br>
<a href="https://github.com/Aestheticsuraj234/chaibook-llm"><picture><source media="(max-width: 767px)" srcset="assets/keys/notebooklm-mobile.svg"><img src="assets/keys/notebooklm.svg" width="38%" align="top" alt="NotebookLM, rebuilt in chaibook-llm"></picture></a><a href="https://github.com/Aestheticsuraj234/spring-boot-lovable-clone"><picture><source media="(max-width: 767px)" srcset="assets/keys/lovable-mobile.svg"><img src="assets/keys/lovable.svg" width="32%" align="top" alt="Lovable, rebuilt in spring-boot-lovable-clone"></picture></a><a href="https://github.com/Aestheticsuraj234/elevenlabs-clone"><picture><source media="(max-width: 767px)" srcset="assets/keys/elevenlabs-mobile.svg"><img src="assets/keys/elevenlabs.svg" width="30%" align="top" alt="ElevenLabs, rebuilt in elevenlabs-clone"></picture></a><br>
<a href="https://github.com/Aestheticsuraj234/vibecode-playground"><picture><source media="(max-width: 767px)" srcset="assets/keys/web-ide-mobile.svg"><img src="assets/keys/web-ide.svg" width="30%" align="top" alt="Web IDE, rebuilt in vibecode-playground"></picture></a><a href="https://github.com/Aestheticsuraj234/chaicode-pr-reviewer"><picture><source media="(max-width: 767px)" srcset="assets/keys/pr-reviewer-mobile.svg"><img src="assets/keys/pr-reviewer.svg" width="34%" align="top" alt="PR reviewer, rebuilt in chaicode-pr-reviewer"></picture></a><a href="https://github.com/Aestheticsuraj234/google-photos-springboot-clone"><picture><source media="(max-width: 767px)" srcset="assets/keys/google-photos-mobile.svg"><img src="assets/keys/google-photos.svg" width="36%" align="top" alt="Google Photos, rebuilt in google-photos-springboot-clone"></picture></a><br>
<a href="https://github.com/Aestheticsuraj234?tab=repositories&amp;sort=stargazers"><picture><source media="(max-width: 767px)" srcset="assets/keys/all-mobile.svg"><img src="assets/keys/all.svg" width="100%" align="top" alt="Every repository, most starred first"></picture></a>
</p>

## What's under the keycaps

Four systems worth reading. Each is split into chapters, and every chapter has its own branch and write-up, so you can stop at any step and see how the system looked at that point.

### [Arena](https://github.com/Aestheticsuraj234/arena) runs code from strangers

A self-hosted code execution engine for six languages. Existing Judge0 clients work with it unchanged. Postgres holds the truth and Redis only carries IDs and events, so losing Redis loses no data. It has [tests that attack the sandbox](https://github.com/Aestheticsuraj234/arena/blob/main/packages/engine/test/docker/sandbox.test.ts).

<picture><source media="(max-width: 767px)" srcset="assets/arena-mobile.svg"><img src="assets/arena.svg" width="100%" alt="Diagram: a client calls the API, the API queues the job in Redis, a worker runs it in a locked-down container, and the verdict streams back."></picture>

TypeScript, Hono, BullMQ, Docker, Postgres, Next.js. 12 chapters. Read the [architecture](https://github.com/Aestheticsuraj234/arena/blob/main/docs/ARCHITECTURE.md).

### [Vidflow](https://github.com/Aestheticsuraj234/vidflow) turns uploads into adaptive video

Seven services take a raw file to HLS playback. Video never passes through the API, and each stage has its own queue so it can scale and fail alone. One test [kills a worker in the middle of an encode](https://github.com/Aestheticsuraj234/vidflow/blob/main/tests/chaos/kill-workers.test.ts) and checks that the video still finishes.

<picture><source media="(max-width: 767px)" srcset="assets/vidflow-mobile.svg"><img src="assets/vidflow.svg" width="100%" alt="Diagram: uploads go straight to storage, then probe, parallel transcodes and packaging produce HLS for the player, with thumbnails and webhooks on the side."></picture>

TypeScript, BullMQ, FFmpeg, S3 or R2, Postgres, Next.js. 14 chapters. Read the [architecture](https://github.com/Aestheticsuraj234/vidflow/blob/main/docs/ARCHITECTURE.md).

### [Binary](https://github.com/Aestheticsuraj234/binary) gives AI agents a computer and a boss

AI coworkers you run yourself, with your own model keys. They chat, remember, use MCP tools and work on real machines. Risky steps wait for your approval, on the web or on your phone.

<picture><source media="(max-width: 767px)" srcset="assets/binary-mobile.svg"><img src="assets/binary.svg" width="100%" alt="Diagram: the web and phone apps talk to a character, which must get your approval before it uses a sandbox, browser, cloud desktop or your computer."></picture>

TypeScript, Hono, Vercel AI SDK, pgvector, Playwright, Expo, Next.js. 15 chapters. Read the [architecture](https://github.com/Aestheticsuraj234/binary/blob/main/docs/ARCHITECTURE.md).

### [Payments](https://github.com/Aestheticsuraj234/payments-microservices-springboot) moves money safely

A Spring Boot backend, ported from a Go system, with a double-entry ledger, idempotency keys, sagas and a transactional outbox.

<picture><source media="(max-width: 767px)" srcset="assets/payments-mobile.svg"><img src="assets/payments.svg" width="100%" alt="Diagram: the gateway calls the transfer saga, which holds and captures money in the wallet ledger, then events go through Kafka to email. A failed step releases the hold."></picture>

Java 21, Spring Boot, Spring Cloud, Kafka, Postgres, Redis. 13 chapters. Read the [architecture](https://github.com/Aestheticsuraj234/payments-microservices-springboot/blob/main/docs/architecture.md).

## Learn it by building

- [Java labs](https://github.com/Aestheticsuraj234/chaicode-java-labs): 47 story-based exercises checked by 279 JUnit tests. Forked more than 250 times.
- [Mobile development](https://github.com/Aestheticsuraj234/chaicode-mobiledev-2026): React Native and Expo, from the first screen to push notifications.
- [Low-level design for an AI-driven world](https://github.com/Aestheticsuraj234/lld-for-ai-driven-app): notes and code from my ChaiCode webinar.
- [LangChain and LangGraph](https://github.com/Aestheticsuraj234/langchain_langgraph): notes and workflows in JavaScript.

## Built because I wanted to know

- [BlinkOS](https://github.com/Aestheticsuraj234/30-days-30-builds/tree/main/day-01-blinkos): control a Mac with your face. Blink for the next reel, smile to like it.
- [Rooftop Runner](https://github.com/Aestheticsuraj234/30-days-30-builds/tree/main/day-05-rooftop-runner): an endless runner you play with your hands or your whole body.
- [btree-struct](https://github.com/Aestheticsuraj234/btree-struct): a page-based B+ tree storage engine in Rust.

## Say hello

[YouTube](https://youtube.com/@codebysuraj), [LinkedIn](https://www.linkedin.com/in/suraj-kumar-jha-875744250) or [Instagram](https://www.instagram.com/suraj.jha.insta_/). Found a bug in one of the builds? Open an issue in that repo.
