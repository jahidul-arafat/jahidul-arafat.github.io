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

NUMBERS = [
    ("About 20", "people led across 3 countries, 10 as direct reports"),
    ("30,000+", "government websites on a national portal whose cloud move I designed"),
    ("20+", "research papers, with 150+ citations"),
    ("50+", "AI agents managed under configured rules"),
    ("500+", "university students taught"),
]

HIGHLIGHTS = [
    ("myGov, Bangladesh", "With the Orange team, redesigned the internal architecture of the country's one-stop platform for government services, and worked on its AI and retrieval. The new architecture is active.", "experience.html#orange"),
    ("National live streaming platform", "Designed the full cloud architecture for live cricket, from traffic analysis to go-live, for 10M+ concurrent viewers by design.", "architecture.html#streaming"),
    ("AUBRIA, AI presenter", "Co-developed Auburn University's conversational avatar, and co-presented a conference opening keynote with it in New York in 2026.", "experience.html#auburn"),
    ("HeyHomeX", "AI Architect for a live US real estate platform that recommends homes and neighborhoods to match how people live.", "experience.html#orange"),
    ("CodeCite", "Built a system that answers questions about code and cites the exact source lines, with 92% citation accuracy in its published evaluation.", "architecture.html#codecite"),
    ("Payment platform reliability", "At bKash, cut release cycles from 3 weeks to 5 days and led the Log4j response across payment infrastructure.", "experience.html#bkash"),
]

