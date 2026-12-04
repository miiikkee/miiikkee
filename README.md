<img src="./header.svg" alt="Leming Li. AI-native product engineer." width="100%">

Most of my effort goes into what happens after the model answers. I also build with coding agents every day and hold their output to the same checks. Each project below lists the evidence I can show for it and where that evidence stops.

### Public work

| Project | What it does | Evidence |
|---|---|---|
| [**ProofLoop**](https://github.com/miiikkee/proofloop) | Reproduces a web bug in a cloud browser, has a model patch a sandboxed copy, and reruns the same browser checks. The checks decide pass or fail, not the model. | 3 of 3 recorded runs verified on the first attempt. One demo site, hackathon prototype. |
| [**AgentChoice**](https://github.com/miiikkee/agentchoice) · [site](https://miiikkee.github.io/agentchoice/) | A study of paid placement in shopping agents: can advertisers buy an agent's attention without hurting the consumer? | 425 simulated tasks, 3 experiments. A relevance floor raised paid picks from 7 to 10 of 75, but utility fell. `audit.py` reproduces every number. |
| [**JobTracker**](https://github.com/miiikkee/jobtracker) | A Chrome extension from my own job search. It syncs application status from Gmail and writes interview prep for each role. | No server. Data stays in the browser. Read-only Gmail scope. |
| [**NYC Tennis Finder**](https://github.com/miiikkee/tennis_bot) · [live](https://miiikkee.github.io/tennis_bot/) | Open tennis court slots across New York in one page. | 5 booking systems, refreshed hourly. A failed source keeps its last good data. |
| [**VaR Model Validation**](https://github.com/miiikkee/VaR-model-validation) | Value-at-Risk backtesting in R: Kupiec test, Expected Shortfall. | Learning project. |

### Private work (walkthroughs on request)

- **Our Orbit**: a private photo space for two people. Next.js, PostgreSQL and private S3 storage. Freezing a space is a state machine enforced by database triggers. Its v0.4.2 report records 13/13 unit, 27/27 integration and 5/5 TLS tests passing.
- **TennisMatch iOS**: a native SwiftUI client with a typed OpenAPI client, Sign in with Apple and Google, and XCTest/XCUITest in CI. Pre-release.
- **LIBRA**: a Three.js personal site where a particle field forms a portrait as you scroll. [Live prototype](https://cosmic-portfolio-eta.vercel.app)

### Tools

Python, TypeScript, Swift, R · Next.js, React, SwiftUI, FastAPI · PostgreSQL, S3 · Claude API and Bedrock, Inspect AI, Playwright · Docker, GitHub Actions
