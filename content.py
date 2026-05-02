ROADMAP = [
    {
        "id": "mindset",
        "stage": "Beginner",
        "weeks": "Week 1",
        "title": "What Data Engineers Actually Do",
        "summary": "Understand the job, core tooling, and how data moves from source systems to analytics and applications.",
        "skills": [
            "Data lifecycle: ingest, store, transform, serve",
            "Difference between analyst, analytics engineer, and data engineer",
            "Batch vs streaming thinking",
            "How portfolios help entry-level hiring",
        ],
        "deliverables": [
            "Write your own definition of a data pipeline",
            "Sketch one pipeline from raw CSV to dashboard-ready table",
        ],
        "resources": [
            {
                "label": "Video: Data Engineering Course for Beginners",
                "url": "https://www.youtube.com/watch?v=PHsC_t0j1dU",
                "kind": "video",
            },
            {
                "label": "Guide: Beginner Data Engineer Roadmap",
                "url": "https://dataskew.io/roadmaps/beginner-data-engineer/",
                "kind": "guide",
            },
            {
                "label": "Reference: Python Data Engineering Directory",
                "url": "https://pythondataengineering.net/",
                "kind": "reference",
            },
        ],
        "practice": [
            {
                "label": "Practice: Outline a sample ETL pipeline for a movie dataset",
                "url": "https://www.kaggle.com/datasets",
            }
        ],
    },
    {
        "id": "python",
        "stage": "Beginner",
        "weeks": "Weeks 2-3",
        "title": "Python for Data Engineering",
        "summary": "Learn just enough Python to write ETL scripts, parse files, call APIs, and automate data jobs.",
        "skills": [
            "Variables, functions, loops, and file handling",
            "Working with CSV, JSON, and APIs",
            "Using virtual environments and packages",
            "Writing clean scripts with error handling",
        ],
        "deliverables": [
            "Build a Python script that reads a CSV and writes a cleaned version",
            "Pull sample JSON data from a public API and save it locally",
        ],
        "resources": [
            {
                "label": "Video: Python for Beginners",
                "url": "https://www.youtube.com/watch?v=eWRfhZUzrAc",
                "kind": "video",
            },
            {
                "label": "Docs: Python Tutorial",
                "url": "https://docs.python.org/3/tutorial/",
                "kind": "docs",
            },
            {
                "label": "Practice: Exercism Python Track",
                "url": "https://exercism.org/tracks/python",
                "kind": "practice",
            },
        ],
        "practice": [
            {
                "label": "Practice: Kaggle Python micro-course",
                "url": "https://www.kaggle.com/learn/python",
            }
        ],
    },
    {
        "id": "sql",
        "stage": "Beginner",
        "weeks": "Weeks 4-5",
        "title": "SQL, Relational Thinking, and PostgreSQL",
        "summary": "SQL is the #1 hiring skill for entry-level data engineers. Make it a strength early.",
        "skills": [
            "SELECT, JOIN, GROUP BY, CTEs, window functions",
            "Keys, normalization, and star schemas",
            "PostgreSQL basics and query debugging",
            "Writing queries people can read later",
        ],
        "deliverables": [
            "Solve at least 40 beginner-to-intermediate SQL exercises",
            "Model a simple sales schema and query insights from it",
        ],
        "resources": [
            {
                "label": "Video: SQL Tutorial for Beginners",
                "url": "https://www.youtube.com/watch?v=HXV3zeQKqGY",
                "kind": "video",
            },
            {
                "label": "Docs: PostgreSQL Tutorial",
                "url": "https://www.postgresql.org/docs/current/tutorial.html",
                "kind": "docs",
            },
            {
                "label": "Practice: SQLBolt",
                "url": "https://sqlbolt.com/",
                "kind": "practice",
            },
            {
                "label": "Practice: pgExercises",
                "url": "https://pgexercises.com/",
                "kind": "practice",
            },
        ],
        "practice": [
            {
                "label": "Practice: HackerRank SQL",
                "url": "https://www.hackerrank.com/domains/sql",
            }
        ],
    },
    {
        "id": "linux_git",
        "stage": "Beginner",
        "weeks": "Week 6",
        "title": "Linux, Shell, and Git/GitHub",
        "summary": "You do not need deep DevOps, but you do need terminal confidence and version control discipline.",
        "skills": [
            "CLI navigation, pipes, environment variables, and file permissions",
            "Git branching, commits, pull requests, and README writing",
            "Structuring a repo so a recruiter can run it",
        ],
        "deliverables": [
            "Use Git for every learning project",
            "Create one polished GitHub repo with setup instructions",
        ],
        "resources": [
            {
                "label": "Video: Learn Git Full Course",
                "url": "https://www.classcentral.com/course/freecodecamp-learn-git-full-course-for-beginners-291483",
                "kind": "video",
            },
            {
                "label": "Guide: Pro Git Book",
                "url": "https://git-scm.com/book/en/v2",
                "kind": "guide",
            },
            {
                "label": "Practice: Linux Journey",
                "url": "https://linuxjourney.com/",
                "kind": "practice",
            },
        ],
        "practice": [
            {
                "label": "Practice: Git branching exercises",
                "url": "https://learngitbranching.js.org/",
            }
        ],
    },
    {
        "id": "modeling",
        "stage": "Intermediate",
        "weeks": "Weeks 7-8",
        "title": "Data Modeling and Warehousing Basics",
        "summary": "Move from writing queries to designing data that other people can trust and use.",
        "skills": [
            "Fact and dimension tables",
            "Grain, surrogate keys, and slowly changing dimensions",
            "OLTP vs OLAP systems",
            "Designing clean bronze, silver, gold style layers",
        ],
        "deliverables": [
            "Design a star schema for ecommerce orders",
            "Document source-to-target mapping for one pipeline",
        ],
        "resources": [
            {
                "label": "Guide: Data Modeling Concepts in dbt",
                "url": "https://docs.getdbt.com/docs/build/models",
                "kind": "docs",
            },
            {
                "label": "Reference: Kimball Group Articles",
                "url": "https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/",
                "kind": "reference",
            },
            {
                "label": "Practice: Kaggle open datasets",
                "url": "https://www.kaggle.com/datasets",
                "kind": "practice",
            },
        ],
        "practice": [
            {
                "label": "Practice: Turn a normalized source into a star schema",
                "url": "https://www.kaggle.com/datasets",
            }
        ],
    },
    {
        "id": "docker",
        "stage": "Intermediate",
        "weeks": "Week 9",
        "title": "Docker and Reproducible Local Environments",
        "summary": "Entry-level engineers stand out when their projects run the same way on another machine.",
        "skills": [
            "Images, containers, volumes, ports, and Compose",
            "Containerizing a Python ETL job",
            "Running PostgreSQL and local services consistently",
        ],
        "deliverables": [
            "Dockerize one ETL project",
            "Create a `docker-compose.yml` with app plus PostgreSQL",
        ],
        "resources": [
            {
                "label": "Video: Docker Tutorial for Beginners",
                "url": "https://www.youtube.com/watch?v=fqMOX6JJhGo",
                "kind": "video",
            },
            {
                "label": "Docs: Docker Get Started",
                "url": "https://docs.docker.com/get-started/",
                "kind": "docs",
            },
            {
                "label": "Practice: Docker Workshop",
                "url": "https://docs.docker.com/get-started/workshop/",
                "kind": "practice",
            },
        ],
        "practice": [
            {
                "label": "Practice: Containerize a Python CSV cleaner",
                "url": "https://docs.docker.com/get-started/workshop/",
            }
        ],
    },
    {
        "id": "dbt",
        "stage": "Intermediate",
        "weeks": "Weeks 10-11",
        "title": "Transformations with dbt",
        "summary": "dbt is one of the clearest ways to show modern analytics engineering and transformation skills.",
        "skills": [
            "Models, refs, sources, tests, docs, and lineage",
            "Staging versus marts organization",
            "Data testing and documentation habits",
        ],
        "deliverables": [
            "Build a small dbt project with staging and mart layers",
            "Add tests for nulls, uniqueness, and relationships",
        ],
        "resources": [
            {
                "label": "Course: dbt Fundamentals",
                "url": "https://learn.getdbt.com/courses/dbt-fundamentals",
                "kind": "course",
            },
            {
                "label": "Docs: dbt Introduction",
                "url": "https://docs.getdbt.com/docs/introduction",
                "kind": "docs",
            },
            {
                "label": "Guide: Build dbt Models",
                "url": "https://docs.getdbt.com/docs/build/models",
                "kind": "guide",
            },
        ],
        "practice": [
            {
                "label": "Practice: dbt on a local warehouse project",
                "url": "https://docs.getdbt.com/guides",
            }
        ],
    },
    {
        "id": "airflow",
        "stage": "Intermediate",
        "weeks": "Weeks 12-13",
        "title": "Workflow Orchestration with Airflow",
        "summary": "Airflow shows that you can schedule and structure jobs like a real data platform team.",
        "skills": [
            "DAG structure, tasks, dependencies, retries, and scheduling",
            "TaskFlow API basics",
            "Local Airflow with Docker",
            "Making pipelines observable and debuggable",
        ],
        "deliverables": [
            "Create one DAG that ingests, transforms, and loads data",
            "Add retry and logging behavior",
        ],
        "resources": [
            {
                "label": "Video: Airflow with Spark Full Course",
                "url": "https://www.classcentral.com/course/youtube-apache-airflow-with-spark-pyspark-java-scala-for-data-engineers-full-course-337249",
                "kind": "video",
            },
            {
                "label": "Docs: Apache Airflow",
                "url": "https://airflow.apache.org/docs/",
                "kind": "docs",
            },
            {
                "label": "Guide: Airflow Quick Start",
                "url": "https://airflow.apache.org/docs/apache-airflow/stable/start.html",
                "kind": "guide",
            },
        ],
        "practice": [
            {
                "label": "Practice: Build a DAG that runs daily on sample CSV data",
                "url": "https://airflow.apache.org/docs/apache-airflow/stable/tutorial/index.html",
            }
        ],
    },
    {
        "id": "spark",
        "stage": "Intermediate",
        "weeks": "Weeks 14-15",
        "title": "Big Data Processing with Spark",
        "summary": "You do not need to master every Spark optimization for entry level, but you should know how distributed processing works.",
        "skills": [
            "DataFrames, transformations, actions, and partitions",
            "PySpark batch pipelines",
            "Reading and writing parquet",
            "When Spark is overkill versus necessary",
        ],
        "deliverables": [
            "Build one PySpark pipeline on a medium-size dataset",
            "Explain lazy evaluation in your own words",
        ],
        "resources": [
            {
                "label": "Video: Spark, Hadoop, Kafka Project",
                "url": "https://www.classcentral.com/course/youtube-apache-spark-hadoop-project-with-kafka-and-python-end-to-end-development-code-walk-through-54931",
                "kind": "video",
            },
            {
                "label": "Docs: Spark Quick Start",
                "url": "https://spark.apache.org/docs/latest/quick-start.html",
                "kind": "docs",
            },
            {
                "label": "Docs: PySpark Overview",
                "url": "https://spark.apache.org/docs/latest/api/python/index.html",
                "kind": "docs",
            },
        ],
        "practice": [
            {
                "label": "Practice: Run transformations on open NYC taxi-style data",
                "url": "https://www.kaggle.com/datasets",
            }
        ],
    },
    {
        "id": "kafka",
        "stage": "Intermediate",
        "weeks": "Weeks 16-17",
        "title": "Streaming Fundamentals with Kafka",
        "summary": "Streaming is an advantage skill. Even basic familiarity helps your resume stand out.",
        "skills": [
            "Topics, partitions, producers, consumers, offsets",
            "Why ordering and idempotency matter",
            "Simple event-driven pipeline design",
        ],
        "deliverables": [
            "Create a producer and consumer demo",
            "Document how streaming differs from batch for one use case",
        ],
        "resources": [
            {
                "label": "Docs: Kafka Quickstart",
                "url": "https://kafka.apache.org/quickstart",
                "kind": "docs",
            },
            {
                "label": "Video: Data Engineering Course sections on Kafka",
                "url": "https://www.youtube.com/watch?v=PHsC_t0j1dU",
                "kind": "video",
            },
            {
                "label": "Guide: Kafka Intro Documentation",
                "url": "https://kafka.apache.org/documentation/",
                "kind": "guide",
            },
        ],
        "practice": [
            {
                "label": "Practice: Build a toy event pipeline with local Docker",
                "url": "https://kafka.apache.org/quickstart",
            }
        ],
    },
    {
        "id": "quality_cloud",
        "stage": "Professional",
        "weeks": "Weeks 18-20",
        "title": "Data Quality, Cloud Fundamentals, and Production Habits",
        "summary": "This is the bridge from intermediate builder to professional-minded engineer.",
        "skills": [
            "Schema checks, null checks, freshness, and contracts",
            "Logs, retries, alerting, and basic SLAs",
            "Warehouse and lakehouse patterns",
            "Cloud service mapping: storage, compute, orchestration, messaging",
        ],
        "deliverables": [
            "Add tests and logging to two earlier projects",
            "Map your local stack to AWS, GCP, or Azure equivalents",
        ],
        "resources": [
            {
                "label": "Docs: Great Expectations",
                "url": "https://docs.greatexpectations.io/docs/",
                "kind": "docs",
            },
            {
                "label": "Docs: Delta Lake",
                "url": "https://docs.delta.io/latest/index.html",
                "kind": "docs",
            },
            {
                "label": "AWS Data Engineering Learning Plan",
                "url": "https://skillbuilder.aws/learning-plan/1691/data-engineer-learning-plan",
                "kind": "guide",
            },
            {
                "label": "Google Cloud Architecture Center",
                "url": "https://cloud.google.com/architecture",
                "kind": "reference",
            },
        ],
        "practice": [
            {
                "label": "Practice: Add data validation checks to a dbt or Python pipeline",
                "url": "https://docs.greatexpectations.io/docs/",
            }
        ],
    },
]

