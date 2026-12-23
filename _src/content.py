"""All text on the site. **bold** and [label](url) are supported."""
AX = "https://arxiv.org/abs/"
GH = "https://github.com/jahidul-arafat/"
LIVE = "https://jahidul-arafat.github.io/"

CONTACT = [
    ("LinkedIn", "https://www.linkedin.com/in/jahidul-arafat-791a7490/"),
    ("GitHub", "https://github.com/jahidul-arafat"),
    ("Google Scholar", "https://scholar.google.com/citations?user=jwpzeJ8AAAAJ"),
    ("ORCID", "https://orcid.org/0009-0009-4657-6439"),
]

INTRO = [
    "I am a technology leader and AI safety researcher. As **Chief Technology Advisor (Fractional CTO)** at Orange Business Development Ltd., I advise the CEO, CTO and team leads, and direct a team of about 20 people in 3 countries.",
    "AI can now do much of the work on its own. My part is the judgment around it: finding the real problem, designing the system, directing AI agents under clear rules, and checking the result before anyone relies on it.",
    "Since 2011 I have worked on digital government, cloud, payments and e-commerce, at Oracle, bKash and Harris Web Works before Orange. I am also a **PhD student in AI safety** and Presidential Graduate Research Fellow at Auburn University, USA.",
]

# name, organization and years, one line, link
SELECTED = [
    ("myGov, national services platform", "Orange, 2025 to present", "Redesigned the internal architecture of Bangladesh's one-stop platform for government services with the Orange team. It is in use today.", "projects.html#mygov"),
    ("National live streaming", "Oracle, 2022 to 2024", "Designed the cloud architecture for live cricket, sized for more than 10 million concurrent viewers.", "architecture.html#streaming"),
    ("Payment system for PCI-DSS", "bKash, 2021 to 2022", "Reviewed the system from architecture to source code with my team, redesigned it and took it to release.", "architecture.html#payments"),
    ("AI in business operations", "Orange, 2025 to present", "Put AI to work in sales, finance and internal support. In my own before-and-after comparison, invoice errors fell from 7% to 1%.", "projects.html#impact"),
    ("AI safety research", "Auburn University, 2024 to present", "Studying how to keep an AI application within its limits while someone tries to push it out.", "research.html#limits"),
]

