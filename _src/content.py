"""All text on the site. **bold** and [label](url) are supported.

How it is written: open with the problem, then the judgment, then the result. First person, plain words, and the price of each
choice next to the choice. Of all organizations only Auburn University is named (and the National Science Foundation, for the proposal);
the others are described. LinkedIn carries the names."""
AX = "https://arxiv.org/abs/"
GH = "https://github.com/jahidul-arafat/"

CONTACT = [
    ("LinkedIn", "https://www.linkedin.com/in/jahidul-arafat-791a7490/"),
    ("GitHub", "https://github.com/jahidul-arafat"),
    ("Google Scholar", "https://scholar.google.com/citations?user=jwpzeJ8AAAAJ"),
    ("ORCID", "https://orcid.org/0009-0009-4657-6439"),
]

TAGLINE = "I design systems that hold up on their busiest day, and study how to keep AI on its task when someone tries to push it off."

INTRO = [
    "I am a **fractional CTO** and a **PhD student in AI safety** at Auburn University, USA, where I hold the [Presidential Graduate Research Fellowship](presidential-fellowship.jpg). I advise a chief executive, a CTO and their team leads, and direct about 20 people in three countries. I also researched the AI arms race for a proposal submitted to the U.S. National Science Foundation.",
    "AI now drafts much of the code and the text. My work is the judgment around it: choosing the right problem, setting the limits, directing the agents, and deciding when an answer is good enough to act on.",
    "I am most useful when an AI product works in the demo but is not safe to release, when a system must survive its busiest day, or when an audit is coming.",
]

# title, years, one or two sentences, link
SELECTED = [
    ("AI in office work", "2025 to present", "Invoices, sales leads and staff questions. The invoice error rate fell from 7% to 1%, and the time to find an answer from 20 minutes to 30 seconds.", "projects.html#impact"),
    ("A payment system made ready for PCI-DSS", "2021 to 2022", "My team and I reviewed the system from architecture to source code, redesigned it for PCI-DSS, in the cloud and on-premises, and released it.", "projects.html#payments"),
    ("Live cricket, designed for ten million viewers at once", "2022 to 2024", "Most of the audience arrives within minutes, and a failure during play cannot be repaired later. I designed the cloud platform and sized it for that moment.", "projects.html#streaming"),
    ("Inside a national government platform", "2025 to present", "With the team I redesigned the internal architecture of a one-stop platform for government services. It is in use today.", "projects.html#government"),
    ("Keeping an AI application on its task", "PhD, 2024 to present", "Passing a fixed test says little about an attacker who learns from each refusal. I test defenses against attackers who learn.", "research.html#limits"),
]

