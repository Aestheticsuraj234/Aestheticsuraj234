<p>
<picture>
<source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="assets/intro-mobile-dark.svg">
<source media="(max-width: 767px)" srcset="assets/intro-mobile-light.svg">
<source media="(prefers-color-scheme: dark)" srcset="assets/intro-dark.svg">
<img src="assets/intro-light.svg" width="100%" alt="Suraj Kumar Jha. Full-stack and AI engineer. I build complete systems in public, then teach how they work.">
</picture>
</p>

I work mostly in TypeScript and Java, across product interfaces, backend systems and AI agents. I publish the code for what I build and teach it on [YouTube](https://youtube.com/@codebysuraj) and at [ChaiCode](https://chaicode.com).

## Selected systems

Each one is built in chapters. Every chapter has its own branch and write-up, so the design decisions are open to read.

<a href="https://github.com/Aestheticsuraj234/arena"><picture>
<source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="assets/arena-mobile-dark.svg">
<source media="(max-width: 767px)" srcset="assets/arena-mobile-light.svg">
<source media="(prefers-color-scheme: dark)" srcset="assets/arena-dark.svg">
<img src="assets/arena-light.svg" width="100%" alt="Arena. Remote code execution engine. An API queues each job, a worker runs it in a locked-down container, and the verdict returns to the client.">
</picture></a>

Supports six languages and existing Judge0 clients. Sandboxes have no network, a read-only disk and no capabilities, and [the tests try to break out](https://github.com/Aestheticsuraj234/arena/blob/main/packages/engine/test/docker/sandbox.test.ts). [Architecture](https://github.com/Aestheticsuraj234/arena/blob/main/docs/ARCHITECTURE.md)

<a href="https://github.com/Aestheticsuraj234/vidflow"><picture>
<source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="assets/vidflow-mobile-dark.svg">
<source media="(max-width: 767px)" srcset="assets/vidflow-mobile-light.svg">
<source media="(prefers-color-scheme: dark)" srcset="assets/vidflow-dark.svg">
<img src="assets/vidflow-light.svg" width="100%" alt="Vidflow. Video pipeline. An upload is probed, transcoded, packaged and served to the player from a CDN.">
</picture></a>

Every stage has its own queue, so it scales and fails independently. [A chaos test](https://github.com/Aestheticsuraj234/vidflow/blob/main/tests/chaos/kill-workers.test.ts) kills a worker in the middle of an encode and expects the video to finish. [Architecture](https://github.com/Aestheticsuraj234/vidflow/blob/main/docs/ARCHITECTURE.md)

<a href="https://github.com/Aestheticsuraj234/binary"><picture>
<source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="assets/binary-mobile-dark.svg">
<source media="(max-width: 767px)" srcset="assets/binary-mobile-light.svg">
<source media="(prefers-color-scheme: dark)" srcset="assets/binary-dark.svg">
<img src="assets/binary-light.svg" width="100%" alt="Binary. Self-hosted AI agents. Web and mobile apps talk to an agent, which needs approval before it uses a sandbox, a browser or your computer.">
</picture></a>

Works with OpenAI, Anthropic and Google models, connects tools over MCP, and keeps long-term memory in Postgres with pgvector. [Architecture](https://github.com/Aestheticsuraj234/binary/blob/main/docs/ARCHITECTURE.md)

<a href="https://github.com/Aestheticsuraj234/payments-microservices-springboot"><picture>
<source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="assets/payments-mobile-dark.svg">
<source media="(max-width: 767px)" srcset="assets/payments-mobile-light.svg">
<source media="(prefers-color-scheme: dark)" srcset="assets/payments-dark.svg">
<img src="assets/payments-light.svg" width="100%" alt="Payments. Spring Boot microservices. The gateway calls a transfer saga, wallets keep the ledger, and an outbox sends events through Kafka to email.">
</picture></a>

Covers idempotency keys, sagas with compensation, a transactional outbox, circuit breakers and distributed tracing. [Architecture](https://github.com/Aestheticsuraj234/payments-microservices-springboot/blob/main/docs/architecture.md)

## More work

| Project | What it is |
| :-- | :-- |
| [vibecode-playground](https://github.com/Aestheticsuraj234/vibecode-playground) | Browser IDE with a terminal and local AI completion. Next.js, WebContainers, Monaco, Ollama. |
| [chaicode-pr-reviewer](https://github.com/Aestheticsuraj234/chaicode-pr-reviewer) | AI reviewer for GitHub pull requests. Next.js, Octokit, Pinecone, Inngest. |
| [chaibook-llm](https://github.com/Aestheticsuraj234/chaibook-llm) | Chat with your own sources, in the style of NotebookLM. Next.js, Express, Pinecone, Inngest. |
| [node-to-node](https://github.com/Aestheticsuraj234/node-to-node) | Visual workflow builder with webhooks. Next.js, React Flow, LangGraph, Inngest. |
| [postman-clone](https://github.com/Aestheticsuraj234/postman-clone) | Client for testing REST APIs and WebSockets. Next.js, Prisma, Monaco, Zustand. |
| [btree-struct](https://github.com/Aestheticsuraj234/btree-struct) | Page-based B+ tree storage engine. Rust. |

[All repositories, most starred first](https://github.com/Aestheticsuraj234?tab=repositories&sort=stargazers)

## Teaching

- [Java labs](https://github.com/Aestheticsuraj234/chaicode-java-labs): 47 exercises checked by 279 JUnit tests, forked more than 250 times.
- [Mobile development](https://github.com/Aestheticsuraj234/chaicode-mobiledev-2026): React Native and Expo, including navigation, offline storage and notifications.
- [Low-level design for an AI-driven world](https://github.com/Aestheticsuraj234/lld-for-ai-driven-app): notes and code from a ChaiCode webinar.

## Contact

[LinkedIn](https://www.linkedin.com/in/suraj-kumar-jha-875744250), [YouTube](https://youtube.com/@codebysuraj) or [Instagram](https://www.instagram.com/suraj.jha.insta_/).
