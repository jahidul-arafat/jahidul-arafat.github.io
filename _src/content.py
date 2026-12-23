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

TAGLINE = "I design systems that many people depend on, and I study how AI fails when someone wants it to."

INTRO = [
    "Today I work as a **fractional CTO**. I advise a chief executive, a CTO and their team leads on digital government and AI products, and direct about 20 people in three countries. I am also a **PhD student in AI safety** and Presidential Graduate Research Fellow at Auburn University, USA, and I researched the AI arms race for a proposal submitted to the U.S. National Science Foundation.",
    "The two halves need each other. In one I have to ship. In the other I try to break what looks finished. AI now drafts much of the code and the text, and what is left is the harder part: choosing the right problem, setting the limits, and deciding when an answer is good enough to act on.",
]

# title, years, one or two sentences, link
SELECTED = [
    ("Sized for ten million viewers at once", "2022 to 2024", "Nearly everyone arrives in the same few minutes, and a failure cannot be replayed. I designed the cloud platform for national live cricket, sized for more than 10 million concurrent viewers.", "projects.html#streaming"),
    ("A payment system made ready for PCI-DSS", "2021 to 2022", "The fewer parts of a system touch card data, the safer it is. My team and I read it from architecture to source code, redesigned it and released it.", "projects.html#payments"),
    ("Government services that stop asking twice", "2025 to present", "With my team I redesigned the inside of a national one-stop platform for government services. The new architecture is in use today.", "projects.html#government"),
    ("AI in ordinary office work", "2025 to present", "Invoices, sales leads and staff questions. Invoice errors fell from 7% to 1% in my own before-and-after comparison.", "projects.html#impact"),
    ("Can an AI application be kept on its task?", "PhD, 2024 to present", "A fixed test tells you little about an attacker who learns from each refusal. That attacker is the one I study.", "research.html#limits"),
]

