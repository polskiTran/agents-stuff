# agents-stuff

agent skills and prompts collected from x, one file per entry.

## Skills

### automation

| name | author | description |
| --- | --- | --- |
| [better-github-skill](skills/automation/better-github-skill.md) | [@avgvstvs96](https://x.com/avgvstvs96) | A skill with scripts (pr-snapshot, pr-threads, pr-watch, ci-failures) so agents use gh in one bounded call instead of long loops, built from analysis of 1,800+ real agent gh calls. |
| [hermes-agent skills](skills/automation/hermes-agent-skills.md) | [NousResearch](https://github.com/NousResearch) | Nous Research's official Hermes Agent skill library across built-in skills/ and heavier or niche optional-skills/. |
| [lever](skills/automation/lever.md) | [@_Evan_Boyle](https://x.com/_Evan_Boyle) | GitHub's Copilot plugin of skills and automations for building feedback loops for coding agents, mined from engineers' pooled session history. Shared by @_Evan_Boyle. |

### coding

| name | author | description |
| --- | --- | --- |
| [anti-slop](skills/coding/anti-slop.md) | [@dillon_mulroy](https://x.com/dillon_mulroy) | @dillon_mulroy's vendored Oxlint ruleset and install-anti-slop skill for rejecting low-signal TS/JS patterns (README notes cloudflare/oxlint-config adopted most rules). |
| [antithesis-skills](skills/coding/antithesis-skills.md) | [@GeoffreyHuntley](https://x.com/GeoffreyHuntley) | Antithesis's skill pack for researching, setting up, launching and triaging Antithesis tests to catch correctness faults. @GeoffreyHuntley says it's useful even without the full Antithesis platform. |
| [code-like-luke](skills/coding/code-like-luke.md) | [@LukeParkerDev](https://x.com/LukeParkerDev) | @LukeParkerDev's /code-like-luke OpenCode slash command for happy-path-first, use-case-oriented design with clear orchestration and strong interfaces. He calls it a 'free deslop alpha'. |
| [coding-standards.md and errors.md](skills/coding/coding-standards-and-errors.md) | [@dillon_mulroy](https://x.com/dillon_mulroy) | Two portable agent docs @dillon_mulroy carries from project to project instead of many skills: coding standards (monorepo boundaries and more) and error design principles for messages that help humans and agents. |
| [humanlayer/skills](skills/coding/humanlayer-skills.md) | [humanlayer](https://github.com/humanlayer) | HumanLayer's pack of 7 coding-agent skills: rpi, show-me, visual-pr, improve-claude-md, narrow-react-prop-types, build-iterated-agentic-loop and design-control-loop. |
| [modern-web-guidance](skills/coding/modern-web-guidance.md) | [@ctatedev](https://x.com/ctatedev) | @ctatedev's skill in vercel-labs/agent-browser that looks up Chrome's Modern Web Guidance, applies it to frontend code, then checks the built page in a real browser for layout shift, reduced motion, dark mode and dialog focus, reporting each rule with evidence. |
| [prune-tests](skills/coding/prune-tests.md) | [@mazeincoding](https://x.com/mazeincoding) | @mazeincoding's /prune-tests skill from caldoai/skills that finds and removes tests that guard no behavior: tests that change whenever the implementation does, assert deleted features stay gone, or can never fail. |
| [react-doctor](skills/coding/react-doctor.md) | [@milliondotjs](https://x.com/milliondotjs) | Million's deterministic CLI and agent skill that scans React projects for state, effect, performance, duplicate JSX, security and accessibility issues. |
| [shadcn/improve](skills/coding/shadcn-improve.md) | [shadcn](https://github.com/shadcn) | shadcn's skill that uses a strong model to audit a codebase and write self-contained markdown plans for cheaper models to execute. |
| [show-me](skills/coding/show-me.md) | [humanlayer](https://github.com/humanlayer) | HumanLayer's /show-me skill that explains the current topic visually with diagrams, pseudocode, call trees, component trees and focused HTML artifacts. |
| [ub-mode](skills/coding/ub-mode.md) | [@unclebobmartin](https://x.com/unclebobmartin) | Uncle Bob's coding skill that enforces 'first make it work, then make it right, then follow practice', loosely based on poteto's pstack rules and paired with his crapper, dryer and mutator quality-gate tools. |
| [vercel-react-best-practices](skills/coding/vercel-react-best-practices.md) | [vercel-labs](https://github.com/vercel-labs) | Vercel's React and Next.js performance skill with 70 rules across 8 prioritized categories from eliminating async waterfalls to bundle and render optimization. |

### design

| name | author | description |
| --- | --- | --- |
| [anatomy](skills/design/anatomy.md) | [@wheresryan22](https://x.com/wheresryan22) | @wheresryan22's skill that turns a one-line idea into an interactive isometric figure of the working machine behind it in SVG, WebGL or 3D. |
| [diorama ui skills](skills/design/diorama-ui-skills.md) | [@domgor](https://x.com/domgor) | Claude skills (design-component, diorama-ui-craft, review-ui and more) from the open-source Diorama design system, featured in a Codrops guide by Jakub Otcenas on building with Paper and Claude Code agents that know your taste. @domgor shared the writeup. |
| [dxe-hiring-manager-bar](skills/design/dxe-hiring-manager-bar.md) | [@_kejk](https://x.com/_kejk) | @_kejk's skill that reviews a job-seeking portfolio against a hiring manager's bar: whether someone can quickly find the work, understand what the candidate contributed, and decide to interview. It then recommends specific changes in order of importance. |
| [emilkowalski/skills](skills/design/emilkowalski-skills.md) | [@emilkowalski](https://x.com/emilkowalski) | @emilkowalski's pack of 17 UI and animation skills for designers and engineers, including emil-design-eng, animate-expo, choreograph, fix-layout-shift and learn-taste. |
| [good-rag](skills/design/good-rag.md) | [@jeanxcrj](https://x.com/jeanxcrj) | @jeanxcrj's typesetting tool and agent skill for evening out paragraph rags (the uneven ends of lines) by adjusting letter spacing, word spacing and line breaks without changing the words. Works in InDesign, Figma, websites and slides. The site (https://goodrag.design/) also offers a browser tool, a PDF editor and an InDesign script; the agent skill itself is published at https://goodrag.design/SKILL.md. |
| [ibelick/skills](skills/design/ibelick-skills.md) | [@Ibelick](https://x.com/Ibelick) | @Ibelick's pack of 14 skills for making UI and product visuals with agents. extract-taste rebuilds a site, image or video's palette, type and key elements as a live code canvas. Also session-reels, filming-software, photographing-software, device-frames, create-canvas, component-canvas, create-design-md, improve-ui, ui-skills-root, baseline-ui, and fixes for accessibility, metadata and motion performance. |
| [impeccable](skills/design/impeccable.md) | [pbakaus](https://github.com/pbakaus) | Paul Bakaus's design skill and 63-rule deterministic slop detector with playbooks like critique, audit, polish, distill and bolder. |
| [interface-bts](skills/design/interface-bts.md) | [@Nomandsign](https://x.com/Nomandsign) | A skill that draws a spec poster of an interaction in a React project, pausing the real component at key moments and annotating dimensions, easing curves and timings. @Nomandsign's post links an essay on designing it like an app with two users, the human and the agent. |
| [jakubkrehel/skills](skills/design/jakubkrehel-skills.md) | [@jakubkrehel](https://x.com/jakubkrehel) | @jakubkrehel's pack of 17 interface design skills covering UI, motion, typography, color, accessibility, layout and product writing. |
| [joe-bell/skills (apple-web-app)](skills/design/joe-bell-skills.md) | [@joebell_](https://x.com/joebell_) | @joebell_'s public skills repo, led by apple-web-app for building web apps that feel native in iOS, iPadOS and macOS Safari, plus letterboxd-diary and elron. |
| [layers](skills/design/layers-skills.md) | [jamiemill](https://github.com/jamiemill) | Jamie Mill's 9-skill product design toolkit across the seven Layers of Product Design from observed behaviour and user needs up to interaction flow and surface. |
| [lieflat-charts](skills/design/lieflat-charts.md) | [@lieflat_3](https://x.com/lieflat_3) | An open-source data-visualization and report skill that makes polished, interactive HTML charts (60+ chart types, mono plus three color themes) for Claude Code, Codex and other agents. Post by @lieflat_3 is in Chinese. |
| [outtrue](skills/design/outtrue.md) | [@jakubkrehel](https://x.com/jakubkrehel) | @jakubkrehel's outtrue package of Oxlint rules that keep code on a design system: tokens, props, imports and composition. Every error names the fix, so agents and people can correct it in the same run. Written up in the Interfaces issue [Building an agent-first design system](https://interfaces.dev/magazine/issues/building-an-agent-first-design-system). Shared by @lukeshiels. |
| [prefer-container-queries](skills/design/prefer-container-queries.md) | [@flornkm](https://x.com/flornkm) | Steers agents to Tailwind container queries over viewport breakpoints so components adapt to their container's width wherever they're placed. @flornkm's first published skill. |
| [shadcn](skills/design/shadcn-ui-skill.md) | [shadcn-ui](https://github.com/shadcn-ui) | Official project-aware shadcn/ui skill for searching registries, adding, composing and fixing components using project config context and built-in variants. |
| [taste-skill](skills/design/taste-skill.md) | [@lexnlin](https://x.com/lexnlin) | @lexnlin's design and copywriting skill pack with design references, imagery and automated browser visual self-checks at desktop, tablet and phone widths. |
| [tufte-vdqi](skills/design/tufte-vdqi.md) | [@nurijanian](https://x.com/nurijanian) | @nurijanian's plugin of two skills, tufte-critique and tufte-chart, that score agent charts against Edward Tufte's VDQI rules and rebuild them as lean SVGs: drop extra gridlines, legends and 3d bars, use range-frame axes and direct labels. |

### meta

| name | author | description |
| --- | --- | --- |
| [be-ambitious](skills/meta/be-ambitious.md) | [@daniel_mac8](https://x.com/daniel_mac8) | /be-ambitious rewrites a task into a deeper version of itself, not a bigger one, by naming what a top professional would do, their raw sources, methods and what would prove the result right. Adapted by @daniel_mac8 from Felix Rieseberg's prompt. |
| [creative-ideation](skills/meta/creative-ideation.md) | [NousResearch](https://github.com/NousResearch) | SHL0MS's ideation skill from hermes-agent that routes a situation to one named creative method, discards the first three ideas as slop and pushes for specific mechanisms. |
| [improve-claude-md](skills/meta/improve-claude-md.md) | [humanlayer](https://github.com/humanlayer) | HumanLayer's /improve-claude-md skill that rewrites CLAUDE.md files with conditional <important if> blocks to improve instruction adherence. |
| [move-37](skills/meta/move-37.md) | [@daniel_mac8](https://x.com/daniel_mac8) | @daniel_mac8's /move-37 skill, named after AlphaGo's famous move. Before any code, it restates the real problem, names hidden assumptions, then offers three structurally different approaches: the strongest conventional baseline, one that dissolves the problem upstream, and a grounded non-obvious Move 37. It scores tradeoffs, recommends one, and waits for you to choose. |
| [pstack](skills/meta/pstack.md) | [@poteto](https://x.com/poteto) | @poteto's skill pack for high-quality agent coding (poteto-mode, /correct, /architect, /recall, /sharpen, /benchmark-checklist and more). The 0.15.9 release post adds /correct, which turns repeated corrections into architecture, types and checks; @DmitriyLeybel also posted an Opus-written deep dive on it. The state-machine follow-up pairs /create-formal-verification-skill, which generates project-local checks for a scoped property, with /statechart, which checks TLA+ models and visualizes user flows as Mermaid statecharts with shortest paths to rule violations. |
| [socratic-tutor](skills/meta/socratic-tutor.md) | [@injaneity](https://x.com/injaneity) | Jane Street's socratic-tutor skill that turns an agent into a strict personal tutor: a diagnostic, a skill map with levels 0-5, one question at a time, spaced review, and a final assessment. Shared by @injaneity. |

### research

| name | author | description |
| --- | --- | --- |
| [last30days](skills/research/last30days.md) | [mvanhorn](https://github.com/mvanhorn) | Matt Van Horn's skill that researches the last 30 days of a topic across Reddit, X, YouTube transcripts, HN, Polymarket, GitHub, arXiv, jobs pages and patents. |
| [research-depth](skills/research/research-depth.md) | [@Vtrivedy10](https://x.com/Vtrivedy10) | @Vtrivedy10's /research-depth skill for doing research like a good PhD student, in the spirit of Matt Might's illustrated guide to a Ph.D. It picks one idea, names the edge of what is known, goes one layer deeper before going wider, lets evidence pick the next step, parks tangents, and reports what is now known that was not before instead of spreading effort across shallow directions. |
| [web-search](skills/research/web-search.md) | [@cancelik](https://x.com/cancelik) | A harness-agnostic skill that searches Google or DuckDuckGo through a local browser (CDP) and reads selected pages as Markdown, as a free alternative to paid search services. By @cancelik. |

### security

| name | author | description |
| --- | --- | --- |
| [security-audit](skills/security/security-audit.md) | [@CloudflareDev](https://x.com/CloudflareDev) | Cloudflare's open-source skill that turns a coding agent into a team of security auditors, running a six-phase audit from recon and coverage-led hunting to independently verified findings and reports. Posted by @CloudflareDev; it seeded Cloudflare's vulnerability discovery harness. |

### writing

| name | author | description |
| --- | --- | --- |
| [anti-slop writing skills (top 10)](skills/writing/anti-slop-skills-roundup.md) | [@juampitech](https://x.com/juampitech) | @juampitech's ranked list of ten anti-slop writing skills: stop-slop, no-ai-slop, humanizer (blader), unslop, slopbeth, humanizer (Aboudjem), deslop, anti-slop, humanize and anti-ai-slop-writing. Links in the order of the post. |
| [attention-kind output style](skills/writing/attention-kind.md) | [@daniel_mac8](https://x.com/daniel_mac8) | An ADHD-friendly Claude Code output style from @alexgreensh's attention-span repo: answer first, short, arrow-marked points with bold key words. @daniel_mac8 cites 43% shorter output with the same coding pass rate. |
| [clean-copy](skills/writing/clean-copy.md) | [@chaotictransfem](https://x.com/chaotictransfem) | @chaotictransfem's skill for cutting interface copy that shouldn't exist, such as captions that restate a label, hints that pre-empt a worry the user never had, and warnings that are scar tissue from a fixed bug. The skill text lives at https://paste.rachel.systems/ukogokijaz.md. |
| [simplified technical english skills](skills/writing/simplified-technical-english-skills.md) | [@andrew_n_carr](https://x.com/andrew_n_carr) | @andrew_n_carr's roundup of community skills built on ASD-STE100 Simplified Technical English to curb agents' invented jargon: a Claude skill, an STE skill kit, writing styles, a runbook skill and an STE checker. |
| [write-like-leopold](skills/writing/write-like-leopold.md) | [@reach_vb](https://x.com/reach_vb) | A Codex skill for drafting high-stakes investor, partner and incident communications in a direct, candid register inspired by Leopold Aschenbrenner's LP letter. Shared by @reach_vb as a gist. |

## Prompts

### coding

| name | author | description |
| --- | --- | --- |
| [dara's agents.md (excerpt)](prompts/coding/dara-agents-md.md) | [@daradoescode](https://x.com/daradoescode) | An excerpt of @daradoescode's AGENTS.md for the Weaver widget framework: named concepts (landmine, receipt, tripwire, simple, obvious) and build philosophies. Her linked X article walks through how she wrote it. |
| [delete-comment](prompts/coding/delete-comment.md) | [@mattpocockuk](https://x.com/mattpocockuk) | @mattpocockuk's prompt that audits every code comment as tautology, excuse, stale or decision record, then deletes or files issues, moves decisions into ADRs, adds a ratcheting lint rule that bans all comments, and creates a /delete-comment skill so the sweep can be repeated. |
| [dockerfile layer caching](prompts/coding/dockerfile-layer-caching.md) | [@DanielLockyer](https://x.com/DanielLockyer) | @DanielLockyer's prompt of the day to review a Dockerfile and optimise it for layer caching, minimising invalidation so small changes don't force full rebuilds. |
| [e2e-first testing rules](prompts/coding/e2e-first-testing-rules.md) | [@anshnanda](https://x.com/anshnanda) | AGENTS.md testing rules from @anshnanda: no post-hoc unit tests, prefer E2E tests that produce a verifiable artifact, and list failure modes before writing isolated code. |
| [fix sequential async calls](prompts/coding/fix-sequential-async-calls.md) | [@_dylanga](https://x.com/_dylanga) | A one-line prompt from @_dylanga that scans hot paths for needless sequential async calls; he says the diffs are easy to review. |
| [judge agent prompt](prompts/coding/judge-agent-prompt.md) | [@mitchellh](https://x.com/mitchellh) | @mitchellh's adversarial system prompt excerpt for a "judge" review agent that assumes the author's code is broken until proven otherwise. |
| [justify yourself](prompts/coding/justify-yourself.md) | [@elithrar](https://x.com/elithrar) | Two prompts from @elithrar that force the agent to justify its work: a call graph of changes vs main, and a stack-ranked review of every test with removal candidates. |
| [marcos hernanz's agents.md](prompts/coding/marcos-agents-md.md) | [@MarcosHernanz](https://x.com/MarcosHernanz) | @MarcosHernanz's full AGENTS.md after ~60B tokens: no backward compatibility, the simplest implementation, grow in layers, prefer established libraries, long-term architecture. He says he only uses it on side projects. |
| [ontological codebase audit](prompts/coding/ontological-codebase-audit.md) | [@GrantSlatton](https://x.com/GrantSlatton) | @GrantSlatton's prompt to audit a codebase and enumerate every place where code works around an underlying ontological issue. Shared by @mpopv (https://x.com/mpopv/status/2135431767234589113). |
| [precise naming](prompts/coding/precise-naming.md) | [@usgraphics](https://x.com/usgraphics) | A CLAUDE.md naming rule from @usgraphics: every name must use precise professional vocabulary, 'the word a 1972 IBM engineer would write in a specification'. |
| [web font optimization](prompts/coding/web-font-optimization.md) | [@shuding](https://x.com/shuding) | @shuding's full prompt for shrinking a site's web fonts (subsetting, axis trimming, core/extended split with unicode-range) while proving rendering stays pixel-identical. |

### design

| name | author | description |
| --- | --- | --- |
| [app polish](prompts/design/app-polish.md) | [@emilkowalski](https://x.com/emilkowalski) | @emilkowalski's prompt to polish an app by testing it in the browser at different widths, with touch emulation and a throttled 3G connection, then fixing what looks broken or feels off, saving before and after screenshots, and sending a summary. |
| [describe the ux](prompts/design/describe-the-ux.md) | [@steveruizok](https://x.com/steveruizok) | @steveruizok's ask to have an agent describe the UX of your application completely, which surfaces inconsistencies, bugs and design errors. He packaged it as a /product-description skill. |
| [layout shift](prompts/design/layout-shift.md) | [@emilkowalski](https://x.com/emilkowalski) | @emilkowalski's prompt to load every page on a slow connection with cache disabled, at mobile and desktop widths, record layout shifts (fonts, images, data, buttons, numbers that change width, skeleton sizes), recheck after interactions, fix the causes, and record a before and after video of each fix. |
| [llm ui smells](prompts/design/llm-ui-smells.md) | [@newsycombinator](https://x.com/newsycombinator) | birep's gist 'LLM UI Smells & How to Avoid Them', written as text to feed to agents. It explains why models produce UI slop, catalogues 8 smells (monospace eyebrows, prompt context leaking into copy, pulsing badges, purple gradients, nested cards, emoji headers, marketing copy, the 'tasteful AI' indie look), and ends with an audit checklist and a summary rule. Shared on X by the Hacker News bot @newsycombinator, which linked the gist and the HN thread (https://news.ycombinator.com/item?id=50783703). |
| [taste and design decisions](prompts/design/taste-and-design-decisions.md) | [@trq212](https://x.com/trq212) | @trq212's prompt to avoid slop: while implementing, the agent keeps a running list of taste and design decisions that weren't in the user's prompt, then reports them at the end along with the other options it considered. |
| [ux, dx and ax agents.md lines](prompts/design/ux-dx-ax-agents-md-lines.md) | [@Voxyz_ai](https://x.com/Voxyz_ai) | Two AGENTS.md lines from @Voxyz_ai: cut taglines and helper text, and make decisions that improve user, developer and agent experience together. |

### meta

| name | author | description |
| --- | --- | --- |
| [agent-ergonomic system plan](prompts/meta/agent-ergonomic-system-plan.md) | [@doodlestein](https://x.com/doodlestein) | @doodlestein's follow-up prompt for after an agent drafts a project plan: rework the design so the system is agent-intuitive, agent-ergonomic and agent-accretive. |
| [expert prompt rewrite (spanish)](prompts/meta/expert-prompt-rewrite-es.md) | [@Adamaestr0_](https://x.com/Adamaestr0_) | A Spanish version of Felix Rieseberg's 'be more ambitious' suffix: add four lines asking what an expert would do, then have Claude rewrite your prompt. Posted by @Adamaestr0_. |
| [life-plan prompt](prompts/meta/life-plan-prompt.md) | [@Yooeec3](https://x.com/Yooeec3) | @Yooeec3's Chinese prompt: paste a link to an article into GPT or Claude and ask what your life will look like in 10 years if you follow its principles, plus a step-by-step plan. In the post the article is @antibearthesis's X article 'How to master the game of money' (https://x.com/antibearthesis/status/2130369758831034744). |
| [master prompt (fix any vibecoded project)](prompts/meta/master-prompt-vibecoded-project.md) | [@gabriel1](https://x.com/gabriel1) | @gabriel1's long 'master prompt', published as an X article, for fixing a vibecoded project of any kind. It rereads every past prompt with strong recency bias, works out the real intent, zooms out and questions big-picture decisions, simplifies ruthlessly, makes what people see dead simple, proves the result works instead of assuming it, and ends by listing what to report back first. |
| [restate my goals](prompts/meta/restate-my-goals.md) | [@poteto](https://x.com/poteto) | @poteto's frequently used prompt asking the agent to restate your goals and the problem in its own words; it later became the in-your-own-words skill in pstack. |
| [teaching prompt](prompts/meta/teaching-prompt.md) | [@geoffreylitt](https://x.com/geoffreylitt) | @geoffreylitt's prompt for learning a hard topic from an LLM: find and explain the recent Jacobian conjecture post, teach with the clarity of 3blue1brown, build intuition in layers, pause to check understanding, and ask about your math background first. It is written around that one topic, and the Jacobian explanation it pastes in ends mid-sentence ('is counterexample') in the post itself. |
| [trust your agents' work](prompts/meta/trust-your-agents-work.md) | [@poteto](https://x.com/poteto) | @poteto's paste-to-your-agent guide: invest most in codebase improvements, then static analysis, then prose, least in human review, followed by a pstack project prompt to make your code more agent friendly. |

### security

| name | author | description |
| --- | --- | --- |
| [chromium and electron cleanup](prompts/security/chromium-electron-cleanup.md) | [@dave_deguzza](https://x.com/dave_deguzza) | A Claude Code prompt from @dave_deguzza that deletes old Playwright/Puppeteer Chromium builds, sandboxes the Playwright MCP onto system Chrome, and audits Electron app versions. |

### writing

| name | author | description |
| --- | --- | --- |
| [expression audit](prompts/writing/expression-audit.md) | [@EeAkkzdtv](https://x.com/EeAkkzdtv) | @EeAkkzdtv's Chinese prompt to give ChatGPT or Claude an article, then have it find the five worst problems in how you express yourself, quoting your own words, show before and after edits, and give a 15-minute daily practice plan. In the post the article is @HussainIbarra's 'How to become dangerously well-spoken (use these 5 strategies)' (https://x.com/HussainIbarra/status/2122359603384238090). |
| [remove mannered prose](prompts/writing/remove-mannered-prose.md) | [@omarsar0](https://x.com/omarsar0) | Anthropic's documented instruction against 'mannered prose' for Claude Fable 5.1, which @omarsar0 tested to cut 'claudese'. Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1#writing-density |
| [scannable formatting](prompts/writing/scannable-formatting.md) | [@nateberkopec](https://x.com/nateberkopec) | @nateberkopec's prompt to make text more legible and scannable according to Nielsen Norman guidelines, changing only the formatting without adding, removing or paraphrasing anything. |
| [simplified technical english](prompts/writing/simplified-technical-english.md) | [@daniel_mac8](https://x.com/daniel_mac8) | @daniel_mac8's tip: tell Claude to write in ASD-STE100 Simplified Technical English and follow Zinsser's four principles of quality writing. |
| [writing-pr](prompts/writing/writing-pr.md) | [@LukeParkerDev](https://x.com/LukeParkerDev) | @LukeParkerDev's writing-pr skill for concise PR titles and bodies: mermaid diagrams, code samples and before/after tables instead of essays or 'I ran tests' notes. |