# ---- Work: each piece is a problem, what I did about it, and what it cost ----
# Flow figures. Lane: (name, kind, [(id, label, small label)]). Kinds set the color: person, ai, system, data, attack.
# Step: (paths, caption, tone). "a>b" sends data from a to b, "a!b" is stopped before b. Tone: "", "bad" or "ok".
CASES = [
    dict(id="impact", menu="AI in office work"),
    dict(id="payments", menu="Payments under PCI-DSS", title="A payment system made ready for PCI-DSS",
         sum="PCI-DSS is the security standard for payment cards. It covers every part that stores, processes or transmits card data, and what connects to it. So the first design question is how few parts that can be.",
         story=["I led the readiness work at a leading fintech. My team and I reviewed the payment system from its architecture down to the source code, over several rounds with the PCI-DSS team there. We then redesigned it, in the cloud and on-premises, and took it to release."],
         lanes=[
             ("Outside", "person", [("app", "Customer app", "")]),
             ("Public zone", "system", [("fw", "Web firewall", "filters traffic"), ("plb", "Load balancer", "encrypted only")]),
             ("Application zone", "ai", [("pay", "Payment service", "validates in steps"), ("wal", "Wallet connector", "moves the balance")]),
             ("Card data zone", "attack", [("card", "Card processing", "smallest service"), ("vault", "Encrypted store", "keys kept apart")]),
             ("Networks and records", "data", [("net", "Card networks", "approve or decline"), ("log", "Access log", "who touched what"), ("mon", "Monitoring", "alerts and review")]),
         ],
         steps=[
             ("app>fw fw>plb plb>pay", "A payment arrives encrypted, passes the firewall and is checked in several steps.", ""),
             ("pay>card card>vault", "Only the payment service may call the card data zone.", ""),
             ("card>net net>card", "The card network approves or declines the payment.", ""),
             ("card>pay pay>wal", "Only after approval does the balance move.", "ok"),
             ("card>log log>mon", "The card zone records who touched what, ready for the audit.", ""),
         ],
         decisions=["**Give card data its own zone, reached by very few services.** What stays outside is easier to change and to audit. Every payment now depends on that small zone, so it has to be the most reliable part.", "**Move the balance last.** It moves only after the card network has approved. If that last step fails, the payment has to be retried safely or reversed.", "**Collect evidence while the system runs.** Access records are then ready when an auditor asks."],
         result=""),
    dict(id="streaming", menu="Live streaming at peak", label="A general pattern, viewer side only. Video ingest, encoding and origin are not drawn.", title="Live cricket, designed for ten million viewers at once",
         sum="Most of the audience arrives within minutes, and a failure during play cannot be repaired later.",
         fact="Designed for 10M+ concurrent viewers and 99.9% availability",
         story=["I was the cloud architect for a national cricket streaming platform, from the first traffic analysis to go-live, working with streaming providers abroad. The useful question is not only how much traffic will come, but which requests have to reach the core at all. Video almost never does. Signing in and checking who may watch do."],
         lanes=[
             ("Viewers", "person", [("mob", "Mobile apps", ""), ("web", "Web", ""), ("tv", "Connected TV", "")]),
             ("Edge", "system", [("cdn", "Content delivery", "serves most video"), ("waf", "Protection", "firewall, rate limits")]),
             ("Entry", "system", [("lb", "API gateway", "spreads and checks")]),
             ("Services", "ai", [("play", "Playback", "who may watch"), ("cat", "Catalogue", "matches, schedules"), ("scale", "Autoscaling", "grows with demand")]),
             ("Data", "data", [("ch", "Cache", "answers first"), ("db", "Database cluster", "highly available"), ("ev", "Event stream", "live analytics")]),
         ],
         steps=[
             ("mob>waf web>waf tv>waf waf>lb lb>play lb>cat", "The match starts and everyone signs in at once. Harmful traffic is filtered out.", ""),
             ("play>ch ch>db", "Playback checks who may watch. It asks the cache first, so the database sees very little.", ""),
             ("mob>cdn web>cdn tv>cdn", "From here on, the players ask the edge for video.", ""),
             ("cdn>mob cdn>web cdn>tv", "The edge serves it from nearby, so most of the traffic ends there.", "ok"),
             ("scale>play scale>cat play>ev", "Capacity prepared before the match carries the first rush, and scaling adds more if needed. Analytics runs on its own stream.", "ok"),
         ],
         decisions=["**Let the edge carry the video.** The core then handles only sign-in, playback rights and the catalogue.", "**Prepare capacity before the match.** Automatic scaling reacts after the crowd has arrived. The price is paying for capacity that may sit idle.", "**Keep analytics on its own stream.** A slow report then cannot slow down playback."],
         result="The platform is live. The viewer and availability figures are design targets, not measured peaks."),
    dict(id="government", menu="Digital government", title="Inside a national government platform",
         sum="A citizen gives the same facts to one office after another, because each office keeps its own registry. Merging the registries looks tidy, until someone asks who owns the data.",
         story=["With the team I redesigned the internal architecture of a national one-stop platform for government services, and worked on its AI. The new architecture is in use today.", "The figure is a separate, general pattern from my architecture work: a digital government interoperability platform. Each registry stays where it is, and the platform connects them."],
         lanes=[
             ("Channels", "person", [("portal", "Citizen portal", "web and mobile"), ("staff", "Staff portal", "review and decide")]),
             ("Trust", "system", [("sso", "Single sign-on", "who is asking"), ("consent", "Consent", "what they allow"), ("sign", "eSignature", "sign and verify")]),
             ("Gateway", "system", [("gate", "API gateway", "one entry to services")]),
             ("Services", "ai", [("once", "Once-only engine", "reuse what is known"), ("case", "Case management", "tasks and decisions"), ("rules", "Rules and fees", "kept outside code")]),
             ("Integration", "system", [("adapt", "Registry adapters", "one for each registry"), ("bus", "Event bus", "with safe retries")]),
             ("Registries", "data", [("civil", "Civil", ""), ("biz", "Business", ""), ("tax", "Tax", ""), ("land", "Land", "")]),
         ],
         steps=[
             ("portal>sso portal>consent", "A citizen starts a service, signs in once and says which data may be used.", ""),
             ("sso>gate consent>gate gate>once", "The request passes one guarded entry and reaches the once-only engine.", ""),
             ("once>adapt adapt>civil adapt>tax", "The engine asks a registry only for what is still missing.", ""),
             ("civil>adapt tax>adapt adapt>once", "The answers come back. The registries stay the owners of their data.", "ok"),
             ("once>gate gate>portal portal>sign", "The citizen sees a form that is already filled in, confirms it, and signs where the service requires it.", "ok"),
             ("rules>case case>staff staff>case", "Rules prepare the case. A government officer makes the decision and returns it.", ""),
             ("case>bus bus>adapt adapt>biz adapt>land", "The change goes out through the same adapters. If a registry is offline, the message waits and is tried again.", ""),
         ],
         decisions=["**One adapter for each registry.** One can change or go offline without breaking the rest. The price is an adapter to maintain for every registry.", "**Registries keep ownership.** The platform holds reusable copies, never a second master record. A copy can be out of date, so each one has an end date.", "**Ask for stronger proof of identity only when the risk is higher**, such as signing."],
         result="The pattern is a design, not measured results."),
    dict(id="stores", menu="Faster, safer releases", title="From two-hour releases to fifteen minutes",
         sum="When a release takes hours and can take the shop offline, people release less often, and each release then carries more risk.",
         fact="Deployment from 2 hours to 15 minutes, 71% fewer incidents, 25% lower cost, 99.99% uptime",
         story=["I led DevOps for US online stores and scaled their catalogue to more than 10 million products."],
         lanes=[
             ("Change", "person", [("git", "Git", "code and settings")]),
             ("Build", "system", [("ci", "CI pipeline", "build, test, compliance"), ("img", "Image registry", "approved builds")]),
             ("Release", "ai", [("ops", "GitOps controller", "regions follow Git"), ("can", "Canary release", "a few users first")]),
             ("Regions", "system", [("ra", "Region A", "online shop"), ("rb", "Region B", "same setup")]),
             ("Data", "data", [("red", "Cache", "automatic failover"), ("dbs", "Database", "copy in each region")]),
         ],
         steps=[
             ("git>ci ci>img", "A change is built, tested and checked for privacy rules.", ""),
             ("img>ops git>ops ops>can can>ra", "A small share of users gets it first.", ""),
             ("ops>ra ops>rb", "If all is well, every region follows. The setup is the same code.", "ok"),
             ("ra>red ra>dbs rb>red rb>dbs", "Each region has its own copy of the data, so either one can take over.", ""),
         ],
         decisions=["**Keep every setting in Git, except secrets.** Any environment can be rebuilt from it.", "**Show a change to a few users first**, and roll it back if they have trouble.", "**Run a full second region.** It costs more and means keeping two copies of the data in step, but a regional failure does not close the shop.", "**Check privacy rules in the pipeline**, where they cannot be forgotten."],
         result=""),
    dict(id="fraud", menu="Fraud detection", title="Fraud detection that keeps learning",
         sum="Fraudsters change their habits as soon as the old ones stop working. The model matters less than the way it is replaced.",
         fact="92% detection rate",
         story=["I led an eight-member machine learning team that built fraud detection for mobile payments, with the pipelines that retrain it automatically."],
         lanes=[
             ("Payments", "person", [("tx", "Payment", "one of many")]),
             ("Detect", "ai", [("mod", "Fraud model", "gives a risk score")]),
             ("Decide", "system", [("pass", "Goes through", "low risk"), ("hold", "Held for review", "high risk")]),
             ("Learn", "data", [("lab", "Known cases", "reviewed or reported"), ("train", "Automated retraining", "with new cases"), ("test", "Test", "better than the old one?")]),
         ],
         steps=[
             ("tx>mod mod>pass", "A normal payment gets a low score and goes through.", "ok"),
             ("tx>mod mod>hold", "A strange one gets a high score and waits for review.", "bad"),
             ("hold>lab pass>lab lab>train", "Reviewed cases, and fraud reported later, become training data.", ""),
             ("train>test test>mod", "The new model replaces the old one only if it tests better.", "ok"),
         ],
         decisions=["**Retrain by pipeline, not by hand.** Otherwise it happens when someone has time.", "**A new model must beat the old one on recent payments** before it goes to work, and without holding back more honest customers."],
         result=""),
    dict(id="podcast", menu="Live conversation", title="An assistant for live conversation",
         sum="A podcast host has to listen, think of the next question and remember what was said, all at once. An assistant must not add to that load.",
         fact="Live, and rated 4.5 out of 5 by its customers",
         story=["I led the solution design for a product that follows the conversation live. It studies the guest, suggests the next question and collects what was learned."],
         lanes=[
             ("Live talk", "person", [("guest", "Guest", ""), ("host", "Host", "stays in charge")]),
             ("Listen", "system", [("live", "Live audio", "in real time")]),
             ("Agents", "ai", [("prof", "Profile agent", "who is the guest?"), ("ask2", "Question agent", "what to ask next"), ("sum", "Summary agent", "what was learned")]),
             ("After", "data", [("ins", "Insights", "at the end")]),
         ],
         steps=[
             ("guest>live host>live", "The agents follow the conversation in real time.", ""),
             ("live>prof live>ask2 prof>ask2", "One agent studies the guest's profile, another follows the topic.", ""),
             ("ask2>host", "The host gets follow-up and lead questions, and decides which to use.", "ok"),
             ("live>sum sum>ins", "When the talk ends, the main insights are ready.", "ok"),
         ],
         decisions=["**Several small agents, each with one job.** Each can be tested and replaced alone.", "**Suggestions go to the host only.** A person always decides what is said, so a weak suggestion can be ignored."],
         result="Designed with the team on commercial language models."),
    dict(id="avatar", menu="AI presenter", title="An AI presenter with limits on what it can say",
         sum="On a stage there is no time to review an answer. If the avatar says something private, the audience has already heard it.",
         story=["AUBRIA is Auburn University's AI presenter: it listens, answers and speaks in real time. I co-developed it, and in 2026 a colleague and I presented an opening keynote with it in New York, USA."],
         lanes=[
             ("Audience", "person", [("ppl", "Visitor", "asks out loud")]),
             ("Think", "ai", [("conv", "Conversational AI", "finds the answer")]),
             ("Protect", "data", [("ctrl", "Layered controls", "hold back private information")]),
             ("Speak", "system", [("voice", "Voice synthesis", ""), ("lip", "Lip sync", "sound and mouth match"), ("face", "Face pipeline", "several identities")]),
             ("Stage", "person", [("aub", "AUBRIA answers", "live")]),
         ],
         steps=[
             ("ppl>conv", "A visitor asks a question out loud.", ""),
             ("conv!ctrl", "An answer that would leak private information is stopped.", "bad"),
             ("conv>ctrl ctrl>voice", "A safe answer passes and becomes speech.", ""),
             ("voice>lip lip>face", "The mouth and the face follow the sound.", ""),
             ("face>aub", "The avatar answers on stage, in real time.", "ok"),
         ],
         decisions=["**Several layers of control between the answer and the voice.** One mistake should not be enough to leak something. Every check also adds a pause that the audience can hear.", "**Mix open and proprietary models**, each where it fits best."],
         result="[Meet AUBRIA](https://aubria.ai/)."),
    dict(id="city", menu="AI for city services"),
    dict(id="agents", menu="AI agents you can test", title="AI agents you can test",
         sum="Let AI agents talk freely and they will often solve the problem. They will also be hard to predict, to test and to pay for.",
         story=["This system does the opposite. The ways in which agents may cooperate are fixed and named in advance, and a manager picks one, or combines two, for each task. It gives up some flexibility. In return, the path of each run is known, can be tested and has a cost limit."],
         lanes=[
             ("Request", "person", [("user", "User", "web or API")]),
             ("Coordination", "system", [("mgr", "Agent manager", "creates and assigns"), ("pick", "Pattern choice", "how to cooperate")]),
             ("Five patterns", "ai", [("seq", "Sequential", "one after another"), ("par", "Parallel", "at the same time"), ("hier", "Hierarchical", "a lead delegates"), ("cons", "Consensus", "all must agree"), ("spec", "Specialist review", "an expert checks")]),
             ("Knowledge", "data", [("vec", "Vector search", "documents"), ("sql", "SQL databases", "PostgreSQL, MySQL"), ("cache", "Cache", "Redis")]),
             ("Reply", "system", [("val", "Validation", "before the user sees it")]),
         ],
         steps=[
             ("user>mgr mgr>pick", "A task comes in. The manager looks at what kind of cooperation it needs.", ""),
             ("pick>par pick>spec", "Two patterns fit this task: work in parallel, then an expert review.", ""),
             ("par>vec par>sql par>cache", "The agents reach documents and databases through the same interface.", ""),
             ("vec>par sql>par cache>par par>spec", "They bring the facts together, and the expert checks them.", ""),
             ("spec>val val>user", "The combined answer is validated before the user sees it.", "ok"),
         ],
         decisions=["**Five fixed patterns instead of open conversation.** Some tasks would go better with more freedom.", "**One shared way to reach documents and databases**, so access can be controlled in one place.", "**Validate the combined answer**, not only the parts."],
         result="A personal project that I designed and built. [Code](https://gitlab.com/jza0145/autogen_multiagent_hybrid_datasource)."),
    dict(id="other", menu="Other work"),
]