# ---- Work: each piece is a problem, what I did about it, and what it cost ----
# Flow figures. Lane: (name, kind, [(id, label, small label)]). Kinds set the color: person, ai, system, data, attack.
# Step: (paths, caption, tone). "a>b" sends data from a to b, "a!b" is stopped before b. Tone: "", "bad" or "ok".
CASES = [
    dict(id="streaming", menu="Live streaming at peak", label="A general pattern, viewer side only. Video ingest, encoding and origin are not drawn.", title="Sized for ten million viewers at once",
         sum="Live sport is an unkind workload. Most of the audience arrives within minutes, and nobody will accept a repair after the final ball.",
         story=["I was the cloud architect for a national cricket streaming platform, from the first traffic analysis to go-live, working with streaming providers abroad. The useful question is not only how much traffic will come, but which requests have to reach the core at all. Video does not. Signing in and checking who may watch do."],
         lanes=[
             ("Viewers", "person", [("mob", "Mobile apps", ""), ("web", "Web", ""), ("tv", "Connected TV", "")]),
             ("Edge", "system", [("cdn", "Content delivery", "serves most video"), ("waf", "Protection", "firewall, rate limits")]),
             ("Entry", "system", [("lb", "API gateway", "spreads and checks")]),
             ("Services", "ai", [("play", "Playback", "who may watch"), ("cat", "Catalogue", "matches, schedules"), ("scale", "Autoscaling", "grows with demand")]),
             ("Data", "data", [("ch", "Cache", "answers first"), ("db", "Database cluster", "highly available"), ("ev", "Event stream", "live analytics")]),
         ],
         steps=[
             ("mob>cdn web>cdn tv>cdn", "The match starts and everyone arrives at once.", ""),
             ("cdn>mob cdn>web cdn>tv", "The edge serves the video from nearby, so most requests end here.", "ok"),
             ("mob>waf waf>lb lb>play lb>cat", "Only sign-in and playback rights go further, and harmful traffic is filtered.", ""),
             ("play>ch ch>db", "Services ask the cache first. The database sees very little.", ""),
             ("scale>play scale>cat play>ev", "Capacity grows with demand, and analytics runs on its own stream.", "ok"),
         ],
         decisions=["**Let the edge carry the video.** The core then handles only sign-in, playback rights and the catalogue.", "**Prepare capacity before the match.** Automatic scaling reacts after the crowd has arrived. The price is hardware that sits idle for part of the day.", "**Keep analytics on its own stream.** A slow report must never slow down playback."],
         result="Design targets: more than 10 million concurrent viewers and 99.9% availability. The platform is live. These are the figures it was sized for, not a measured peak."),
    dict(id="payments", menu="Payments under PCI-DSS", title="A payment system made ready for PCI-DSS",
         sum="PCI-DSS applies to every part of a system that touches card data. So the first design question is how few parts can touch it.",
         story=["I led the readiness work on a payment platform with tens of millions of users. My team and I went from the architecture down to the source code, over several rounds with the PCI-DSS team. We then redesigned the system, partly in the cloud and partly on-premises, and took it to release."],
         lanes=[
             ("Outside", "person", [("app", "Customer app", ""), ("net", "Card networks", "Visa, Mastercard, Amex")]),
             ("Public zone", "system", [("fw", "Web firewall", "filters traffic"), ("plb", "Load balancer", "encrypted only")]),
             ("Application zone", "ai", [("pay", "Payment service", "validates in steps"), ("wal", "Wallet connector", "moves the balance")]),
             ("Card data zone", "attack", [("card", "Card processing", "smallest service"), ("vault", "Encrypted store", "keys kept apart")]),
             ("Evidence", "data", [("log", "Access log", "who touched what"), ("mon", "Monitoring", "alerts and review")]),
         ],
         steps=[
             ("app>fw fw>plb plb>pay", "A payment arrives encrypted, passes the firewall and is checked in several steps.", ""),
             ("pay>card card>vault", "Only the payment service may call the card data zone.", ""),
             ("card>net net>card", "The card network approves or declines the payment.", ""),
             ("card>pay pay>wal", "Only after approval does the balance move.", "ok"),
             ("fw>log pay>log card>log log>mon", "Every zone records who touched what, ready for the audit.", ""),
         ],
         decisions=["**Give card data its own zone, reached by very few services.** Everything outside it becomes easier to change and to audit. The price is one more network step in each payment.", "**Move the balance last.** It moves only after the card network has approved.", "**Collect evidence as the system runs.** Access records from every zone are ready when an auditor asks, not rebuilt afterwards."],
         result="A general pattern, not the design of the real system."),
    dict(id="government", menu="Digital government", title="Government services that stop asking twice",
         sum="A citizen gives the same facts to one office after another, because each office keeps its own register. Merging the registers looks tidy and rarely survives the question of who owns the data.",
         story=["I prefer to leave each register where it is and connect them. The pattern below, a digital government interoperability platform, is generalized from my own architecture work.", "With my team I also redesigned the internal architecture of a national one-stop platform for government services, and worked on its AI. That redesign is in use today."],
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
         decisions=["**One adapter for each register.** One can change or go offline without breaking the rest. The price is an adapter to maintain for every register.", "**Registers keep ownership.** The platform holds reusable copies with an end date, never a second master record.", "**Ask for stronger proof of identity only when the risk is higher**, such as signing."],
         result="The figure shows a design, not measured results."),
    dict(id="impact", menu="AI in office work"),
    dict(id="agents", menu="Directing AI agents", title="Agents that can be tested",
         sum="Let AI agents talk freely and they will often solve the problem. They will also be hard to predict, to test and to pay for.",
         story=["This system does the opposite. The ways in which agents may cooperate are fixed and named in advance, and a manager picks one for each task. It gives up some flexibility for runs that can be repeated and limited in cost."],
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
             ("par>vec par>sql par>cache", "The agents reach documents and databases through one shared way.", ""),
             ("vec>par sql>par cache>par par>spec", "They bring the facts together, and the expert checks them.", ""),
             ("spec>val val>user", "The combined answer is validated before the user sees it.", "ok"),
         ],
         decisions=["**Five fixed patterns instead of open conversation.** Some tasks would go better with more freedom. Accountability matters more to me.", "**One shared way to reach documents and databases**, so access can be controlled in one place.", "**Validate the combined answer**, not only the parts."],
         result="A personal project that I designed and built. [Code](https://gitlab.com/jza0145/autogen_multiagent_hybrid_datasource)."),
    dict(id="podcast", menu="An assistant for live talk", title="Help the host, and stay out of the way",
         sum="A podcast host has to listen, think of the next question and remember what was said, all at once. An assistant that adds to that load is worse than none.",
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
         decisions=["**Several small agents, each with one job.** Each can be tested and replaced alone.", "**Suggestions go to the host only.** A person always decides what is said, so a weak suggestion costs a glance and not the show."],
         result="Designed with my team on commercial language models. Live, and rated 4.5 out of 5 by its customers."),
    dict(id="avatar", menu="A talking AI presenter", title="An AI presenter that knows when not to answer",
         sum="On a stage there is no time to review an answer. If the avatar says something private, the audience has already heard it.",
         story=["AUBRIA is Auburn University's AI presenter: it listens, answers and speaks in real time. I co-developed it, and in 2026 we presented an opening keynote together, with a colleague, in New York, USA."],
         lanes=[
             ("Audience", "person", [("ppl", "Visitor", "asks out loud")]),
             ("Think", "ai", [("conv", "Conversational AI", "finds the answer")]),
             ("Protect", "data", [("ctrl", "Layered controls", "hold private information")]),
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
         decisions=["**Several layers of control between the answer and the voice.** One mistake should not be enough to leak something.", "**Mix open and proprietary models**, each where it fits best. The price is more parts to keep in step."],
         result="[Meet AUBRIA](https://aubria.ai/)."),
    dict(id="fraud", menu="Fraud detection", title="A fraud model starts aging the day it ships",
         sum="Fraudsters change their habits as soon as the old ones stop working. The model matters less than the way it is replaced.",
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
         decisions=["**Retrain by pipeline, not by hand.** Otherwise it happens when someone has time.", "**A new model must beat the old one on recent payments** before it goes to work."],
         result="The models reached a 92% detection rate. The figure is a general pattern, not the design of the real system."),
    dict(id="stores", menu="Releases without fear", title="Releases that stopped being events",
         sum="When a release takes hours and can take the shop offline, people release less often, and each release then carries more risk.",
         story=["I led DevOps for US online stores and scaled their catalogue to more than 10 million products. We worked on the size of each change first and its speed second."],
         lanes=[
             ("Change", "person", [("git", "Git", "code and settings")]),
             ("Build", "system", [("ci", "CI pipeline", "build, test, compliance"), ("img", "Image registry", "approved builds")]),
             ("Release", "ai", [("ops", "GitOps controller", "regions follow Git"), ("can", "Canary release", "a few users first")]),
             ("Regions", "system", [("ra", "Region A", "containers, Magento"), ("rb", "Region B", "same setup")]),
             ("Data", "data", [("red", "Cache", "automatic failover"), ("dbs", "Database", "copy in each region")]),
         ],
         steps=[
             ("git>ci ci>img", "A change is built, tested and checked for privacy rules.", ""),
             ("img>ops git>ops ops>can can>ra", "A small share of users gets it first.", ""),
             ("ops>ra ops>rb", "If all is well, every region follows. The setup is the same code.", "ok"),
             ("ra>red ra>dbs rb>red rb>dbs", "Each region has its own copy of the data, so either one can take over.", ""),
         ],
         decisions=["**Keep every setting in Git.** Any environment can be rebuilt from it.", "**Show a change to a few users first.**", "**Run a full second region.** It is the most expensive choice here, and the reason a regional failure does not close the shop.", "**Check privacy rules in the pipeline**, where they cannot be forgotten."],
         result="Deployment went from 2 hours to 15 minutes. Production incidents fell by 71% and infrastructure cost by 25%, with 99.99% uptime."),
    dict(id="city", menu="AI for city services"),
    dict(id="other", menu="Other work"),
]