JOBS = [
    dict(id="orange", stats=[('About 20', 'people led in 3 countries'), ('10', 'direct reports'), ('95%', 'less manual deployment work')], short="Orange BD", short_role="Chief Technology Advisor (Fractional CTO)", years="2025 to present", **{"from": 2025.54, "to": None},
         org="Orange Business Development Ltd.", roles=["Chief Technology Advisor (Fractional CTO)"], dates="Jul 2025 to present", place="Remote; company in Dhaka, Bangladesh",
         scope="Advises the CEO, CTO and team leads, and directs a cross-functional team.",
         work=[
             ("Leadership", [
                 "Runs development with **AI coding agents under configured rules**, part of 50+ agents managed across industry and research work, with human review, model routing and token cost control.",
                 "Ran **15+ executive and technical workshops** with 94% satisfaction, working with 10+ government agencies in 5+ countries.",
                 "Cut manual deployment work by **95%** with infrastructure as code, software bills of materials (SBOM) and zero-trust pipelines on Microsoft Azure.",
                 "Mentors engineers, sets delivery priorities, and reviews high-level, low-level, API and security designs.",
             ]),
             ("Digital government", [
                 "With the Orange team, redesigned the internal architecture of **[myGov](https://www.mygov.bd/)**, Bangladesh's one-stop platform for government services, and worked on its AI and retrieval-augmented generation (RAG). The new architecture is in use today.",
                 "Enterprise Architect on a **World Bank-backed** national e-services platform in the Caribbean: wrote the initial technical design, presented it to government and funding stakeholders, and leads its AI design.",
                 "Enterprise Architect for a **UNOPS** claims system in the Philippines, which shortened claim resolution time by 40%.",
                 "Lead AI solution architect for a proposal submitted to **[Cities Deliver: AI Solutions for Public Services](projects.html#cities)**, a program funded by The Rockefeller Foundation and OpenAI Foundation, with Orange as technical partner. Designed the overall proposal with the team.",
                 "Contributes to **UNDP** AI enablement work in Bangladesh as technical adviser.",
                 "Provides solution architecture for Bangladesh's digital services, including the Muktopaath e-learning platform and an e-Judiciary system for 70+ courts.",
             ]),
             ("AI products", [
                 "AI Architect for **[HeyHomeX](https://heyhomex.com/)**, a live US real estate platform in Hawaii, USA: designed its RAG-based AI and managed the lead architect, lead developer and development team.",
                 "Leads the design of a retail intelligence system for the UK, including its recommendation engine. It is under development.",
                 "Led solution design for **PodCast Buddy**, an AI assistant for live podcasts. It is live and rated 4.5 out of 5 by customers.",
                 "Designs RAG solutions and Model Context Protocol (MCP) servers that connect AI agents to business systems.",
             ])]),
    dict(id="auburn", stats=[('12', 'open-weight language models served and benchmarked'), ('92%', 'citation accuracy, CodeCite')], short="Auburn University", short_role="Research Fellow", years="2024 to present", **{"from": 2024.62, "to": None},
         org="Auburn University, USA", roles=["Presidential Graduate Research Fellow and Woltosz Fellow, PhD research in AI safety", "Lead Avatar Technology Developer, AI@AU (Apr 2026 to present)", "AI Security Researcher, AU-CAICE, internship (Sep 2026 to present)"],
         dates="Aug 2024 to present", place="Auburn, Alabama, USA",
         scope="Doctoral research in AI safety and AI agent safety, with avatar technology and AI security work.",
         work=[
             ("AI safety and security", [
                 "Studies how to keep AI applications and AI agents within safe limits, and how to test that they stay there.",
                 "Leads the design of a **secure orchestrator for AI agents** at AU-CAICE.",
                 "Works on AI attack and defense with about 20 security experts from universities and industry, including research for a consortium proposal submitted to the U.S. National Science Foundation (NSF).",
                 "Quantized, served and benchmarked **12 open-weight language models** on one shared GPU server.",
             ]),
             ("Avatar and voice technology", [
                 "Co-developed **[AUBRIA](https://aubria.ai/)**, Auburn's AI presenter, with conversational AI, voice synthesis and real-time lip sync.",
                 "Co-presented the opening keynote at **NCURA's Fifth AI Symposium**, New York, USA, 2026, with AUBRIA.",
                 "Built the [Alabama AI](https://alabama-ai.org/) and [Alabama SI](https://alabama-si.org/) consortium websites.",
             ]),
             ("Software systems research", [
                 "Built **CodeCite**, a citation-grounded RAG system with a code graph, evaluated across 6 language models.",
                 "Measured hidden dependencies in **500 projects across 10 package ecosystems**.",
                 "Showed through call-graph analysis that only **7.3%** of reported indirect vulnerabilities were in code the application could reach.",
                 "Co-authored **GraphRAG-GRC**, a knowledge graph and RAG framework for cross-border compliance.",
             ])]),
    dict(id="oracle", stats=[('10M+', 'concurrent viewers, by design'), ('30,000+', 'government websites moved to cloud'), ('51% to 82%', 'GPU utilization')], short="Oracle", short_role="Senior Solution & Cloud Architect", years="2022 to 2024", **{"from": 2022.2, "to": 2024.58},
         org="Oracle Bangladesh Limited", roles=["Senior Technology Solution & Cloud Architect"], dates="Mar 2022 to Jul 2024", place="Dhaka, Bangladesh",
         scope="Oracle Cloud Engineering for South Asia and ASEAN, with teams in Bangladesh, India, Singapore and the USA.",
         work=[
             ("National and global platforms", [
                 "Designed the full cloud architecture of a **national streaming platform for live cricket**, from workload and traffic analysis to go-live on Oracle Cloud: 10M+ concurrent users and 99.9% availability by design.",
                 "Designed the move of **Bangladesh's National Portal** to Oracle Cloud and Autonomous Database, now live with 30,000+ government websites.",
                 "Led solution design for an **ERP and cloud migration** at one of the world's largest NGOs, working in 50+ countries. It is live.",
             ]),
             ("Working with executives", [
                 "Met with CEOs, CTOs and managing directors in telecom, banking, consumer goods and manufacturing, and turned business problems into cloud solution proposals.",
                 "Prepared workload analysis, capacity planning and cloud budgets, and led discovery, executive demos, architecture workshops, proof-of-concept work and RFP responses.",
             ]),
             ("Engineering", [
                 "Built solutions on Autonomous Database, Oracle Cloud and Oracle's AI and machine learning platforms, and guided developers in using them.",
                 "Raised GPU utilization from **51% to 82%**, and cut provisioning time from 4 hours to 12 minutes.",
                 "Found high-availability and security weaknesses in cloud services and worked with Oracle product teams on fixes.",
             ])]),
    dict(id="bkash", stats=[('PCI-DSS', 'payment system reviewed, redesigned and made ready'), ('3 weeks to 5 days', 'release cycle'), ('92%', 'fraud detection rate')], short="bKash", short_role="Principal System Analyst", years="2021 to 2022", **{"from": 2021.46, "to": 2022.2},
         org="bKash Limited", roles=["Principal System Analyst, Reliability Engineering"], dates="Jun 2021 to Mar 2022", place="Dhaka, Bangladesh",
         scope="Bangladesh's largest mobile financial services platform, with 70M+ users. Two team leads as direct reports, and an 8-member machine learning team.",
         work=[("", [
             "Led the **PCI-DSS readiness** work with my team: audited the payment system from its architecture to its source code, over several rounds with the PCI-DSS team.",
             "**Re-architected the system** for PCI-DSS, in the cloud and on-premises, and took it to release.",
             "Shortened release cycles from **3 weeks to 5 days**.",
             "Led the machine learning team that built fraud detection models with a 92% detection rate, and the automated retraining pipelines behind them.",
             "Designed an event-driven system for 2.8 million events per hour.",
             "Coordinated teams moving the Merchant App from Microsoft Azure to on-premises infrastructure.",
             "Raised customer lifetime value by 18% with predictive analytics and A/B-tested campaigns.",
         ])]),
    dict(id="hww", stats=[('2 hours to 15 min', 'deployment time'), ('71%', 'fewer production incidents'), ('8 hours to 45 min', 'build pipeline')], short="Harris Web Works", short_role="Lead DevOps Engineer", years="2019 to 2021", **{"from": 2019.6, "to": 2021.4},
         org="Harris Web Works (HWW Digital Services)", roles=["Lead DevOps Engineer"], dates="Aug 2019 to May 2021", place="USA, remote",
         scope="US e-commerce agency. Five direct reports, with teams in the USA, Bangladesh and China.",
         work=[("", [
             "Cut deployment time from **2 hours to 15 minutes**, infrastructure cost by 25% and production incidents by 71%.",
             "Built a multi-region cloud platform on AWS with **99.99% uptime**, using GitOps, canary releases and CI/CD on Jenkins, Ansible and Docker.",
             "Scaled Magento e-commerce to 10M+ products and improved page-load time by 79%.",
             "Automated GDPR data privacy checks and passed all 12 audit reviews.",
             "Cut a 13-stage pipeline from 8 hours to 45 minutes.",
             "Designed a knowledge management system for 5,000+ users.",
         ])]),
    dict(id="baiust", stats=[('25', 'staff led: 20 teachers, 5 engineers'), ('500+', 'students taught'), ('16', 'industry partnerships')], short="BAIUST", short_role="Assistant Professor", years="2015 to 2020", **{"from": 2015.1, "to": 2020.2},
         org="Bangladesh Army International University of Science and Technology", roles=["Assistant Professor, Computer Science and Engineering", "Head of Department; founder and director of the ICT Cell"], dates="Feb 2015 to Mar 2020", place="Bangladesh",
         scope="Led a university department and its ICT team.",
         work=[("", [
             "Led departmental strategy, faculty hiring, curriculum modernization and accreditation.",
             "Built **16 partnerships** with software companies for industrial training, internships and joint projects.",
             "Taught Software Engineering, Machine Learning and Cybersecurity to **500+ students**, with an average evaluation of 4.7 out of 5.",
             "Developed curricula adopted by 2 partner institutions.",
             "Founded the ICT Cell and led its engineers in building the ERP, student management and examination systems.",
         ])]),
    dict(id="mist", stats=[('120+', 'students taught')], short="MIST", short_role="Lecturer", years="2014 to 2015", **{"from": 2014.0, "to": 2015.08},
         org="Military Institute of Science and Technology", roles=["Lecturer, Computer Science and Engineering"], dates="Jan 2014 to Jan 2015", place="Dhaka, Bangladesh",
         scope="Taught core computer science courses.",
         work=[("", ["Taught algorithms, compiler design, operating systems and computer networks.", "Worked on the design of the MSc curriculum in Computer Science and Engineering."])]),
    dict(id="htrc", stats=[], short="HTRC", short_role="Software Engineer", years="2011 to 2014", **{"from": 2011.2, "to": 2014.05},
         org="HTRC", roles=["Software Engineer, Financial Machine Learning"], dates="Mar 2011 to Jan 2014", place="Bangladesh and UK, remote",
         scope="Machine learning software for financial data.",
         work=[("", ["Developed financial data analysis and prediction models with clustering, nearest-neighbor and regression methods.", "Built Java services and REST APIs for the models."])]),
]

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