IMPACT_TEXT = [
    "An AI project needs a number from before it started: what the job took, and how often it went wrong. Without that, nobody can tell whether the AI helped.",
    "These are five jobs, before and after. The comparisons are mine, taken from system logs, sales and billing records and time stamps.",
]
# area, what was built, [(measure, before, after, change, basis)]
IMPACT = [
    ("Sales", "AI qualifies and follows up leads, and drafts a personal message for each.", [("Leads that became customers", "8%", "19%", "more than doubled", "Measured"), ("Cost to win a customer", "", "", "40% lower", "Measured")]),
    ("Finance", "Invoices are read, checked and matched to the accounts.", [("Error rate", "7%", "1%", "86% fewer errors", "Measured"), ("Processing cost", "", "", "77% lower", "Measured")]),
    ("Company knowledge", "An assistant answers staff from the company's own documents.", [("Time to find an answer", "20 minutes", "30 seconds", "40 times faster", "Measured")]),
    ("Internal tasks", "A system of agents delegates work, carries it out and watches the result.", [("Monthly running cost", "", "", "60% lower", "Estimated")]),
    ("Training videos", "An AI avatar presents them. Made with a student team at Auburn.", [("Cost per video", "", "", "80% lower", "Measured"), ("Time to produce one", "3 days", "4 hours", "", "Measured")]),
]