PROJECTS = [
    {
        "level": "Beginner",
        "title": "CSV to PostgreSQL Mini Pipeline",
        "goal": "Read raw CSV files, clean them with Python, and load them into PostgreSQL.",
        "stack": "Python, pandas, PostgreSQL, SQL",
        "portfolio_value": "Shows Python + SQL + database loading skills clearly.",
    },
    {
        "level": "Beginner",
        "title": "Public API Ingestion Project",
        "goal": "Pull data from a free API, store raw JSON, flatten it, and create analysis tables.",
        "stack": "Python, requests, JSON, PostgreSQL",
        "portfolio_value": "Demonstrates real ingestion and transformation flow.",
    },
    {
        "level": "Intermediate",
        "title": "Dockerized Warehouse Project",
        "goal": "Run a local PostgreSQL warehouse with Docker and execute reproducible ETL scripts.",
        "stack": "Docker, PostgreSQL, Python, Git",
        "portfolio_value": "Recruiters can run your project quickly from the README.",
    },
    {
        "level": "Intermediate",
        "title": "dbt Analytics Project",
        "goal": "Model raw ecommerce or sales data into staging, intermediate, and mart layers with tests.",
        "stack": "dbt, SQL, PostgreSQL or DuckDB",
        "portfolio_value": "Highlights modern transformation and data quality skills.",
    },
    {
        "level": "Intermediate",
        "title": "Airflow Orchestrated ETL",
        "goal": "Build a DAG that ingests, transforms, and loads data daily with retries and logs.",
        "stack": "Airflow, Python, PostgreSQL, Docker",
        "portfolio_value": "Shows orchestration and production-style thinking.",
    },
    {
        "level": "Professional",
        "title": "Batch + Streaming Demo",
        "goal": "Combine a batch warehouse pipeline with a small Kafka producer-consumer workflow.",
        "stack": "Kafka, Python, Spark or PostgreSQL, Docker",
        "portfolio_value": "Signals that you understand both data movement styles.",
    },
]