IMPACT_TEXT = [
    "The question I ask first is dull: what does this job take today, and who fixes it when it goes wrong? Without that number, every AI project succeeds.",
    "Below are five jobs, before and after. The comparisons are mine, taken from system logs, sales and billing records and time stamps.",
]
# area, what was built, [(measure, before, after, change, basis)]
IMPACT = [
    ("Sales", "AI qualifies and follows up leads, and drafts a personal message for each.", [("Leads that became customers", "8%", "19%", "more than doubled", "Measured"), ("Cost to win a customer", "", "", "40% lower", "Measured")]),
    ("Finance", "Invoices are read, checked and matched to the accounts.", [("Invoices with errors", "7%", "1%", "86% fewer", "Measured"), ("Processing cost", "", "", "77% lower", "Measured")]),
    ("Company knowledge", "An assistant answers staff from the company's own documents.", [("Time to find an answer", "20 minutes", "30 seconds", "40 times faster", "Measured")]),
    ("Internal tasks", "A system of agents delegates work, carries it out and watches the result.", [("Monthly running cost", "", "", "60% lower", "Estimated")]),
    ("Training videos", "An AI avatar presents them. Made with a student team at Auburn.", [("Cost per video", "", "", "80% lower", "Measured"), ("Time to produce one", "3 days", "4 hours", "", "Measured")]),
]