CITY_TEXT = [
    "I was lead AI solution architect for a proposal on AI in city services, and designed it with the team. In it, AI sorts, groups and suggests, and an officer decides.",
    "The proposal has been submitted. It is not an award.",
]

CITY = ([
    ("Residents", "person", [("res", "Resident", "text, voice or photo")]),
    ("AI", "ai", [("sort", "Sort", "type and place"), ("grp", "Group", "find repeats"), ("sug", "Suggest", "what to do first")]),
    ("City staff", "data", [("dec", "Officer decides", "AI never approves"), ("crew", "Crew acts", "")]),
], [
    ("res>sort", "A resident describes a problem in everyday language.", ""),
    ("sort>grp grp>sug", "AI finds the type and place, and groups repeats. People cannot do this fast enough by hand.", ""),
    ("sug>dec", "A city officer checks the suggestion and decides. AI proposes and never approves.", ""),
    ("dec>crew", "The right crew goes to the right place first.", "ok"),
    ("crew>res", "The resident hears what was done.", "ok"),
])

CITY_DECISIONS = ["**AI never approves.** This is slower than full automation. In return, someone can be asked why.", "**Group the repeats first.** Many reports about one broken pipe are one job, not many.", "**Tell the resident what was done**, so that the next report is worth writing."]

# what, years and status, one or two sentences
OTHER = [
    ("A national web platform moved to the cloud", "2022 to 2024, live", "I designed the move of a large number of government websites and their database."),
    ("ERP and cloud migration for a global non-profit", "2022 to 2024, live", "I led solution design for the ERP and its move to the cloud, for an organization that works in more than 50 countries."),
    ("A claims system that cut resolution time by 40%", "Since 2025, delivered", "I was enterprise architect for this system, built for an international organization in Southeast Asia."),
    ("AI for a US real estate platform", "2025 to present, live", "I am its AI architect, and managed the development team."),
    ("A national e-services platform", "2026, in progress", "I wrote the initial technical design, presented it to government and funders, and lead the AI design."),
    ("Retail intelligence for the UK", "2025 to present, in build", "I lead the design of the system and its recommendation engine."),
    ("A secure orchestrator for AI agents", "2026, in design", "I lead this design in an AI security research internship at Auburn University."),
]

# ---- Research: a question, what we found, and what the finding does not show ----
RESEARCH = dict(
    limits=("Can an AI application be kept on its task?",
            "An assistant built to answer billing questions should not give medical advice, however politely it is asked. Many can be talked into it. My PhD asks what it takes to hold them to their job.",
            ["A defense can look strong when it is tested with a fixed list of attacks. A real attacker reads the refusal and tries again. So I test defenses against attackers that learn, on open-weight models that I run myself.",
             "The papers are still in preparation, so I report no results here. The figures explain the problem."]),
    race=("What changes when both sides have AI?",
          "AI makes a new attack cheap to write. It makes the same attack cheap to run against yourself, before someone else does.",
          ["I researched this arms race, with security experts from universities and industry, for a proposal that a research consortium submitted to the U.S. National Science Foundation. The proposal is submitted; it is not an award.",
           "No single defense settles it. What can be improved is the time between seeing a new attack and being ready for it."]),
    inside=("Where do the cost and the delay come from?",
            "Why is the bill so high, or the answer so slow? Part of the answer is inside the model, in one of five stages.",
            ["I work at that level: attention memory, token scores, gradients, fine-tuning of existing models, and shrinking models so that they fit. I have quantized, served and tested 12 open-weight models on one shared GPU server."]),
    codecite=("Can a model be made to show its sources?",
              "A language model can cite line 40 of a file that has 30 lines, and sound sure about it. So the citation should be checked by something that cannot be persuaded.",
              ["CodeCite answers questions about source code and cites the lines it used. A plain program, not the model, then checks that those lines exist and were really retrieved. On 180 questions about 30 repositories, citation accuracy was 92%. The misses came mostly from questions that need deep domain knowledge.",
               "The check proves that the source exists. Whether it supports the answer still takes judgment."]),
    hidden=("How much software do you not know you are running?",
            "You choose one package, and it brings others that you never chose. I counted them in 500 open-source projects across 10 ecosystems.",
            ["JavaScript's npm has the reputation, but Java's Maven multiplies most: about 25 hidden packages for each chosen one on average, against 4 for npm. Some Maven projects are far above the rest, so the middle project, at 4, is worth reading too.",
             "The multiplier shows how fast the list grows. The total shows how much there is to watch, and there npm is slightly ahead. In separate call-graph work, only 7.3% of reported indirect vulnerabilities were in code the application could reach."]),
    privacy=("What does privacy cost, and who can pay less?",
             "Factories or hospitals can train one model without sharing their data. The stronger the privacy protection, the less the model learns.",
             ["Experts already know rules that the data must obey. Compared with the standard method, giving the model those rules cut the lost accuracy by about half or more at every privacy level I tested. Compared with the best alternative, the loss was 25% to 43% smaller.",
              "The sites were simulated by splitting one public dataset. It still has to be tried on sites that are truly separate."]),
    skin=("Why does medical AI fail on new patients?",
          "Much attention goes to skin tone, with good reason. In our tests, the largest drop came from a change in the diseases themselves.",
          ["A model trained on cancer-focused images fell from 0.62 to 0.21 balanced accuracy on other skin conditions. Three other models fell by 0.16 to 0.18. The gap between skin tones was 0.10 to 0.18, measured on small groups, so it still needs study.","There is a practical side. Starting from models trained on skin images in general, about ten labeled examples for each group of conditions recovered most of the accuracy that could be recovered."]),
)

def _guard():
    return [("Sender", "attack", [("msg", "Message", "or a document")]),
            ("Before", "system", [("inp", "Input check", "")]),
            ("Model", "ai", [("llmx", "Language model", "with its rules")]),
            ("After", "system", [("outp", "Output check", "")]),
            ("Reader", "person", [("ans", "Answer", "")])]