ENTRY_LEVEL_SKILLS = [
    "Strong SQL: joins, CTEs, aggregations, window functions",
    "Python for file processing, APIs, and ETL scripts",
    "Relational databases and PostgreSQL basics",
    "Git and GitHub workflow",
    "Linux and command-line comfort",
    "ETL/ELT concepts and pipeline design",
    "Data modeling for analytics",
    "Docker basics",
    "At least one orchestration or transformation tool: Airflow or dbt",
    "Testing mindset, documentation, and portfolio communication",
]

JOB_PREP = [
    "Keep 2-3 polished GitHub projects instead of 10 unfinished ones.",
    "Write READMEs with architecture, setup, screenshots, and sample outputs.",
    "Be ready to explain one batch pipeline and one transformed warehouse model.",
    "Practice SQL every week even while learning Spark or Airflow.",
    "Use free datasets and show data quality checks, not just ingestion.",
    "For entry level, depth in SQL + Python + one orchestration stack beats shallow exposure to everything.",
]

WEEKLY_PLAN = [
    ("Weeks 1-3", "Mindset, Python, and simple scripting"),
    ("Weeks 4-6", "SQL, PostgreSQL, Linux, Git, GitHub"),
    ("Weeks 7-9", "Data modeling, warehouse basics, Docker"),
    ("Weeks 10-13", "dbt and Airflow"),
    ("Weeks 14-17", "Spark and Kafka foundations"),
    ("Weeks 18-20", "Quality, cloud mapping, portfolio polishing, interview prep"),
]