CITY_TEXT = [
    "I was lead AI solution architect for a proposal on AI in city services, and designed it with my team. The rule we built around was simple: AI sorts, groups and suggests, and an officer decides.",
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
    ("crew>res", "The resident hears what was done. Trust grows, and the next report is better.", "ok"),
])

CITY_DECISIONS = ["**AI never approves.** This is slower than full automation. It also means that someone can be asked why.", "**Group the repeats first.** Many reports about one broken pipe are one job, not many.", "**Tell the resident what was done.** Without that step, people stop reporting."]

# what, years and status, one or two sentences
OTHER = [
    ("30,000 government websites, one move", "2022 to 2024, live", "I designed the move of a national portal and its sites to the cloud, on a managed database."),
    ("An ERP for an organization in 50 countries", "2022 to 2024, live", "I led solution design for the ERP and cloud migration of one of the world's largest non-governmental organizations."),
    ("Claims that wait less", "Since 2025, delivered", "As enterprise architect for an international agency's claims system in the Philippines, I worked on a design that cut the time to resolve a claim by 40%."),
    ("Homes that fit how people live", "2025 to present, live", "I am AI architect for a US real estate platform that matches people with homes and neighborhoods, and managed its development team."),
    ("A national e-services platform in the Caribbean", "2026, in progress", "I wrote the initial technical design, presented it to government and funders, and lead the AI design."),
    ("What should a shop stock next?", "2025 to present, in build", "I lead the design of a retail intelligence system for the UK, with its recommendation engine."),
    ("A secure orchestrator for AI agents", "2026, in design", "I lead this design in an AI security research internship at Auburn University."),
]