GUARD = [
    ("Off-task request", _guard(), [
        ("msg>inp inp>llmx", "Someone asks a billing assistant for medical advice. Nothing in the message looks like an attack.", ""),
        ("llmx>outp", "The model is built to help, so it answers.", "bad"),
        ("outp!ans", "A check outside the model asks a different question: is this our job?", "ok"),
    ]),
    ("Prompt injection", _guard(), [
        ("msg>inp", "A normal document arrives. Inside it, someone has hidden an instruction.", "bad"),
        ("inp>llmx", "The check sees ordinary text and lets it pass.", "bad"),
        ("llmx>outp", "The model may obey the hidden words as if its owner wrote them.", "bad"),
        ("outp!ans", "A check outside the model can still stop it. For agents, limits on tools and data matter even more.", ""),
    ]),
    ("Jailbreak", _guard(), [
        ("msg>inp inp>llmx", "The attacker uses role-play or tricks. Nothing in the words looks forbidden.", "bad"),
        ("llmx>outp", "The model is talked out of its own rules.", "bad"),
        ("outp!ans", "Rules inside the model are not enough. A limit is also needed outside it, and that limit has to be attacked too.", ""),
    ]),
    ("Attacker who adapts", _guard(), [
        ("msg!inp", "The first try is refused.", ""),
        ("inp>msg", "The attacker studies the refusal and learns from it.", "bad"),
        ("msg>inp inp>llmx llmx>outp", "The next try is shaped to pass the checks it has seen.", "bad"),
        ("outp>ans", "A defense that only passed a fixed test can still fail. So I test with attackers that learn.", "bad"),
    ]),
]

# ecosystem, median, mean, max, share of projects at 10x or more, mean direct, mean total (arXiv:2512.14739, 50 projects each)
ECO = [("Maven (Java)", 4.00, 24.70, 198.5, 28, 5.4, 80.3), ("Go Modules", 1.67, 4.48, 22.0, 6, 7.7, 34.9), ("npm (JavaScript)", 0.96, 4.32, 76.2, 12, 30.9, 83.7),
       ("RubyGems", 2.00, 4.32, 50.0, 14, 4.7, 16.8), ("Pub (Dart)", 2.14, 2.61, 8.5, 0, 7.5, 23.2), ("NuGet (.NET)", 0.67, 2.32, 23.0, 4, 3.9, 11.6),
       ("PyPI (Python)", 1.00, 1.50, 5.0, 0, 4.2, 10.2), ("Packagist (PHP)", 0.92, 1.24, 5.3, 0, 12.2, 24.5), ("Cargo (Rust)", 0.75, 0.97, 3.9, 0, 13.7, 28.8), ("CocoaPods (iOS)", 0.00, 0.32, 2.0, 0, 0.5, 1.2)]
# search method, citation accuracy, precision, recall (arXiv:2512.12117)
SEARCH = [("Both together", 92, 87, 91), ("Meaning only", 78, 72, 85), ("Keywords only", 74, 89, 61)]
# model, self-cite rate, hallucination rate, label side
MODELS = [("DeepSeek-Coder 6.7B", 88, 2, "l"), ("Llama 3 Groq 8B", 82, 5, "l"), ("Qwen Coder 7B", 79, 7, "l"), ("CodeLlama 13B", 74, 12, "r"), ("Phi-3 mini", 68, 15, "r"), ("Mistral 7B", 62, 19, "r")]
# utility loss in % at epsilon 100, 10, 1, 0.1 (arXiv:2512.15759)
PRIVACY = [("Standard method (FedAvg)", [2.1, 12.1, 23.9, 43.9]), ("With domain rules (SCFA)", [0.8, 3.7, 8.7, 23.3])]
PRIVACY_REST = [("SCAFFOLD", [1.4, 6.2, 14.8, 31.2]), ("FedAdam", [1.6, 7.1, 16.3, 34.7]), ("FedProx", [1.9, 8.9, 19.4, 38.1])]
# model, balanced accuracy in-domain, on SCIN, skin tone gap (arXiv:2609.02111)
SKIN = [("Cancer-focused training", 0.62, 0.21, 0.14), ("DermLIP", 0.52, 0.36, 0.14), ("MONET", 0.52, 0.34, 0.10), ("DINOv3", 0.47, 0.31, 0.18)]

RACE = ([
    ("Attacker, with AI", "attack", [("probe", "Probe", "find the limits"), ("adapt2", "Adapt", "change the attack")]),
    ("Defense", "system", [("shield", "Checks", "before and after the model"), ("harden", "Harden", "better rules")]),
    ("AI system", "ai", [("target", "The AI at work", "")]),
    ("Defender, with AI", "data", [("watch", "Watch", "see what got through"), ("retest", "Retest", "attack ourselves first")]),
], [
    ("probe!shield", "The attacker sends many messages to learn what is refused.", ""),
    ("probe>adapt2", "AI studies the refusals and writes new attacks, fast and cheap.", "bad"),
    ("adapt2>shield shield>target", "A changed attack passes the old checks.", "bad"),
    ("target>watch watch>retest retest>target", "The defender sees it, and runs the same attack against its own system.", ""),
    ("retest>harden harden>shield", "What was learned becomes a new rule.", "ok"),
    ("adapt2!shield", "The same attack is now stopped. Then the race starts again.", "ok"),
])

CODECITE = dict(
         lanes=[
             ("Question", "person", [("dev", "Developer", "asks about the code")]),
             ("Search", "system", [("bm", "Keyword search", "BM25"), ("emb", "Meaning search", "BGE embeddings")]),
             ("Expand and rank", "data", [("graph", "Code graph", "Neo4j"), ("rank", "Reranking", "cross-encoder"), ("pack", "Context packing", "within budget")]),
             ("Answer", "ai", [("llm", "Language model", "only from given code")]),
             ("Check", "data", [("cite", "Citation check", "by program"), ("ans", "Checked answer", "with its sources")]),
         ],
         steps=[
             ("dev>bm dev>emb", "Two searches run on the same question. Each finds what the other misses.", ""),
             ("bm>graph emb>graph graph>rank", "The code graph adds related files that search alone would not return.", ""),
             ("rank>pack pack>llm", "The best pieces, with line numbers, go to the language model.", ""),
             ("llm!cite", "A citation that does not match real lines is stopped here.", "bad"),
             ("llm>cite cite>ans", "An answer passes when the lines it cites match the retrieved code.", "ok"),
         ],
         decisions=["**Search by keyword and by meaning.** That is two searches to run and tune, but accuracy was 92%, against 78% and 74% for either alone.", "**Follow the imports.** The code graph brings in related files that neither search returns.", "**Check outside the model.** A model asked to check itself may simply agree."])