BEGINNER_PLAYBOOK = [
    {
        "title": "If you feel overwhelmed",
        "steps": [
            "Start with Python and SQL only for the first month.",
            "Ignore Spark and Kafka until you can write small ETL scripts confidently.",
            "Build one tiny project before chasing more courses.",
        ],
    },
    {
        "title": "How to study each topic",
        "steps": [
            "Watch one free video section for overview.",
            "Read the official docs for the same topic right after.",
            "Do at least one practice task before marking the topic done.",
        ],
    },
    {
        "title": "How to avoid tutorial trap",
        "steps": [
            "After every 2-3 hours of learning, build something small.",
            "Write notes in your own words instead of saving only bookmarks.",
            "Repeat one project with better tools as your skill grows.",
        ],
    },
]

GLOSSARY = [
    {
        "term": "ETL",
        "meaning": "Extract, Transform, Load. Data is transformed before it reaches the target system.",
    },
    {
        "term": "ELT",
        "meaning": "Extract, Load, Transform. Raw data lands first, then transformations happen inside the warehouse.",
    },
    {
        "term": "Data Warehouse",
        "meaning": "A system optimized for analytics queries, reporting, and historical analysis.",
    },
    {
        "term": "Data Lake",
        "meaning": "A large storage layer for raw and semi-structured data in many formats.",
    },
    {
        "term": "Orchestration",
        "meaning": "Coordinating when tasks run, in what order, and how failures are handled.",
    },
    {
        "term": "DAG",
        "meaning": "Directed acyclic graph. In Airflow, it represents a workflow and its dependencies.",
    },
    {
        "term": "Batch Processing",
        "meaning": "Data is processed on a schedule in chunks, like hourly or daily jobs.",
    },
    {
        "term": "Streaming",
        "meaning": "Data is processed continuously or near real time as events arrive.",
    },
    {
        "term": "Partition",
        "meaning": "A way to split data so systems can process and store it more efficiently.",
    },
    {
        "term": "Star Schema",
        "meaning": "A warehouse design with fact tables in the center and dimension tables around them.",
    },
]