# ---- Research: a question, what we found, and what the finding does not show ----
RESEARCH = dict(
    limits=("Can an AI application be kept on its task?",
            "An assistant built to answer billing questions should not give medical advice, however politely it is asked. Many can be talked into it. My PhD asks what it takes to hold the line.",
            ["Many defenses look strong because they are tested once, with a fixed list of attacks. A real attacker reads the refusal and tries again. So I test defenses against attackers that learn, on open-weight models that I run myself.",
             "The papers are still in preparation, so I report no results here. The figures explain the problem."]),
    race=("What changes when both sides have AI?",
          "AI makes a new attack cheap to write. It makes the same attack cheap to run against yourself, before someone else does.",
          ["I researched this arms race, with security experts from universities and industry, for a proposal that a research consortium submitted to the U.S. National Science Foundation. The proposal is submitted; it is not an award.",
           "No single defense settles it. What can be improved is the time between seeing a new attack and being ready for it."]),
    inside=("What is the model actually doing?",
            "Executives ask why the bill is high or why it is slow. The answer is usually in one of five stages inside the model.",
            ["I work at that level: attention memory, token scores, gradients, fine-tuning of existing models, and shrinking models so that they fit. I have quantized, served and tested 12 open-weight models on one shared GPU server."]),
    codecite=("Can a model be made to show its sources?",
              "A language model can cite line 40 of a file that has 30 lines, and sound sure about it. I wanted the citation checked by something that cannot be persuaded.",
              ["CodeCite answers questions about source code and cites the lines it used. A plain program, not the model, then checks that those lines exist and were really retrieved. Over 180 questions on 30 repositories, 92% of citations were correct.",
               "The check proves that the source exists. Whether it supports the answer still takes judgment."]),
    hidden=("How much software do you not know you are running?",
            "You choose one package, and it brings others that you never chose. I counted them in 500 open-source projects across 10 ecosystems.",
            ["The surprise was the order. JavaScript's npm has the reputation, but Java's Maven multiplies most: about 25 hidden packages for each chosen one on average, against 4 for npm. A few very large projects pull that average up, so the middle project is worth reading too.",
             "This matters on the day a hidden package turns out to be unsafe. A team that knows its multiplier knows how much it has to watch."]),
    privacy=("What does privacy cost, and who can pay less?",
             "Factories or hospitals can train one model without sharing their data. The stronger the privacy protection, the less the model learns.",
             ["Experts already know rules that the data must obey. Giving the model those rules cut the lost accuracy by about half or more at every privacy level I tested.",
              "The sites were simulated by splitting one public dataset. It still has to be tried on sites that are truly separate."]),
    skin=("Why does medical AI fail on new patients?",
          "Much attention goes to skin tone, with good reason. We found that a change in the diseases themselves explained more of the drop.",
          ["A model trained only on skin cancer lost about two thirds of its accuracy on other skin conditions. Models trained on wider data lost less. The two test sets do not have the same number of classes, so the pattern matters more than the exact drop."]),
)

def _guard():
    return [("Sender", "attack", [("msg", "Message", "or a document")]),
            ("Before", "system", [("inp", "Input check", "")]),
            ("Model", "ai", [("llmx", "Language model", "with its rules")]),
            ("After", "system", [("outp", "Output check", "")]),
            ("Reader", "person", [("ans", "Answer", "")])]