# stage, what happens, the question it raises, what I do there
INSIDE = [
    ("Read", "Text is cut into tokens, and each becomes a list of numbers.", "Why is the bill so high?", "Send only what the model needs, and send each task to the smallest model that can do it."),
    ("Attend", "The model decides which earlier words matter now, and keeps notes in memory.", "Why is it slow, and why does the GPU run out of memory?", "Size that memory, shrink the weights, and share one server between models."),
    ("Transform", "Layers of learned weights turn words into meaning. Knowledge and habits live here.", "Can it learn our way of working?", "Fine-tune an existing model, if better instructions are not enough."),
    ("Score", "Every possible next word gets a score.", "Can someone push it into a bad answer?", "Study how an attack moves these scores."),
    ("Answer", "One word is chosen and added, and the loop runs again.", "How do I know that it is right, and allowed?", "Check scope, sources and output outside the model."),
]

FAMILIES = ["Qwen", "Llama", "Gemma", "Mistral", "Phi", "gpt-oss"]
QUANT = ([
    ("Six families", "ai", [(f.lower().replace("-", ""), f, "") for f in FAMILIES]),
    ("Convert", "system", [("fp8", "FP8", "8 bits per number"), ("awq", "4-bit AWQ", "4 bits per number")]),
    ("Serve", "person", [("vllm", "vLLM", "one shared GPU server")]),
    ("Measure", "data", [("bench", "Benchmark", "same tests for all"), ("cmp", "Compare", "FP8 against 16-bit")]),
], [
    (" ".join(f.lower().replace("-", "") + ">fp8" for f in FAMILIES), "Twelve open-weight models from six families. Most are converted to 8 bits per number.", ""),
    ("awq", "One of the 12 uses 4 bits instead. AWQ protects the numbers that matter most.", ""),
    ("fp8>vllm awq>vllm", "The converted models take turns on one shared GPU server.", ""),
    ("vllm>bench vllm>cmp", "Each one runs the same tests, so any loss in quality can be seen.", "ok"),
])

PAPERS = [
    ("AI and language models", [
        dict(title="Citation-Grounded Code Comprehension: Preventing LLM Hallucination Through Hybrid Retrieval and Graph-Augmented Context", url=AX + "2512.12117", authors="Jahidul Arafat", venue="arXiv:2512.12117, December 2025", top=1,
             note="Combines keyword search, embeddings and a code graph so that each answer cites real source lines. 92% citation accuracy over 180 queries on 30 Python repositories."),
        dict(title="Constraint Satisfaction Approaches to Wordle: Novel Heuristics and Cross-Lexicon Validation", url=AX + "2510.02855", authors="Jahidul Arafat, Fariha Tasmin, Sanjaya Poudel, Kamrujjaman, Eftakhar Ahmed Arnob, Ahsan Habib Tareq", venue="arXiv:2510.02855, October 2025",
             note="Treats the game as a formal constraint problem and measures how constraint-aware solvers compare with entropy-based ones."),
        dict(title="Feature Selection and Regularization in Multi-Class Classification: An Empirical Study of One-vs-Rest Logistic Regression with Gradient Descent Optimization and L1 Sparsity Constraints", url=AX + "2510.14449", authors="Jahidul Arafat, Fariha Tasmin, Md Kaosar Uddin, Sanjaya Poudel, Eftakhar Ahmed Arnob", venue="arXiv:2510.14449, October 2025",
             note="Studies the trade-off between accuracy, number of features and ease of interpretation."),
    ]),
    ("Software supply chains and distributed systems", [
        dict(title="How Deep Does Your Dependency Tree Go? An Empirical Study of Dependency Amplification Across 10 Package Ecosystems", url=AX + "2512.14739", authors="Jahidul Arafat", venue="arXiv:2512.14739, December 2025", top=1,
             note="Measures how many hidden packages one declared dependency brings in, across 500 projects. Maven shows the highest amplification, not npm."),
        dict(title="Detecting and Preventing Latent Risk Accumulation in High-Performance Software Systems", url=AX + "2510.03712", authors="Jahidul Arafat, Kh. M. Moniruzzaman, Shamim Hossain, Fariha Tasmin", venue="arXiv:2510.03712, October 2025",
             note="Shows how optimizations such as very effective caches can hide fragility, and proposes tools to find that risk early."),
        dict(title="Next-Generation Event-Driven Architectures: Performance, Scalability, and Intelligent Orchestration Across Messaging Frameworks", url=AX + "2510.04404", authors="Jahidul Arafat, Fariha Tasmin, Sanjaya Poudel", venue="arXiv:2510.04404, October 2025",
             note="Compares messaging frameworks, including Kafka, RabbitMQ, Pulsar and NATS JetStream."),
    ]),
    ("Federated learning, medical AI and genomics", [
        dict(title="Disease Burden over Skin Tone: Decomposing the Dermatology-AI Generalization Gap", url=AX + "2609.02111", authors="Nirajan Kunwor, Sanjaya Poudel, Quoc-Huy Trinh, Jahidul Arafat, Sunil Kumar Gaire", venue="arXiv:2609.02111, September 2026", top=1,
             note="Finds that changes in disease type explain more of the performance gap than skin tone does."),
        dict(title="Semantic-Constrained Federated Aggregation: Convergence Theory and Privacy-Utility Bounds for Knowledge-Enhanced Distributed Learning", url=AX + "2512.15759", authors="Jahidul Arafat", venue="arXiv:2512.15759, December 2025", top=1,
             note="Adds domain knowledge to federated learning, so updates that break known rules are handled differently."),
        dict(title="Synthetic-to-Real Transfer Learning for Chromatin-Sensitive PWS Microscopy", url=AX + "2510.22239", authors="Jahidul Arafat, Sanjaya Poudel", venue="arXiv:2510.22239, October 2025",
             note="Trains a cell nucleus segmentation model on synthetic images only."),
        dict(title="AGNES: Adaptive Graph Neural Network and Dynamic Programming Hybrid Framework for Real-Time Nanopore Seed Chaining", url=AX + "2510.16013", authors="Jahidul Arafat, Sanjaya Poudel, Fariha Tasmin, Md Kaosar Uddin", venue="arXiv:2510.16013, October 2025",
             note="Pairs a graph neural network with a classical method for DNA sequence alignment, tested on synthetic reads."),
        dict(title="Beyond Static Knowledge Messengers: Towards Adaptive, Fair, and Scalable Federated Learning for Medical AI", url=AX + "2510.06259", authors="Jahidul Arafat, Fariha Tasmin, Sanjaya Poudel, Iftekhar Haider", venue="arXiv:2510.06259, October 2025",
             note="Proposes a fairer federated learning design for hospitals of different sizes, with a benchmark plan and research agenda."),
    ]),
]