QUIZZES = [
    {
        "topic": "Python Basics",
        "question": "Which Python skill is most useful first for data engineering?",
        "options": [
            "Writing ETL scripts that read files and APIs",
            "Building 3D games",
            "Advanced neural network research",
        ],
        "answer": "Writing ETL scripts that read files and APIs",
        "explanation": "Entry-level data engineers use Python mainly for automation, ingestion, cleaning, and pipeline scripts.",
    },
    {
        "topic": "SQL",
        "question": "Why is SQL a top priority for a beginner data engineer?",
        "options": [
            "Because most data engineering jobs depend on querying and transforming data",
            "Because SQL replaces Python entirely",
            "Because SQL is only useful for front-end work",
        ],
        "answer": "Because most data engineering jobs depend on querying and transforming data",
        "explanation": "SQL is central for analytics warehouses, transformations, data validation, and interviews.",
    },
    {
        "topic": "Airflow",
        "question": "What does Airflow mainly help with?",
        "options": [
            "Scheduling and managing workflow dependencies",
            "Designing slides",
            "Replacing databases",
        ],
        "answer": "Scheduling and managing workflow dependencies",
        "explanation": "Airflow is an orchestration tool that coordinates when pipeline tasks run and how they depend on each other.",
    },
    {
        "topic": "Spark",
        "question": "When is Spark usually useful?",
        "options": [
            "When data is large enough that distributed processing helps",
            "Only for CSS styling",
            "Only when SQL is unavailable",
        ],
        "answer": "When data is large enough that distributed processing helps",
        "explanation": "Spark shines when data volume or processing scale benefits from distributed computation.",
    },
]

