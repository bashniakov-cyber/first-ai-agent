import os
import datetime
from dotenv import load_dotenv
from google.adk.agents import Agent, SequentialAgent

# ── env/config ───────────────────────────────────────────────────────────────
load_dotenv()
MODEL = os.getenv("MODEL", "ollama/qwen2.5:14b")

# ── Step 1: outline ─────────────────────────────────────────────────
blog_planner = Agent(
    name="BlogPlanner",
    model=MODEL,
    description="Creates a practical outline in Markdown.",
    instruction="""
    You are a technical content strategist. 
    Create a detailed Markdown outline for the given user topic.
    """,
    output_key="blog_outline",
)

# ── Step 2: blog ────────────────────────────────────────────────
blog_writer = Agent(
    name="BlogWriter",
    model=MODEL,
    description="Writes a blog post from outline.",
    instruction="""
    Write a complete Markdown blog post based on the outline stored in state under 'blog_outline'.
    """,
    output_key="blog_post",
)

# ── Step 3: title ─────────────────────────────────────
blog_summarizer = Agent(
    name="BlogSummarizer",
    model=MODEL,
    description="Generates titles and tweets.",
    instruction="""
    Based on 'blog_post' in state, provide:
    1. 3 alternate catchy titles.
    2. 2 tweet-length hooks.
    """,
)

# ── Step 4: question ─────────────────────────────────────
blog_question = Agent(
    name="BlogqQuestion",
    model=MODEL,
    description="Generates question to continue chat.",
    instruction="""
    Based on 'blog_post' in state, formulate a question for the user about what details he wants to know.
    """,
)

# ── Sequential Workflow ───────────────────────────────
# STRICTLY: BlogPlanner -> BlogWriter -> BlogSummarizer
root_agent = SequentialAgent(
    name="Blogger",
    sub_agents=[blog_planner, blog_writer, blog_summarizer, blog_question],
)