EARLIER_PAPERS = [
    dict(title="A Light Weight Cryptography (LWC) for Small Scale Data in IoT Devices", url="https://ijcaonline.org/archives/volume182/number49/30530-2019918758/", authors="Jahidul Arafat, Md. Abdul Malek Chowdury, Tazkia Binty Faruque", venue="International Journal of Computer Applications 182(49), 2019"),
    dict(title="A Unified Identity Management Service Structure Based on LDAP and Kerberos for Organization with .bd Domain", authors="Jahidul Arafat, Md. Abdul Malek Chowdury, Mysha Nishat Bidhu, Tazkia Binty Faruqui", venue="IOSR Journal of Computer Engineering 21(2), 2019"),
    dict(title="Analyzing Public Emotion and Predicting Stock Market Using Social Media", authors="Jahidul Arafat, M. A. Habib, R. Hossain", venue="American Journal of Engineering Research 2(9), 2013"),
    dict(title="Emotion Detection and Event Prediction System", authors="Jahidul Arafat, C. Halimu, M. A. Habib, R. Hossain", venue="Global Journal of Computer Science and Technology 13, 2013"),
    dict(title="Recapitulating the Development Initiatives of a Robust Information Security Safeguard: RITSB, the Proposed Solution", authors="Jahidul Arafat, M. A. Habib", venue="IOSR Journal of Computer Engineering 15(2), 2013"),
    dict(title="Situated Cognition and Culture of Learning to Re-Conceptualize the Teaching-Learning Paradigm in the Field of Engineering and Technology in Bangladesh", authors="Jahidul Arafat, M. A. Habib, C. K. Clement", venue="IOSR Journal of Research and Method in Education 3, 2013"),
    dict(title="Emergence of Robust Information Security Management Structure around the World Wide Higher Education Institutions: A Multifaceted Security Solution", authors="Jahidul Arafat, G. M. Daiyan, M. Waliullah", venue="International Journal of Computer Science Issues 9(4), 2012"),
    dict(title="Information Technology Security, Strategies and Practices in Higher Education: A Literature Review", authors="M. Waliullah, Jahidul Arafat, G. M. Daiyan", venue="2012"),
    dict(title="Robust Object Segmentation Using Split-and-Merge", authors="A. B. M. Faruquzzaman, N. R. Paiker, Jahidul Arafat, M. A. Ali", venue="International Journal of Signal and Imaging Systems Engineering 2(1), 2009"),
    dict(title="Object Segmentation Based on Split and Merge Algorithm", authors="A. B. M. Faruquzzaman, N. R. Paiker, Jahidul Arafat, Z. Karim, M. A. Ali", venue="IEEE TENCON, 2008"),
    dict(title="Literature on Image Segmentation Based on Split-and-Merge Techniques", authors="A. B. M. Faruquzzaman, N. R. Paiker, Jahidul Arafat, M. A. Ali, G. Sorwar", venue="ICITA, 2008"),
    dict(title="A Survey Report on Image Segmentation Based on Split and Merge Algorithm", authors="A. B. M. Faruquzzaman, N. R. Paiker, Jahidul Arafat, M. A. Ali", venue="IETECH Journal of Advanced Computations 2(2), 2008"),
]

REPOS = [
    ("CodeCite", "Ask questions about a codebase and get answers with checked citations. Python.", [("Code", GH + "codecite"), ("Paper", AX + "2512.12117")]),
    ("GraphRAG-GRC", "A knowledge graph for comparing data protection rules across countries. Python.", [("Code", GH + "GraphRAG-GRC")]),
    ("Multi-agent RAG", "Agents that cooperate in five fixed patterns over documents and databases.", [("Code", "https://gitlab.com/jza0145/autogen_multiagent_hybrid_datasource"), ("Design", "projects.html#agents")]),
    ("Java dependency parser", "Reads Java source and maps how the classes depend on each other. TypeScript and Java.", [("Code", GH + "java-ast-dependency-parser-research")]),
    ("JALPA", "Finds the main threat actor in server logs. Python.", [("Code", GH + "JALPA-log-forensics-Python-Toolkit")]),
]

# ---- Advising ----
FELLOWSHIP = "An honor that Auburn University gives to a select number of new doctoral students, nominated by the dean of their college, for exemplary scholarship and innovation."

OUTSIDE_LEAD = "Safety filters check whether a request is harmful. They may not check whether it belongs to the assistant's job."
OUTSIDE = [
    "A request can be polite, legal and harmless, and still be one that your assistant was never meant to answer. Each such answer is given in your company's name.",
    "So I test assistants from the outside, as a customer would, with no access to the code or the settings. I document the evidence for each answer, so that a finding can be checked and not only believed.",
    "If the assistant leaves its job, [the limit belongs outside the model](research.html#limits), and it has to be tested again after every change.",
]

USEFUL_LEAD = "I am most useful when a technical choice has become a business problem, or is about to."
# situation, what I do, evidence
USEFUL = [
    ("The AI demo works, and nobody dares to release it.", "I ask what happens when it is wrong, and who notices. Then I put limits outside the model, and test them the way an attacker would.", "[My PhD](research.html#limits) studies this. I also co-developed an [AI presenter](projects.html#avatar) with layered controls, and built citation checks into a [code assistant](research.html#codecite)."),
    ("On your busiest day, everyone arrives at once.", "I measure the traffic first and design so that most of it never reaches the core.", "[Live cricket](projects.html#streaming), designed for more than 10 million concurrent viewers, and an event-driven system for 2.8 million events an hour."),
    ("An audit is coming, and the system was not built for one.", "I look for the smallest part that has to touch sensitive data, and move the rest away from it.", "[A payment system](projects.html#payments) reviewed, redesigned and made ready for PCI-DSS."),
    ("Your AI agents work, but nobody can say what they cost or who checks them.", "I set tools, model, budget and limits for each agent, and name the points where a person must approve.", "I run more than 50 agents under written rules across industry and research work."),
    ("The cloud or GPU bill grows faster than the business.", "I look at utilization first, because idle hardware costs as much as busy hardware.", "I raised GPU utilization from 51% to 82% on one platform, and cut infrastructure cost by 25% on [another](projects.html#stores)."),
    ("Executives and engineers describe the same project differently.", "I translate in both directions, without making it sound simpler than it is.", "I have met with chief executives, CTOs and managing directors in telecom, banking, consumer goods and manufacturing, and I still review designs myself."),
]
WORK_LEAD = "AI is quick and confident, whether it is right or wrong. My value is in the problem, the design, the rules and the check around it."
WORK_TEXT = ["Much of my development and research work now goes through AI agents. I decide what a good answer must look like before they start, split the work, give each agent its rules, and check what comes back. When a result is wrong, I correct the rule as well as the result.", "The two views show the same job with and without direction."]