TALKS = [
    ("Opening keynote, co-presenter, 2026", "\"Beyond the Algorithm: Leading the Human Future of AI in Research Administration\", with the AI presenter AUBRIA and Bhuvaneshwari Bodakuntla, at [NCURA's Fifth AI Symposium](https://www.ncura.edu/Education/FifthAISymposium.aspx), New York, USA."),
    ("Program committee, 2025", "Short Papers and Emerging Results track, [EASE 2025](https://conf.researchr.org/profile/ease-2025/jahidularafat), the International Conference on Evaluation and Assessment in Software Engineering."),
    ("Workshops", "15+ executive and technical workshops for governments and industry, on digital services, digital identity, cloud and AI."),
]

# Flow figures. Lane: (name, kind, [(id, label, small label)]). Kinds set the color: person, ai, system, data, attack.
# Step: (paths, caption, tone). "a>b" sends data from a to b, "a!b" is stopped before b. Tone: "", "bad" or "ok".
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

ARCH = [
    dict(id="government", menu="Digital government platform", title="Digital government interoperability platform",
         sum="Separate government registries are joined so that a citizen gives each piece of information once. Every registry keeps ownership of its own data.",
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
         decisions=["One adapter for each registry, so one can change or go offline without breaking the rest.", "Registries keep ownership. The platform holds reusable copies with an end date, never a new master record.", "Stronger proof of identity only when the risk is higher, such as signing."],
         result="Generalized from my own architecture work. It shows a design, not measured results."),
    dict(id="agents", menu="Multi-agent orchestration", title="Multi-agent orchestration with fixed patterns",
         sum="Agents that talk freely are hard to predict, test and pay for. In this design, the way they cooperate is chosen and named in advance.",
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
         decisions=["Five fixed patterns instead of open conversation. This is less flexible, but each run can be tested and its cost limited.", "Give agents one shared way to reach documents and databases.", "Validate the combined answer before it reaches the user."],
         result="Personal project, designed and built hands-on. [Code](https://gitlab.com/jza0145/autogen_multiagent_hybrid_datasource)."),
    dict(id="codecite", menu="Verified code answers", title="Code answers with verified citations",
         sum="Language models can point to files or lines that do not exist. CodeCite checks every citation against the real code.",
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
         decisions=["Combine keyword and meaning search, because each misses what the other finds.", "Use the import graph to bring in related files that search alone would not return.", "Check citations by program, outside the model. This proves that the source exists. Whether it supports the answer still needs judgment."],
         result="Sole author of the paper and system. 92% citation accuracy over 180 queries on 30 Python repositories, tested with 6 language models. [Paper](https://arxiv.org/abs/2512.12117) and [code](https://github.com/jahidul-arafat/codecite)."),
    dict(id="podcast", menu="Live conversation agents", title="Real-time agents for live conversation",
         sum="PodCast Buddy follows a podcast as it happens and helps the host ask better questions.",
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
         decisions=["Several small agents, each with one job.", "Suggestions go to the host only, so a person always speaks."],
         result="Designed at Orange BD with the team, on OpenAI models. Live, rated 4.5 out of 5 by customers."),
    dict(id="avatar", menu="Real-time AI avatar", title="Real-time AI avatar with layered controls",
         sum="AUBRIA, Auburn's AI presenter, listens, answers and speaks in real time, with controls that reduce the risk of giving away private information.",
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
         decisions=["Several layers of control, so one mistake does not leak information.", "Open and proprietary models together, each where it fits best."],
         result="Co-developed at Auburn University, USA. AUBRIA co-presented a conference opening keynote in New York, USA, in 2026. [Meet AUBRIA](https://aubria.ai/)."),
    dict(id="streaming", label="A general pattern, viewer side only. Video ingest, encoding and origin are not drawn.", menu="National live streaming", title="National live streaming platform",
         sum="A big match brings most viewers within minutes, and a failure during play cannot be repaired later.",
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
         decisions=["Start from workload and traffic analysis, and size for the peak.", "Let the edge serve video, so the core only handles sign-in, playback rights and catalogue.", "Prepare capacity before the match instead of trusting automatic scaling alone. Some of it sits idle, but a sudden crowd is served.", "Keep analytics on its own event stream, away from playback."],
         result="Designed at Oracle, from analysis to go-live, with streaming providers in Singapore. Design capacity: 10M+ concurrent users and 99.9% availability."),
    dict(id="payments", menu="Payments under PCI-DSS", title="Payment architecture for PCI-DSS",
         sum="Any system that touches card data falls under strict PCI-DSS rules. Separating card storage and processing keeps the strictest controls in one small place.",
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
         decisions=["Separate card data into its own zone, reached by very few services.", "Validate each transaction in several steps before money moves.", "Collect access records from all zones, so an audit has its evidence."],
         result="At bKash, my team and I reviewed the payment system from architecture to source code, re-architected it for PCI-DSS in the cloud and on-premises, and released it. Shown here as a general pattern."),
    dict(id="fraud", menu="Fraud detection", title="Fraud detection with automated retraining",
         sum="Fraud patterns change, so a model that is trained once gets old. Retraining and testing have to be part of the system.",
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
         decisions=["Retrain by pipeline, not by hand.", "Test on recent payments before release, so a weaker model is not put to work."],
         result="I led the machine learning team at bKash that built fraud detection models with a 92% detection rate, and the automated retraining behind them. Shown here as a general pattern."),
    dict(id="stores", menu="Multi-region e-commerce", title="Multi-region e-commerce platform",
         sum="Releases took hours and carried risk, and the stores had to stay online while they changed.",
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
         decisions=["Keep every setting in Git, so each environment can be rebuilt.", "Release to a small share of traffic first.", "Run a full second region. It costs more, but a regional failure does not close the shop.", "Run privacy and compliance checks in the pipeline."],
         result="Led at Harris Web Works. Deployment time fell from 2 hours to 15 minutes, production incidents by 71% and infrastructure cost by 25%, with 99.99% uptime."),
]