INTERVIEW_PREP = [
    {
        "question": "What is the difference between ETL and ELT?",
        "answer": "ETL transforms data before loading it into the target system, while ELT loads raw data first and transforms it inside the warehouse or lakehouse.",
    },
    {
        "question": "Why is SQL so important in data engineering?",
        "answer": "SQL is used to query, validate, transform, aggregate, and model data in warehouses and relational systems, which makes it central to daily data engineering work.",
    },
    {
        "question": "What is a data pipeline?",
        "answer": "A data pipeline is a sequence of steps that moves data from one or more sources through ingestion, cleaning, transformation, storage, and delivery to a destination.",
    },
    {
        "question": "When would you use Airflow?",
        "answer": "Airflow is useful when you need scheduled workflows, task dependencies, retries, monitoring, and orchestration across multiple data tasks.",
    },
    {
        "question": "What is the difference between batch and streaming?",
        "answer": "Batch processes data in scheduled chunks such as hourly or daily runs, while streaming processes events continuously or near real time as they arrive.",
    },
    {
        "question": "What makes a good beginner data engineering portfolio project?",
        "answer": "A good project clearly shows ingestion, storage, transformation, documentation, and reproducibility. It should be simple enough to run, but complete enough to show engineering thinking.",
    },
]

PROJECT_CHECKLIST = [
    "Clear README with setup steps",
    "Architecture diagram or simple flow explanation",
    "Sample raw input and transformed output",
    "SQL or Python transformation logic",
    "At least one quality check or test",
    "Environment or dependency instructions",
    "What you learned and what you would improve next",
]

SKILL_MATRIX = [
    ("Python scripting", "Beginner", "Can read files, call APIs, and write small ETL scripts"),
    ("SQL querying", "Beginner", "Can join tables, aggregate, and use CTEs confidently"),
    ("PostgreSQL", "Beginner", "Can create tables, load data, and debug basic query issues"),
    ("Git/GitHub", "Beginner", "Can commit cleanly and publish a project with a README"),
    ("Data modeling", "Intermediate", "Can design a star schema and explain table grain"),
    ("Docker", "Intermediate", "Can run a project reproducibly with containers"),
    ("dbt or Airflow", "Intermediate", "Can build one transformation or orchestration project"),
    ("Spark or Kafka", "Growth", "Can explain the basics and build a small demo"),
    ("Testing and documentation", "Professional habit", "Can add checks, logs, and clear explanations"),
]

WEEKLY_TEMPLATES = {
    "light": [
        "Day 1: Learn from one video or doc section",
        "Day 2: Repeat concepts with notes",
        "Day 3: Practice SQL or Python",
        "Day 4: Build a mini task",
        "Day 5: Review mistakes and summarize learning",
    ],
    "balanced": [
        "Day 1: Learn core concept",
        "Day 2: Practice with exercises",
        "Day 3: Build a mini script or query set",
        "Day 4: Continue project work",
        "Day 5: Review docs and fix gaps",
        "Day 6: Portfolio or README improvement",
    ],
    "intense": [
        "Day 1: Learn topic deeply",
        "Day 2: Practice and quiz yourself",
        "Day 3: Build feature one of a project",
        "Day 4: Build feature two of a project",
        "Day 5: Add tests or validation",
        "Day 6: Review and refactor",
        "Day 7: Write summary and plan next week",
    ],
}