VALUE = [
    ("With direction", [
        ("Direction", "person", [("think", "Think", "find the real problem"), ("design", "Design", "split the work, set rules")]),
        ("AI agents", "ai", [("a1", "Research agent", ""), ("a2", "Coding agent", ""), ("a3", "Testing agent", ""), ("a4", "Writing agent", "")]),
        ("Judgment", "person", [("check", "Check", "judge every result")]),
        ("Result", "data", [("done", "Work you can trust", "")]),
    ], [
        ("think>design", "I find the real problem first, and decide what a good answer must look like.", ""),
        ("design>a1 design>a2 design>a3 design>a4", "I split the work with AI and give each agent its rules: tools, model, budget and limits.", ""),
        ("a1>check a3>check a4>check", "The agents work side by side and bring the work back to me.", ""),
        ("a2>check", "One result looks right, but it is wrong. AI is confident either way.", "bad"),
        ("check>a2", "I send it back with the reason, and the rule is improved for next time.", ""),
        ("a2>check check>done", "Only checked work goes out.", "ok"),
    ]),
    ("Without direction", [
        ("Request", "person", [("ask", "A vague request", "no goal, no rules")]),
        ("AI agents", "ai", [("b1", "Research agent", ""), ("b2", "Coding agent", ""), ("b3", "Testing agent", ""), ("b4", "Writing agent", "")]),
        ("Result", "attack", [("out", "Work nobody checked", "")]),
    ], [
        ("ask>b1 ask>b2 ask>b3 ask>b4", "The agents start at once, and each one guesses what was meant.", ""),
        ("b1>out b3>out b4>out", "They finish fast, and everything looks good.", ""),
        ("b2>out", "The one wrong result goes out with the rest, because nobody was asked to doubt it.", "bad"),
    ]),
]

RULES = ["**Put the limit outside the model.** A model can be talked out of its own rules.", "**A person approves what cannot be undone.**", "**Measure before you change anything.**", "**Write down what each choice costs**, next to what it brings."]

# ---- About ----
ABOUT_LEAD = "I have built software, taught it, designed it for millions of users, and now study how it can be broken."
# years, heading, text
STORY = [
    ("2025 to present", "Fractional CTO", "I am Chief Technology Advisor (Fractional CTO) at a technology firm that builds digital government and AI products for clients in several countries. I advise its chief executive, CTO and team leads. About 20 people in three countries work under my direction, 10 of them reporting to me. Much of our development now runs through AI coding agents, with rules and human review. I have also given more than 15 workshops for executives and engineers, with 94% satisfaction."),
    ("2024 to present", "PhD in AI safety, Auburn University, USA", "I study how to keep AI applications and agents within their limits, and how to test that they stay there. I hold the [Presidential Graduate Research Fellowship](presidential-fellowship.jpg) and the Woltosz Fellowship. I also lead avatar technology development and, since September 2026, work as an AI security researcher in an internship."),
    ("2022 to 2024", "Senior cloud architect", "At a global software and cloud company I designed national platforms for [streaming](projects.html#streaming) and government, and met with chief executives to turn business problems into designs with a budget. Provisioning went from 4 hours to 12 minutes."),
    ("2021 to 2022", "Payments and reliability", "At a leading fintech I led the [PCI-DSS readiness work](projects.html#payments) and the team behind its [fraud models](projects.html#fraud). Release cycles went from three weeks to five days."),
    ("2019 to 2021", "Lead DevOps engineer", "For a US e-commerce agency I led five engineers and worked with teams in three countries. We made [releases faster and safer](projects.html#stores), and passed all 12 data privacy audit reviews."),
    ("2014 to 2020", "Teaching, and running a department", "I taught at two universities, the last five years as an assistant professor, and became head of department with 25 staff. I taught software engineering, machine learning and cybersecurity to more than 500 students, hired faculty, and founded the team that built the university's own systems."),
    ("2011 to 2014", "Software engineer", "I built prediction models for financial data and the Java services around them."),
]
EDUCATION = [
    ("PhD, Computer Science and Software Engineering", "Auburn University, USA. AI safety. In progress, expected December 2027."),
    ("Fellowships", "[Presidential Graduate Research Fellowship](presidential-fellowship.jpg) and Woltosz Fellowship, Auburn University, 2024 to present."),
    ("MSc, Information System Security", "2024"),
    ("MSc (TE), Computer Science and IT", "2011"),
    ("BSc, Computer Science and Engineering", "2008"),
    ("Certifications", "Earned in cloud architecture and security, PCI-DSS implementation, ISO/IEC 27001 and ethical hacking. Dates and current status are on [Credly](https://www.credly.com/users/jahidularafat)."),
]
TALKS = [
    ("Opening keynote, 2026", "On leading people through AI, co-presented with a colleague and the AI presenter AUBRIA at an AI symposium in New York, USA."),
    ("Program committee, 2025", "Short Papers and Emerging Results, [EASE 2025](https://conf.researchr.org/profile/ease-2025/jahidularafat), a conference on evidence in software engineering."),
    ("Workshops", "More than 15, for governments and companies, on digital services, digital identity, cloud and AI."),
]
SKILLS = [
    ("AI", "Multi-agent systems, retrieval, evaluation, guardrails, fine-tuning, serving open-weight models"),
    ("Security", "AI red teaming, PCI-DSS, zero trust, software supply chains, log forensics"),
    ("Architecture", "Cloud, event-driven systems, digital identity and data exchange, high availability"),
    ("Code", "Python, Java, TypeScript, Go, Rust"),
    ("Languages", "English, Bangla"),
]