GUARD = [
    ("Prompt injection", _guard(), [
        ("msg>inp", "A normal document arrives. Inside it, someone has hidden an instruction.", "bad"),
        ("inp>llmx", "The check sees ordinary text and lets it pass.", "bad"),
        ("llmx>outp", "The model may obey the hidden words as if its owner wrote them.", "bad"),
        ("outp!ans", "A check outside the model can still stop it. For agents, limits on tools and data matter even more.", ""),
    ]),
    ("Jailbreak", _guard(), [
        ("msg>inp inp>llmx", "The attacker uses role-play or tricks. Nothing in the words looks forbidden.", "bad"),
        ("llmx>outp", "The model is talked out of its own rules.", "bad"),
        ("outp!ans", "Rules inside the model are not enough. The limit has to stand outside it.", ""),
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
SKIN = [("Trained on skin cancer only", 0.62, 0.21, 0.14), ("DermLIP", 0.52, 0.36, 0.14), ("MONET", 0.52, 0.34, 0.10), ("DINOv3", 0.47, 0.31, 0.18)]

RACE = ([
    ("Attacker, with AI", "attack", [("probe", "Probe", "find the limits"), ("adapt2", "Adapt", "change the attack")]),
    ("Defense", "system", [("shield", "Checks", "before and after the model"), ("harden", "Harden", "better rules")]),
    ("AI system", "ai", [("target", "The AI at work", "")]),
    ("Defender, with AI", "data", [("watch", "Watch", "see what got through"), ("retest", "Retest", "attack ourselves first")]),
], [
    ("probe!shield", "The attacker sends many messages to learn what is refused.", ""),
    ("probe>adapt2", "AI studies the refusals and writes new attacks, fast and cheap.", "bad"),
    ("adapt2>shield shield>target", "A changed attack passes the old checks.", "bad"),
    ("target>watch watch>retest", "The defender sees it, and runs the same attack against its own system.", ""),
    ("retest>harden harden>shield", "What was learned becomes a new rule.", "ok"),
    ("adapt2!shield", "The same attack is now stopped. Then the race starts again.", "ok"),
])

CODECITE = dict(
         lanes=[
             ("Question", "person", [("dev", "Developer", "asks about the code")]),
             ("Search", "system", [("bm", "Keyword search", "BM25"), ("emb", "Meaning search", "BGE embeddings")]),
             ("Expand and rank", "data", [("graph", "Code graph", "Neo4j"), ("rank", "Reranking", "cross-encoder"), ("pack", "Context packing", "within budget")]),
             ("Answer", "ai", [("llm", "Language model", "only from given code")]),
             ("Check", "data", [("cite", "Citation check", "by program")]),
         ],
         steps=[
             ("dev>bm dev>emb", "Two searches run on the same question. Each finds what the other misses.", ""),
             ("bm>graph emb>graph graph>rank", "The code graph adds related files that search alone would not return.", ""),
             ("rank>pack pack>llm", "The best pieces, with line numbers, go to the language model.", ""),
             ("llm!cite", "A citation that does not match real lines is stopped here.", "bad"),
             ("llm>cite cite>dev", "An answer passes when the lines it cites match the retrieved code.", "ok"),
         ],
         decisions=["**Search by keyword and by meaning.** Each misses what the other finds.", "**Follow the imports.** The code graph brings in related files that neither search returns.", "**Check outside the model.** A model asked to check itself may simply agree."])

# stage, what happens, the question it raises, what I do there
INSIDE = [
    ("Read", "Text is cut into tokens, and each becomes a list of numbers.", "Why is the bill so high?", "Send only what the model needs, and send each task to the smallest model that can do it."),
    ("Attend", "The model decides which earlier words matter now, and keeps notes in memory.", "Why is it slow, and why does the GPU run out of memory?", "Size that memory, shrink the weights, and share one server between requests."),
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
USEFUL_LEAD = "I am most useful when a technical choice has become a business problem, or is about to."
# situation, what I do, evidence
USEFUL = [
    ("Everyone likes the AI demo, and nobody dares to release it.", "I ask what happens when it is wrong, and who notices. Then I put the limits outside the model, and attack them before anyone else does.", "This is the subject of my PhD, and of my work on [AI presenters](projects.html#avatar) and [checked answers](research.html#codecite)."),
    ("One day a year, everyone arrives at once.", "I measure the traffic first and design so that most of it never reaches the core.", "[Live cricket](projects.html#streaming), designed for more than 10 million concurrent viewers, and an event-driven system for 2.8 million events an hour."),
    ("An audit is coming, and the system was not built for one.", "I look for the smallest part that has to touch sensitive data, and move the rest away from it.", "[A payment system](projects.html#payments) reviewed, redesigned and made ready for PCI-DSS."),
    ("Your AI agents work, but nobody can say what they cost or who checks them.", "I set tools, model, budget and limits for each agent, and name the points where a person must approve.", "I run more than 50 agents under written rules across industry and research work."),
    ("The cloud or GPU bill grows faster than the business.", "I look at what sits idle before asking for a discount.", "I raised GPU utilization from 51% to 82% on one platform, and cut infrastructure cost by 25% on [another](projects.html#stores)."),
    ("The board and the engineers describe the same project differently.", "I translate in both directions, without making it sound simpler than it is.", "I have worked with chief executives in telecom, banking, consumer goods and manufacturing, and I still review designs myself."),
]
WORK_LEAD = "AI is quick and confident, whether it is right or wrong. My value is in what surrounds it."
WORK_TEXT = ["Much of my development and research work now goes through AI agents. I decide what a good answer must look like before they start, split the work, give each agent its rules, and check what comes back. When a result is wrong, I correct the rule as well as the result.", "Two versions of the same job are below. The second is faster."]

VALUE = [
    ("With direction", [
        ("Direction", "person", [("think", "Think", "find the real problem"), ("design", "Design", "split the work, set rules"), ("check", "Check", "judge every result")]),
        ("AI agents", "ai", [("a1", "Research agent", ""), ("a2", "Coding agent", ""), ("a3", "Testing agent", ""), ("a4", "Writing agent", "")]),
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

RULES = ["**The limit stands outside the model.** A rule inside the model is a request.", "**A person approves what cannot be undone.**", "**Measure before, or do not claim after.**", "**Name the price of every choice.** A design with no drawbacks has not been looked at closely."]

# ---- About ----
ABOUT_LEAD = "I have built software, taught it, run it for millions of people and now try to break it. One question runs through all of it: can people rely on this?"
# years, heading, text
STORY = [
    ("2025 to present", "Fractional CTO", "I am Chief Technology Advisor (Fractional CTO) at a technology firm that builds digital government and AI products for clients in several countries. I advise its chief executive, CTO and team leads. About 20 people in three countries work under my direction, 10 of them reporting to me. Much of our development now runs through AI coding agents, with rules and human review. I have also given more than 15 workshops for executives and engineers, with 94% satisfaction."),
    ("2024 to present", "PhD in AI safety, Auburn University, USA", "I study how to keep AI applications and agents within their limits, and how to test that they stay there. I hold the Presidential Graduate Research Fellowship and the Woltosz Fellowship. I also lead avatar technology development and, since September 2026, work as an AI security researcher in an internship."),
    ("2022 to 2024", "Senior cloud architect", "At a global software and cloud company I designed national platforms for [streaming](projects.html#streaming) and government, and sat with chief executives to turn business problems into designs with a budget. On one platform, setting up a server went from 4 hours to 12 minutes."),
    ("2021 to 2022", "Payments and reliability", "At a leading fintech I led the [PCI-DSS readiness work](projects.html#payments) and the team behind its [fraud models](projects.html#fraud). Release cycles went from three weeks to five days."),
    ("2019 to 2021", "Lead DevOps engineer", "For a US e-commerce agency I led five engineers and worked with teams in three countries. We made [releases smaller, faster and safer](projects.html#stores), and passed all 12 data privacy audit reviews."),
    ("2014 to 2020", "Teaching, and running a department", "I taught at two universities, the last five years as an assistant professor, and became head of department with 25 staff. I taught software engineering, machine learning and cybersecurity to more than 500 students, hired faculty, and founded the team that built the university's own systems."),
    ("2011 to 2014", "Software engineer", "I built prediction models for financial data and the Java services around them."),
]
EDUCATION = [
    ("PhD, Computer Science and Software Engineering", "Auburn University, USA. AI safety. In progress, expected December 2027. CGPA 4.00 out of 4.00."),
    ("Fellowships", "Presidential Graduate Research Fellowship and Woltosz Fellowship, Auburn University, 2024 to present."),
    ("MSc, Information System Security", "2024"),
    ("MSc (TE), Computer Science and IT", "2011"),
    ("BSc, Computer Science and Engineering", "2008"),
    ("Certifications", "Cloud architecture and security, PCI-DSS implementation, ISO/IEC 27001 and ethical hacking. Some had an end date that has passed; [Credly](https://www.credly.com/users/jahidularafat) shows which."),
]
TALKS = [
    ("Opening keynote, 2026", "\"Beyond the Algorithm: Leading the Human Future of AI in Research Administration\". Co-presented with a colleague and the AI presenter AUBRIA at an AI symposium for university research administrators, New York, USA."),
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