JOBS = [
    dict(id="orange", short="Orange BD", short_role="Chief Technology Advisor", years="2025 to now", **{"from": 2025.54, "to": None},
         org="Orange Business Development Ltd.", roles=["Chief Technology Advisor"], dates="Jul 2025 to present", place="Remote; company in Dhaka, Bangladesh",
         scope="Advises the CEO, CTO and team leads. Leads a cross-functional team of about 20 people in 3 countries, with 10 direct reports.",
         work=[
             ("Digital government", [
                 "With the Orange team, redesigned the internal architecture of **[myGov](https://www.mygov.bd/)**, Bangladesh's one-stop platform for government services, and worked on its AI and retrieval-augmented generation (RAG). The new architecture is active.",
                 "Enterprise Architect on a **World Bank-backed** national e-services platform in the Caribbean: wrote the initial technical design and leads its AI design.",
                 "Presented that solution to World Bank and government stakeholders in several workshop sessions of 3 to 4 hours: studied existing systems, identified pain points, and worked with developers to turn each one into the design.",
                 "Enterprise Architect for a **UNOPS** claims system in the Philippines, which shortened claim resolution time by 40%.",
                 "Contributes to **UNDP** AI enablement work in Bangladesh as technical adviser.",
                 "Provides solution architecture for Bangladesh's digital services, including the Muktopaath e-learning platform and an e-Judiciary system for 70+ courts.",
             ]),
             ("AI products", [
                 "AI Architect for **[HeyHomeX](https://heyhomex.com/)**, a live US real estate platform in Hawaii: designed its RAG-based AI and managed the lead architect, lead developer and development team.",
                 "Leads the design of a retail intelligence system for the UK, including its recommendation engine. It is under development.",
                 "Led solution design for **PodCast Buddy**, an AI assistant for podcasts, with 3x growth in user engagement and a beta launch in 2 markets.",
                 "Designs RAG solutions and Model Context Protocol (MCP) servers that connect AI agents to business systems.",
             ]),
             ("Leading people and delivery", [
                 "Runs development with **AI coding agents under configured rules**, part of 50+ agents managed across industry and research work, with human review, model routing and token cost control.",
                 "Ran **15+ executive and technical workshops** with 94% satisfaction, working with 10+ government agencies in 5+ countries.",
                 "Cut manual deployment work by **95%** with infrastructure as code, software bills of materials (SBOM) and zero-trust pipelines on Microsoft Azure.",
                 "Mentors engineers, sets delivery priorities, and reviews high-level, low-level, API and security designs.",
             ])]),
    dict(id="auburn", short="Auburn University", short_role="Research Fellow", years="2024 to now", **{"from": 2024.62, "to": None},
         org="Auburn University, USA", roles=["Presidential Graduate Research Fellow and Woltosz Fellow, PhD research in AI safety", "Lead Avatar Technology Developer, AI@AU (Apr 2026 to present)", "AI Security Researcher, AU-CAICE, internship (Sep 2026 to present)"],
         dates="Aug 2024 to present", place="Auburn, Alabama, USA",
         scope="Doctoral research in AI safety and AI agent safety, with teaching, avatar technology and AI security work.",
         work=[
             ("AI safety and security", [
                 "Studies how to keep AI applications and AI agents within safe limits, and how to test that they stay there.",
                 "Leads the design of a **secure orchestrator for AI agents** at AU-CAICE.",
                 "Works on AI attack and defense with about 20 security experts from universities and industry.",
             ]),
             ("Avatar and voice technology", [
                 "Co-developed **[AUBRIA](https://aubria.ai/)**, Auburn's AI presenter, with conversational AI, voice synthesis and real-time lip sync.",
                 "Co-presented the opening keynote at **NCURA's Fifth AI Symposium**, New York, 2026, with AUBRIA.",
                 "Built the [Alabama AI](https://alabama-ai.org/) and [Alabama SI](https://alabama-si.org/) consortium websites.",
             ]),
             ("Software systems research", [
                 "Built **CodeCite**, a citation-grounded RAG system with a code graph, evaluated across 6 language models.",
                 "Analyzed **157,926 dependencies across 209 Kubernetes operators**, and 500 projects in 10 package ecosystems.",
                 "Co-authored **GraphRAG-GRC**, a knowledge graph and RAG framework for cross-border compliance.",
             ]),
             ("Teaching", ["Teaches graduate Software Quality Assurance and mentors 65+ students each semester in testing, reliability and language model applications."])]),
    dict(id="oracle", short="Oracle", short_role="Senior Solution & Cloud Architect", years="2022 to 2024", **{"from": 2022.2, "to": 2024.58},
         org="Oracle Bangladesh Limited", roles=["Senior Technology Solution & Cloud Architect"], dates="Mar 2022 to Jul 2024", place="Dhaka, Bangladesh",
         scope="Oracle Cloud Engineering for South Asia and ASEAN, with teams in Bangladesh, India, Singapore and the USA.",
         work=[
             ("National and global platforms", [
                 "Designed the full cloud architecture of a **national streaming platform for live cricket**, from workload and traffic analysis to go-live on Oracle Cloud and Kubernetes: 10M+ concurrent users and 99.99% availability by design.",
                 "Designed the move of **Bangladesh's National Portal** to Oracle Cloud and Autonomous Database, now live with 30,000+ government websites.",
                 "Led solution design for an **ERP and cloud migration** at one of the world's largest NGOs, working in 50+ countries. It is live.",
             ]),
             ("Working with executives", [
                 "Met with CEOs, CTOs and managing directors in telecom, banking, consumer goods and manufacturing, and turned business problems into cloud solution proposals.",
                 "Prepared workload analysis, capacity planning and cloud budgets, and led discovery, executive demos, architecture workshops, proof-of-concept work and RFP responses.",
             ]),
             ("Engineering", [
                 "Built solutions on Autonomous Database, Oracle Kubernetes and Oracle's AI and machine learning platforms, and guided developers in using them.",
                 "Raised GPU utilization from **51% to 82%**, and cut provisioning time from 4 hours to 12 minutes.",
                 "Found high-availability and security weaknesses in cloud services and worked with Oracle product teams on fixes.",
             ])]),
    dict(id="bkash", short="bKash", short_role="Principal System Analyst", years="2021 to 2022", **{"from": 2021.46, "to": 2022.2},
         org="bKash Limited", roles=["Principal System Analyst, Reliability Engineering"], dates="Jun 2021 to Mar 2022", place="Dhaka, Bangladesh",
         scope="Bangladesh's largest mobile financial services platform, with 70M+ users. Two team leads as direct reports, and an 8-member machine learning team.",
         work=[("", [
             "Shortened release cycles from **3 weeks to 5 days**.",
             "Led the **Log4j incident response** across payment infrastructure, reaching 99.8% patch coverage in 72 hours.",
             "Led the machine learning team that built fraud detection models with a 92% detection rate, and the automated retraining pipelines behind them.",
             "Designed PCI-DSS architecture on AWS for card payment services, and an event-driven system for 2.8 million events per hour.",
             "Coordinated teams moving the Merchant App from Microsoft Azure to on-premises Kubernetes.",
             "Raised customer lifetime value by 18% with predictive analytics and A/B-tested campaigns.",
         ])]),
    dict(id="hww", short="Harris Web Works", short_role="Lead DevOps Engineer", years="2019 to 2021", **{"from": 2019.6, "to": 2021.4},
         org="Harris Web Works (HWW Digital Services)", roles=["Lead DevOps Engineer"], dates="Aug 2019 to May 2021", place="USA, remote",
         scope="US e-commerce agency. Five direct reports, with teams in the USA, Bangladesh and China and 97% on-time delivery.",
         work=[("", [
             "Cut deployment time from **2 hours to 15 minutes**, infrastructure cost by 25% and production incidents by 71%.",
             "Built multi-region Kubernetes on AWS with **99.99% uptime**, using GitOps, Terraform, canary releases and CI/CD.",
             "Scaled Magento e-commerce to 10M+ products and improved page-load time by 79%.",
             "Automated GDPR data privacy checks and passed all 12 audit reviews.",
             "Cut a 13-stage pipeline from 8 hours to 45 minutes.",
             "Designed a knowledge management system for 5,000+ users.",
         ])]),
    dict(id="baiust", short="BAIUST", short_role="Assistant Professor", years="2015 to 2020", **{"from": 2015.1, "to": 2020.2},
         org="Bangladesh Army International University of Science and Technology", roles=["Assistant Professor, Computer Science and Engineering", "Head of Department; founder and director of the ICT Cell"], dates="Feb 2015 to Mar 2020", place="Bangladesh",
         scope="Led a department of 20 teachers and an ICT team of 5 engineers.",
         work=[("", [
             "Led departmental strategy, faculty hiring, curriculum modernization and accreditation.",
             "Built **16 partnerships** with software companies for industrial training, internships and joint projects.",
             "Taught Software Engineering, Machine Learning and Cybersecurity to **500+ students**, with an average evaluation of 4.7 out of 5.",
             "Developed curricula adopted by 2 partner institutions.",
             "Founded the ICT Cell and led its engineers in building the ERP, student management and examination systems.",
         ])]),
    dict(id="mist", short="MIST", short_role="Lecturer", years="2014 to 2015", **{"from": 2014.0, "to": 2015.08},
         org="Military Institute of Science and Technology", roles=["Lecturer, Computer Science and Engineering"], dates="Jan 2014 to Jan 2015", place="Dhaka, Bangladesh",
         scope="Taught 120+ students.",
         work=[("", ["Taught algorithms, compiler design, operating systems and computer networks.", "Worked on the design of the MSc curriculum in Computer Science and Engineering."])]),
    dict(id="htrc", short="HTRC", short_role="Software Engineer", years="2011 to 2014", **{"from": 2011.2, "to": 2014.05},
         org="HTRC", roles=["Software Engineer, Financial Machine Learning"], dates="Mar 2011 to Jan 2014", place="Bangladesh and UK, remote",
         scope="Machine learning software for financial data.",
         work=[("", ["Developed financial data analysis and prediction models with clustering, nearest-neighbor and regression methods.", "Built Java services and REST APIs for the models."])]),
]