# AI work with before and after figures: (tab, where, what, tools, [(measure, before, after, before text, after text, change, basis)])
IMPACT = [
    ("Sales", "Orange BD", "Leads are qualified and followed up by AI, with a personal message for each.", "OpenAI API, HubSpot, Make",
     [("Conversion rate", 8, 19, "8%", "19%", "more than doubled", "Measured"), ("Cost to win a customer", 100, 60, "before", "after", "40% lower", "Measured")]),
    ("Finance", "Orange BD", "Invoices are read, checked and matched to the accounts automatically.", "Google Document AI, Gemini, Python",
     [("Error rate", 7, 1, "7%", "1%", "86% fewer errors", "Measured"), ("Processing cost", 100, 23, "before", "after", "77% lower", "Measured")]),
    ("Company knowledge", "Orange BD", "An AI assistant answers staff questions from the company's own documents.", "OpenAI, Pinecone, LangChain",
     [("Time to find information", 1200, 30, "20 minutes", "30 seconds", "40 times faster", "Measured")]),
    ("Agent operations", "Orange BD", "A system of agents delegates internal tasks, carries them out and watches the results.", "LangGraph, Claude, n8n",
     [("Monthly operating cost", 100, 40, "before", "after", "60% lower", "Estimated")]),
    ("Avatar video", "Thinking Automata, the student team behind AUBRIA", "Training and marketing videos are made with an AI avatar.", "HeyGen, ElevenLabs",
     [("Cost per video", 100, 20, "before", "after", "80% lower", "Measured"), ("Production time", 72, 4, "3 days", "4 hours", "from days to hours", "Measured")]),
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

TEMPLATES = [
    ("Managed pipelines", "Amazon SageMaker"), ("Container clusters", "managed containers on AWS"), ("Batch high-performance computing", "AWS Batch"), ("Large data processing", "Amazon EMR with Spark"),
    ("Serverless containers", "AWS Fargate"), ("Research clusters", "AWS ParallelCluster"), ("Hybrid and multi-cloud", "several providers and on-premises"), ("Edge federated learning", "training close to the data"),
]

REPOS = [
    ("AI and knowledge systems", [
        ("CodeCite", "Ask questions about a codebase and get answers with checked citations. Python, FAISS, Neo4j.", [("Code", GH + "codecite"), ("Paper", AX + "2512.12117")]),
        ("GraphRAG-GRC", "Knowledge graph and retrieval for comparing data protection rules across countries. Python, Neo4j.", [("Code", GH + "GraphRAG-GRC")]),
        ("Multi-agent RAG", "Agents that cooperate in five patterns over documents and SQL databases.", [("Code", "https://gitlab.com/jza0145/autogen_multiagent_hybrid_datasource")]),
        ("Enhanced DCGAN", "Image generation framework for MNIST and CIFAR-10, with an installable test package. PyTorch.", [("Code", GH + "gan-mnist-cifar")]),
        ("AWS GenAI architecture visualizer", "Interactive view of how language models are trained on AWS, with cost and GPU use.", [("Code", GH + "aws_genai_architecture")]),
    ]),
    ("Security and software supply chain", [
        ("JALPA", "Python toolkit for log forensics, to find the main threat actor in server logs.", [("Code", GH + "JALPA-log-forensics-Python-Toolkit")]),
        ("Java dependency parser", "Reads Java source code and maps the dependencies between classes. TypeScript and Java.", [("Code", GH + "java-ast-dependency-parser-research")]),
    ]),
    ("Learning material", [
        ("Bellman-Ford visualization", "Step through the shortest path algorithm on a graph.", [("Open", LIVE + "bellman-ford-visualization/"), ("Code", GH + "bellman-ford-visualization")]),
        ("Prim's algorithm visualization", "Watch a minimum spanning tree grow step by step.", [("Open", LIVE + "prims_mst_visualization/"), ("Code", GH + "prims_mst_visualization")]),
        ("AUbatch", "A CPU job scheduler in the browser with first-come, shortest-job and priority policies, and a benchmark.", [("Open", LIVE + "aubatch/"), ("Code", GH + "aubatch")]),
        ("Kafka and ksqlDB", "Worked examples of stream processing in Java.", [("Code", GH + "mastering-kafka-ksqldb")]),
    ]),
]

EDUCATION = [
    ("PhD, Computer Science and Software Engineering", "Auburn University, USA. In progress since 2024, expected December 2027. Research in AI safety. CGPA 4.00 out of 4.00."),
    ("Presidential Graduate Research Fellowship", "Auburn University, USA. 2024 to present, active."),
    ("Woltosz Fellowship", "Four-year fellowship, Auburn University, USA. 2024 to present, active."),
    ("MSc, Information System Security", "Bangladesh University of Professionals, 2024."),
    ("MSc (TE), Computer Science and IT", "Islamic University of Technology, 2011."),
    ("BSc, Computer Science and Engineering", "University of Dhaka, 2008."),
]

SKILLS = [
    ("Agentic AI", "Multi-agent orchestration, context engineering, Model Context Protocol, AI coding agents, human review"),
    ("Language models", "RAG and GraphRAG, evaluation, guardrails, observability, fine-tuning (supervised, PPO), quantizing and serving open-weight models with vLLM"),
    ("AI security", "Red teaming, prompt injection and jailbreak testing, secure agent design, testing aligned with NIST AI RMF (Measure)"),
    ("Avatar and voice", "Conversational AI, voice synthesis, real-time lip sync"),
    ("Cloud platforms", "AWS, Microsoft Azure, Oracle Cloud, containers, Terraform, GitOps, CI/CD, GPU and token cost"),
    ("Fintech and data privacy", "Event-driven payments, PCI-DSS, GDPR"),
    ("Digital government", "National registries, interoperability, digital identity, eSignature, consent-based data reuse"),
    ("Supply chain and forensics", "SBOM, reachability analysis, zero trust, log forensics, incident response"),
    ("Programming", "Python, Java, TypeScript, Node.js, React, Go, Rust"),
    ("Leadership", "Hiring, mentoring, design review, delivery planning, capacity planning, executive workshops"),
    ("Languages", "English (professional), Bangla (native)"),
]

TEACHING = [
    ("BAIUST, 2015 to 2020", "Software Engineering, Machine Learning and Cybersecurity for 500+ students, with an average evaluation of 4.7 out of 5."),
    ("MIST, 2014 to 2015", "Algorithms, compiler design, operating systems and networks for 120+ students."),
]

CERTS = [
    ("Oracle Cloud", "Architect Professional (2021), Architect Associate (2021), Security Associate (2022), Developer Associate (2021), Cloud Operations Associate (2021)"),
    ("Oracle specialist certificates", "Autonomous Database, Machine Learning, Database Services, Database Migration and Integration, Application Integration (2021); Identity and Security Management (2022)"),
    ("Security", "PCI-DSS Implementer, SISA CPISI (2021); IBM Cybersecurity Analyst (2021); ISO/IEC 27001 Associate (2021); Certified Ethical Hacker (2021 to 2024); ISC2 Certified in Cybersecurity (2023 to 2026)"),
    ("AWS, Red Hat and Alibaba Cloud", "AWS Solutions Architect Associate (2021 to 2024); Red Hat Certified System Administrator (2019 to 2022); Alibaba Cloud Machine Learning, DevOps and Innovative Computing (2021 to 2023)"),
    ("Research practice", "CITI Program: Research Security (2026 to 2027), Responsible Conduct of Research (2026 to 2029), NSF Investigator Responsibilities (2026 to 2030)"),
    ("Management", "Harvard ManageMentor Coaching (2022); IBM Enterprise Design Thinking Practitioner and Co-Creator (2021)"),
]

# ---- Figures. Every number is from the linked paper, the program's public page or the work history above. ----

CUTS = [("Server setup", "Oracle", "4 hours", "12 minutes", 95), ("Build pipeline", "Harris Web Works", "8 hours", "45 minutes", 91),
        ("Deployment", "Harris Web Works", "2 hours", "15 minutes", 88), ("Release cycle", "bKash", "3 weeks", "5 days", 76)]
OTHER_CUTS = [("Manual deployment work", "Orange BD", 95), ("Page-load time", "Harris Web Works", 79), ("Production incidents", "Harris Web Works", 71),
              ("Claim resolution time", "UNOPS system, Orange BD", 40), ("Infrastructure cost", "Harris Web Works", 25)]

AREAS = ["AI", "Cloud", "Security", "Public service", "Payments", "Lead role"]
PROJECTS = [
    ("myGov, Bangladesh", "Architect, with the Orange team", "2025 to present", "Live", "AI, Public service", "With the Orange team, redesigned the internal architecture of the [one-stop platform for government services](https://www.mygov.bd/), and worked on its AI."),
    ("National live streaming", "Cloud architect", "2022 to 2024", "Live", "Cloud, Lead role", "Designed the full cloud architecture for live cricket, for 10M+ concurrent viewers by design. [See the design](architecture.html#streaming)."),
    ("PCI-DSS readiness, bKash", "Lead, with my team", "2021 to 2022", "Delivered", "Cloud, Security, Payments, Lead role", "With my team, reviewed the payment system from architecture to source code, re-architected it for the cloud and on-premises, and released it. [See the pattern](architecture.html#payments)."),
    ("Bangladesh National Portal", "Cloud architect", "2022 to 2024", "Live", "Cloud, Public service, Lead role", "Designed the move of 30,000+ government websites to Oracle Cloud."),
    ("UNOPS claims system", "Enterprise Architect", "Since 2025", "Delivered", "Public service, Lead role", "Enterprise Architect for a system in the Philippines that cut claim resolution time by 40%."),
    ("Global NGO cloud migration", "Solution design lead", "2022 to 2024", "Live", "Cloud, Lead role", "Led solution design for the ERP and cloud migration of one of the world's largest NGOs, working in 50+ countries."),
    ("HeyHomeX", "AI Architect", "2025 to present", "Live", "AI, Lead role", "AI Architect for a [US real estate platform](https://heyhomex.com/) that matches homes and neighborhoods to how people live."),
    ("PodCast Buddy", "Solution design lead", "2025 to present", "Live", "AI, Lead role", "AI agents that help a podcast host during the conversation, designed with the Orange team. [See the design](architecture.html#podcast)."),
    ("Fraud detection models", "Machine learning team lead", "2021 to 2022", "Delivered", "AI, Payments, Lead role", "Led the bKash machine learning team that built models with a 92% detection rate."),
    ("Multi-region online stores", "Lead DevOps Engineer", "2019 to 2021", "Delivered", "Cloud, Lead role", "Led cloud hosting and releases for US online stores, with 99.99% uptime. [See the design](architecture.html#stores)."),
    ("AUBRIA, AI presenter", "Co-developer", "2026", "Live", "AI", "Co-developed [Auburn's talking avatar](https://aubria.ai/) and co-presented a conference opening keynote with it in New York, USA."),
    ("Caribbean e-services platform", "Enterprise Architect", "2026", "In progress", "AI, Public service, Lead role", "Enterprise Architect on a World Bank-backed national platform: wrote the initial technical design and leads its AI design."),
    ("UK retail intelligence", "Design lead", "2025 to present", "In build", "AI, Lead role", "Leads the design of the system and its recommendation engine."),
    ("AI agent orchestrator", "Security researcher, design lead", "2026", "In design", "AI, Security, Lead role", "Leads the design of a secure orchestrator for AI agents at AU-CAICE, Auburn University, USA."),
    ("AI scope and safety, PhD research", "Researcher", "2024 to present", "In progress", "AI, Security, Lead role", "Studies how to keep an AI application on its job, and tests defenses against attackers who adapt. [See more](research.html#limits)."),
    ("Cities Deliver", "Lead AI solution architect", "2026", "Submitted", "AI, Public service, Lead role", "Lead AI solution architect for a proposal to a program funded by The Rockefeller Foundation and OpenAI Foundation. [See more](#cities)."),
    ("AI attack and defense, NSF proposal", "Researcher", "2026", "Submitted", "AI, Security", "Research on the AI arms race for a proposal that the Alabama AI and Alabama SI consortium submitted to the U.S. National Science Foundation. [See more](research.html#race)."),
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
CITY_DATES = [("Oct 2026", "Call opened", 1), ("Nov 2026", "First round closed; proposal submitted", 1), ("Jan 2027", "Interviews", 0), ("Mar 2027", "Second round due", 0), ("Apr 2027", "Decision", 0)]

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

# step, plain explanation, production question, what I do there
INSIDE = [
    ("Read", "Text is cut into small pieces called tokens, and each becomes a list of numbers.", "Why is the bill so high?", "Context engineering and token cost control: send only what the model needs."),
    ("Attend", "Attention decides which earlier words matter now. It keeps notes in memory, the KV cache.", "Why is it slow, and why does the GPU run out of memory?", "Memory sizing, quantized weights and serving with vLLM. Benchmarked 12 open-weight models on one GPU server."),
    ("Transform", "Layers of learned weights turn the words into meaning. This is where knowledge and habits live.", "Can it learn our way of working?", "Fine-tuning existing models with supervised training and reinforcement learning (PPO), and reviewing model architectures."),
    ("Score", "The model gives every possible next word a score, called a logit.", "Can someone push it into a bad answer?", "Work at the level of logits and gradients to study how attacks move these scores."),
    ("Answer", "One word is chosen, added, and the loop runs again.", "How do I know the answer is right and allowed?", "Checks on scope, citations and output before the user sees it."),
]

# question from a CEO or CTO, answer, where it was done (organization, what)
QUESTIONS = [
    ("Will the AI stay on its job?", "Set the limits outside the model, then attack them before others do.", [("Auburn University", "PhD research on AI scope and safety"), ("AU-CAICE", "design of a secure orchestrator for AI agents")]),
    ("Can we trust the answer?", "Let it answer only from known sources, and check every citation by program.", [("Auburn University", "CodeCite: 92% citation accuracy"), ("Orange BD", "AI and retrieval for myGov and HeyHomeX")]),
    ("What will it cost to run?", "Send each task to the smallest model that can do it, and keep the hardware busy.", [("Orange BD", "model routing and token cost control"), ("Oracle", "GPU utilization raised from 51% to 82%")]),
    ("Will it hold on the busiest day?", "Measure the traffic first, size for the peak, and let the edge take most of the load.", [("Oracle", "national live streaming, designed for 10M+ concurrent viewers"), ("bKash", "event-driven design for 2.8 million events per hour")]),
    ("Is our data safe?", "Keep sensitive data in a small zone that few services can reach, and log every access.", [("bKash", "payment system reviewed, redesigned and made ready for PCI-DSS")]),
    ("Who is in charge, people or AI?", "AI proposes, a person approves, and the rules are written down.", [("Orange BD and Auburn research", "50+ AI agents under configured rules, with human review"), ("Cities Deliver", "proposal in which people make the decisions")]),
]