MOTIVATIONAL_QUOTES = [
    {"quote": "The best time to start was yesterday. The next best time is now.", "author": "Unknown"},
    {"quote": "Data is the new oil, but only if you know how to refine it.", "author": "Clive Humby"},
    {"quote": "Every expert was once a beginner.", "author": "Helen Hayes"},
    {"quote": "Success is the sum of small efforts, repeated day in and day out.", "author": "Robert Collier"},
    {"quote": "A journey of a thousand miles begins with a single step.", "author": "Lao Tzu"},
    {"quote": "Don't watch the clock; do what it does. Keep going.", "author": "Sam Levenson"},
    {"quote": "Consistency is more important than perfection.", "author": "Unknown"},
    {"quote": "You don't have to be great to start, but you have to start to be great.", "author": "Zig Ziglar"},
    {"quote": "Small daily improvements over time lead to stunning results.", "author": "Robin Sharma"},
    {"quote": "It does not matter how slowly you go as long as you do not stop.", "author": "Confucius"},
    {"quote": "Investment in learning always pays the best interest.", "author": "Benjamin Franklin"},
    {"quote": "The beautiful thing about learning is that nobody can take it away from you.", "author": "B.B. King"},
    {"quote": "Practice isn't the thing you do once you're good. It's the thing you do that makes you good.", "author": "Malcolm Gladwell"},
    {"quote": "First, solve the problem. Then, write the code.", "author": "John Johnson"},
    {"quote": "Learning never exhausts the mind.", "author": "Leonardo da Vinci"},
    {"quote": "Your future self will thank you for the hours you put in today.", "author": "Data Engineering Launchpad"},
    {"quote": "SQL today, architect tomorrow.", "author": "Data Engineering Launchpad"},
    {"quote": "Build. Break. Fix. Repeat. That's how engineers are made.", "author": "Data Engineering Launchpad"},
    {"quote": "One more query. One more commit. One step closer.", "author": "Data Engineering Launchpad"},
    {"quote": "A pipeline a day keeps unemployment away.", "author": "Data Engineering Launchpad"},
    {"quote": "The only impossible journey is the one you never begin.", "author": "Tony Robbins"},
    {"quote": "What we learn with pleasure we never forget.", "author": "Alfred Mercier"},
    {"quote": "Today a reader, tomorrow a leader.", "author": "Margaret Fuller"},
    {"quote": "The capacity to learn is a gift. The ability to learn is a skill. The willingness to learn is a choice.", "author": "Brian Herbert"},
    {"quote": "Knowledge is power, but applied knowledge is freedom.", "author": "Unknown"},
    {"quote": "The future belongs to those who learn more skills.", "author": "Alvin Toffler"},
    {"quote": "The only way to do great work is to love what you do.", "author": "Steve Jobs"},
    {"quote": "The more I practice, the luckier I get.", "author": "Gary Player"},
    {"quote": "If you can dream it, you can build the pipeline for it.", "author": "Data Engineering Launchpad"},
    {"quote": "Discipline is choosing between what you want now and what you want most.", "author": "Abraham Lincoln"},
]