THEMES = [
    ("AI safety and AI agent safety", "Doctoral research at Auburn University on keeping AI applications and agents within safe limits, and testing them against attack."),
    ("Grounded AI", "Systems that answer from evidence and show where each answer comes from, using hybrid retrieval and knowledge graphs."),
    ("Software supply chains", "How deep dependencies grow, how risk moves through them, and what Kubernetes operators bring with them."),
    ("Distributed systems", "Hidden risk in highly optimized systems, and the design of event-driven platforms."),
    ("Federated and medical AI", "Learning across institutions without moving their data, and models for microscopy, dermatology and genomics."),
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
        dict(title="Detecting and Preventing Latent Risk Accumulation in High-Performance Software Systems", url=AX + "2510.03712", authors="Jahidul Arafat, Kh. M. Moniruzzaman, Shamim Hossain, Fariha Tasmin", venue="arXiv:2510.03712, October 2025", top=1,
             note="Shows how optimizations such as very effective caches can hide fragility, and proposes tools to find that risk early."),
        dict(title="Next-Generation Event-Driven Architectures: Performance, Scalability, and Intelligent Orchestration Across Messaging Frameworks", url=AX + "2510.04404", authors="Jahidul Arafat, Fariha Tasmin, Sanjaya Poudel", venue="arXiv:2510.04404, October 2025",
             note="Compares messaging frameworks, including Kafka, RabbitMQ, Pulsar and NATS JetStream."),
    ]),
    ("Federated learning, medical AI and genomics", [
        dict(title="Disease Burden over Skin Tone: Decomposing the Dermatology-AI Generalization Gap", url=AX + "2609.02111", authors="Nirajan Kunwor, Sanjaya Poudel, Quoc-Huy Trinh, Jahidul Arafat, Sunil Kumar Gaire", venue="arXiv:2609.02111, September 2026",
             note="Finds that changes in disease type explain more of the performance gap than skin tone does."),
        dict(title="Semantic-Constrained Federated Aggregation: Convergence Theory and Privacy-Utility Bounds for Knowledge-Enhanced Distributed Learning", url=AX + "2512.15759", authors="Jahidul Arafat", venue="arXiv:2512.15759, December 2025",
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
    ("Opening keynote, co-presenter, 2026", "\"Beyond the Algorithm: Leading the Human Future of AI in Research Administration\", with the AI presenter AUBRIA and Bhuvaneshwari Bodakuntla, at [NCURA's Fifth AI Symposium](https://www.ncura.edu/Education/FifthAISymposium.aspx), New York."),
    ("Program committee, 2025", "Short Papers and Emerging Results track, [EASE 2025](https://conf.researchr.org/profile/ease-2025/jahidularafat), the International Conference on Evaluation and Assessment in Software Engineering."),
    ("Workshops", "15+ executive and technical workshops for governments and industry, on digital services, digital identity, cloud and AI."),
]

ARCH = [
    dict(id="streaming", title="Live streaming for a national audience",
         sum="A cloud platform for live sport, where most viewers arrive within minutes of each other.",
         layers=[
             ("Viewers", [("Mobile apps", ""), ("Web", ""), ("Connected TV", "")]),
             ("Edge", [("Content delivery network", "serves most video requests"), ("Protection", "web firewall and rate limits")], "video and API requests"),
             ("Entry", [("Load balancer", "spreads traffic"), ("API gateway", "routing and access checks")], "only requests the edge cannot serve"),
             ("Services on Kubernetes", [("Playback", "sessions and entitlement"), ("Catalogue", "matches and schedules"), ("Accounts", "sign-in and profile"), ("Autoscaling", "pods grow with demand")], "checked requests"),
             ("Data", [("Cache", "short expiry, planned eviction"), ("Database cluster", "highly available"), ("Event stream", "live viewing analytics")], "reads go to the cache first"),
         ],
         problem="A big match brings a sudden peak, and a failure during play cannot be repaired later. Capacity has to be ready before the audience arrives.",
         decisions=["Start from workload and traffic analysis, and size for the peak.", "Let the edge serve video, so the core only handles sign-in, playback rights and catalogue.", "Run services on Kubernetes with automatic scaling.", "Keep analytics on its own event stream, away from playback."],
         result="Designed at Oracle, from analysis to go-live, with streaming providers in Singapore. Design capacity: 10M+ concurrent users and 99.99% availability."),
    dict(id="codecite", title="AI answers that cite the source",
         sum="CodeCite, a system for asking questions about a codebase and checking every answer against the code.",
         layers=[
             ("Question", [("Developer question", "about one or more repositories")]),
             ("Search", [("Keyword search", "BM25"), ("Meaning search", "BGE embeddings")], "both searches run on the same question"),
             ("Expand and rank", [("Code graph", "follows imports in Neo4j"), ("Reranking", "cross-encoder scores"), ("Context packing", "diverse, within budget")], "candidate code"),
             ("Answer", [("Language model", "answers from the given code only")], "selected code with line numbers"),
             ("Check", [("Citation check", "each citation must match real lines")], "draft answer with citations"),
         ],
         problem="Language models can give confident answers about code and point to files or lines that do not exist.",
         decisions=["Combine keyword and meaning search, because each misses what the other finds.", "Use the import graph to bring in related files that search alone would not return.", "Check citations by program, outside the model."],
         result="Sole author of the paper and system. 92% citation accuracy over 180 queries on 30 Python repositories, tested with 6 language models. [Paper](https://arxiv.org/abs/2512.12117) and [code](https://github.com/jahidul-arafat/codecite)."),
    dict(id="agents", title="A team of AI agents with fixed ways of working",
         sum="A multi-agent system in which the way agents cooperate is chosen, named and logged.",
         layers=[
             ("Request", [("User interface", "web or API")]),
             ("Coordination", [("Agent manager", "creates agents and assigns work"), ("Pattern choice", "picks how agents cooperate")], "task"),
             ("Five patterns", [("Sequential", "one after another"), ("Parallel", "at the same time"), ("Hierarchical", "a lead agent delegates"), ("Consensus", "agents must agree"), ("Specialist review", "an expert checks")], "plan"),
             ("Knowledge", [("Vector search", "documents"), ("SQL databases", "PostgreSQL and MySQL"), ("Cache", "Redis, several levels")], "questions for data"),
             ("Reply", [("Validation", "check before the user sees it"), ("Metrics", "speed and use")], "combined answer"),
         ],
         problem="Agents that talk freely are hard to predict, test and pay for. Different tasks also need different kinds of cooperation.",
         decisions=["Offer five fixed patterns in place of open conversation.", "Give agents one shared way to reach documents and databases.", "Validate the combined answer before it reaches the user."],
         result="Personal project, designed and built hands-on. [Code](https://gitlab.com/jza0145/autogen_multiagent_hybrid_datasource)."),
    dict(id="payments", title="Card payments inside a small security boundary",
         sum="A cloud pattern for payment services that must meet the PCI-DSS card security standard.",
         layers=[
             ("Outside", [("Customer app", ""), ("Card networks", "Visa, Mastercard, American Express")]),
             ("Public zone", [("Web firewall", "filters traffic"), ("Load balancer", "encrypted connections only")], "encrypted traffic"),
             ("Application zone", [("Payment service", "validates in several steps"), ("Wallet connector", "moves the balance")], "accepted requests"),
             ("Card data zone", [("Card processing", "smallest possible service"), ("Encrypted store", "keys kept separately")], "only the calls that need card data"),
             ("Evidence", [("Access log", "who touched what"), ("Monitoring", "alerts and review")], "records from every zone"),
         ],
         problem="Any system that touches card data falls under strict rules. If the boundary is loose, the whole platform has to meet them.",
         decisions=["Separate card data into its own zone, reached by very few services.", "Validate each transaction in several steps before money moves.", "Collect access records from all zones, so an audit has its evidence."],
         result="Designed PCI-DSS architecture on AWS for card payment services while at bKash. Shown here as a general pattern."),
    dict(id="kubernetes", title="Multi-region Kubernetes for online stores",
         sum="A release and hosting design for large e-commerce sites with customers in several regions.",
         layers=[
             ("Change", [("Git", "code and settings"), ("CI pipeline", "build, test, compliance checks"), ("Image registry", "approved builds")]),
             ("Release", [("GitOps controller", "clusters follow Git"), ("Canary release", "a small share of users first")], "approved version"),
             ("Region A and region B", [("Kubernetes cluster", "same setup from Terraform"), ("Service mesh", "traffic control between services"), ("Store application", "Magento")], "same version in both regions"),
             ("Data", [("Cache", "Redis with automatic failover"), ("Database", "copies in each region")], "reads and writes"),
         ],
         problem="Releases took hours and carried risk, and stores in several regions had to stay online while they changed.",
         decisions=["Keep every setting in Git, so each environment can be rebuilt.", "Release to a small share of traffic first.", "Build regions from the same code, so either one can take over.", "Run privacy and compliance checks in the pipeline."],
         result="Led at Harris Web Works. Deployment time fell from 2 hours to 15 minutes, production incidents by 71% and infrastructure cost by 25%, with 99.99% uptime."),
]

TEMPLATES = [
    ("Managed pipelines", "Amazon SageMaker"), ("Kubernetes", "Amazon EKS"), ("Batch high-performance computing", "AWS Batch"), ("Large data processing", "Amazon EMR with Spark"),
    ("Serverless containers", "AWS Fargate"), ("Research clusters", "AWS ParallelCluster"), ("Hybrid and multi-cloud", "several providers and on-premises"), ("Edge federated learning", "training close to the data"),
]

REPOS = [
    ("AI and knowledge systems", [
        ("CodeCite", "Ask questions about a codebase and get answers with checked citations. Python, FAISS, Neo4j.", [("Code", GH + "codecite"), ("Paper", AX + "2512.12117")]),
        ("GraphRAG-GRC", "Knowledge graph and retrieval for comparing data protection rules across countries. Python, Neo4j.", [("Code", GH + "GraphRAG-GRC")]),
        ("Multi-agent RAG", "Agents that cooperate in five patterns over documents and SQL databases.", [("Code", "https://gitlab.com/jza0145/autogen_multiagent_hybrid_datasource")]),
        ("Enhanced DCGAN", "Image generation framework for MNIST and CIFAR-10, with an installable test package. PyTorch.", [("Code", GH + "gan-mnist-cifar")]),
        ("AWS GenAI architecture visualizer", "Interactive view of how language models are trained on AWS, with cost and GPU use.", [("Code", GH + "aws_genai_architecture"), ("Live templates", LIVE + "genai_model_training_architecture/")]),
    ]),
    ("Security and software supply chain", [
        ("OperatorHub scraper and dependency analyzer", "Command-line tool that collects Kubernetes operators and analyzes their dependencies.", [("Code", GH + "cncf-k8s-operatorhub-scrapper"), ("Sample output", LIVE + "sample_dep_resolver_output_only/")]),
        ("JALPA", "Python toolkit for log forensics, to find the main threat actor in server logs.", [("Code", GH + "JALPA-log-forensics-Python-Toolkit")]),
        ("Log4j vulnerability simulation", "A safe lab that shows how the Log4Shell flaw works and how to fix it.", [("Code", GH + "log4j-vulnerability-simulation")]),
        ("Java dependency parser", "Reads Java source code and maps the dependencies between classes. TypeScript and Java.", [("Code", GH + "java-ast-dependency-parser-research")]),
    ]),
    ("Learning tools and engineering", [
        ("Bellman-Ford visualization", "Step through the shortest path algorithm on a graph.", [("Open", LIVE + "bellman-ford-visualization/"), ("Code", GH + "bellman-ford-visualization")]),
        ("Prim's algorithm visualization", "Watch a minimum spanning tree grow step by step.", [("Open", LIVE + "prims_mst_visualization/"), ("Code", GH + "prims_mst_visualization")]),
        ("AUbatch", "A CPU job scheduler in the browser with first-come, shortest-job and priority policies, and a benchmark.", [("Open", LIVE + "aubatch/"), ("Code", GH + "aubatch")]),
        ("Kafka and ksqlDB", "Worked examples of stream processing in Java.", [("Code", GH + "mastering-kafka-ksqldb")]),
    ]),
]

EDUCATION = [
    ("PhD, Computer Science and Software Engineering", "Auburn University, USA. In progress since 2024, expected December 2027. Research in AI safety. CGPA 3.94 out of 4.00."),
    ("Presidential Graduate Research Fellowship", "Auburn University, USA, since 2024."),
    ("Woltosz Fellowship", "Four-year fellowship, Auburn University, USA, since 2024."),
    ("MSc, Information System Security", "Bangladesh University of Professionals, 2024."),
    ("MSc (TE), Computer Science and IT", "Islamic University of Technology, 2011."),
    ("BSc, Computer Science and Engineering", "University of Dhaka, 2008."),
]

SKILLS = [
    ("Agentic AI", "Multi-agent orchestration, context engineering, Model Context Protocol, AI coding agents, human review"),
    ("Language models", "RAG and GraphRAG, evaluation, guardrails, observability, fine-tuning, serving open-weight models with vLLM"),
    ("AI security", "Red teaming, prompt injection and jailbreak testing, secure agent design, testing aligned with NIST AI RMF (Measure)"),
    ("Avatar and voice", "Conversational AI, voice synthesis, real-time lip sync"),
    ("Cloud platforms", "AWS, Microsoft Azure, Oracle Cloud, Kubernetes, Terraform, GitOps, CI/CD, GPU and token cost"),
    ("Fintech and data privacy", "Event-driven payments, PCI-DSS, GDPR"),
    ("Digital government", "National registries, interoperability, digital identity, eSignature, consent-based data reuse"),
    ("Supply chain and forensics", "SBOM, reachability analysis, zero trust, log forensics, incident response"),
    ("Programming", "Python, Java, TypeScript, Node.js, React, Go, Rust"),
    ("Leadership", "Hiring, mentoring, design review, delivery planning, capacity planning, executive workshops"),
    ("Languages", "English (professional), Bangla (native)"),
]

TEACHING = [
    ("Auburn University, USA", "Graduate Software Quality Assurance; mentors 65+ students each semester."),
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