DAILY_CHALLENGES = [
    {"id": "sql_3", "title": "Write 3 SQL Queries", "desc": "Write 3 SQL queries using JOINs, GROUP BY, or window functions.", "xp": 50, "icon": "📝"},
    {"id": "read_docs", "title": "Read Docs 15 Min", "desc": "Read official documentation for any tool for 15 minutes.", "xp": 30, "icon": "📖"},
    {"id": "python_script", "title": "Write a Python Script", "desc": "Write a small Python script that reads, transforms, or outputs data.", "xp": 50, "icon": "🐍"},
    {"id": "explain", "title": "Explain a Concept", "desc": "Explain one data engineering concept in your own words (3-5 sentences).", "xp": 30, "icon": "💡"},
    {"id": "git_commit", "title": "Make a Git Commit", "desc": "Make at least one meaningful commit to a learning project.", "xp": 40, "icon": "📦"},
    {"id": "solve_problem", "title": "Solve a Problem", "desc": "Complete one problem on SQLBolt, HackerRank, or Exercism.", "xp": 50, "icon": "🧩"},
    {"id": "watch_video", "title": "Watch a Tutorial", "desc": "Watch one section of a free tutorial and take 3 notes.", "xp": 30, "icon": "🎥"},
    {"id": "review", "title": "Review Yesterday", "desc": "Re-read your notes from the previous day and add one insight.", "xp": 20, "icon": "🔁"},
    {"id": "docker_run", "title": "Run in Docker", "desc": "Start a container, run a command, or build a Dockerfile.", "xp": 50, "icon": "🐳"},
    {"id": "schema", "title": "Design a Schema", "desc": "Sketch a fact table and two dimension tables for any scenario.", "xp": 40, "icon": "📐"},
    {"id": "debug", "title": "Debug an Error", "desc": "Find and fix one error in your code. Document what went wrong.", "xp": 40, "icon": "🔧"},
    {"id": "teach", "title": "Teach One Concept", "desc": "Explain a concept to someone or write it as if teaching.", "xp": 50, "icon": "🎓"},
    {"id": "dataset", "title": "Explore a Dataset", "desc": "Download a Kaggle dataset and write 5 observations about it.", "xp": 40, "icon": "🔍"},
    {"id": "pomodoro_2", "title": "2 Pomodoro Sessions", "desc": "Complete 2 focused 25-minute study sessions.", "xp": 60, "icon": "🍅"},
    {"id": "readme", "title": "Improve a README", "desc": "Add architecture, setup steps, or sample output to a README.", "xp": 30, "icon": "📄"},
    {"id": "flashcards", "title": "Create 10 Flashcards", "desc": "Write 10 question-answer flashcards for any topic this week.", "xp": 40, "icon": "🃏"},
    {"id": "cli_10", "title": "Practice 10 CLI Commands", "desc": "Run 10 different terminal commands and note what each does.", "xp": 30, "icon": "💻"},
    {"id": "interview_q", "title": "Practice Interview Answer", "desc": "Pick one interview question and write your answer in under 2 min.", "xp": 40, "icon": "🎤"},
    {"id": "community", "title": "Engage Community", "desc": "Post a question or answer on a data engineering forum.", "xp": 20, "icon": "🌐"},
    {"id": "refactor", "title": "Refactor Old Code", "desc": "Take earlier code and make it cleaner or more efficient.", "xp": 50, "icon": "✨"},
    {"id": "streak_protect", "title": "Streak Protector", "desc": "Complete any 3 other challenges today for bonus XP.", "xp": 75, "icon": "🛡️"},
]

LEVEL_THRESHOLDS = [
    {"level": 1, "xp": 0, "title": "Data Curious", "icon": "🌱", "color": "#a3e635"},
    {"level": 2, "xp": 200, "title": "Pipeline Padawan", "icon": "🔰", "color": "#4ade80"},
    {"level": 3, "xp": 500, "title": "Query Apprentice", "icon": "⚡", "color": "#34d399"},
    {"level": 4, "xp": 1000, "title": "Script Crafter", "icon": "🔥", "color": "#2dd4bf"},
    {"level": 5, "xp": 2000, "title": "Table Wrangler", "icon": "💎", "color": "#22d3ee"},
    {"level": 6, "xp": 3500, "title": "Pipeline Builder", "icon": "🚀", "color": "#38bdf8"},
    {"level": 7, "xp": 5500, "title": "Data Architect", "icon": "🏗️", "color": "#818cf8"},
    {"level": 8, "xp": 8000, "title": "Engineering Lead", "icon": "👑", "color": "#a78bfa"},
    {"level": 9, "xp": 12000, "title": "Platform Master", "icon": "🌟", "color": "#c084fc"},
    {"level": 10, "xp": 18000, "title": "Data Legend", "icon": "🏆", "color": "#f472b6"},
]

