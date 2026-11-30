"""
AI Workflow Optimization Agent
-------------------------------
Paste in a description of your team's workflow.
The agent analyzes it in 4 steps and produces a consulting-style report.

Deploy free on Streamlit Community Cloud.
Add ANTHROPIC_API_KEY in the app's Secrets settings.
"""

import os
import anthropic
import streamlit as st

API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")

EXAMPLE = """Company: Greenleaf Digital (10-person SaaS startup)

Team:
- 1 Support Manager (Sara)
- 6 Support Agents
- 1 Technical Writer (maintains internal wiki)
- 1 person who triages bugs to engineering

Current metrics:
- 90 support tickets per day
- Average resolution time: 52 hours
- 38% of tickets are the same 12 questions asked repeatedly
- Agents spend 2.5 hours per day searching a 300-page internal wiki
- 45% of tickets escalated to engineering, but engineers say 70% don't need them
- New agent onboarding takes 4 weeks
- Customer satisfaction score: 3.1 out of 5

What the manager says:
"My agents are exhausted. They spend half the day searching for answers they've already found before. We have a wiki but nobody trusts it because it's always out of date. And engineering is constantly annoyed at us for escalating things they think are obvious."
"""


def call_claude(client, system_prompt, user_message):
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=2048,
        system=system_prompt,
        messages=[{"role": "user", "content": user_message}]
    )
    for block in response.content:
        if block.type == "text":
            return block.text
    return ""


# ── Page setup ────────────────────────────────────────────────────────────

st.set_page_config(page_title="AI Workflow Optimizer", page_icon="🤖", layout="wide")

st.title("🤖 AI Workflow Optimization Agent")
st.markdown(
    "Paste your team's workflow description below. "
    "The agent analyzes it in **4 reasoning steps** and produces an action plan."
)
st.divider()

# ── Input ─────────────────────────────────────────────────────────────────

col_left, col_right = st.columns([1, 1])

with col_left:
    workflow_input = st.text_area(
        "Describe your team's workflow",
        value=EXAMPLE,
        height=380,
    )
    run_btn = st.button("🚀 Analyze Workflow", type="primary", use_container_width=True)

# ── Agent logic ───────────────────────────────────────────────────────────

with col_right:
    if run_btn:
        if not workflow_input.strip():
            st.warning("Please paste a workflow description.")
        elif not API_KEY:
            st.error("API key not found. Add ANTHROPIC_API_KEY in your Streamlit secrets.")
        else:
            client = anthropic.Anthropic(api_key=API_KEY)

            # Step 1
            with st.spinner("🔍 Step 1: Analyzing team structure and metrics..."):
                step1 = call_claude(
                    client,
                    system_prompt=(
                        "You are a workflow analyst. Extract and organize information clearly. "
                        "Use bullet points. Be specific with numbers."
                    ),
                    user_message=(
                        f"Workflow description:\n\n{workflow_input}\n\n"
                        "Extract and list:\n"
                        "1. Team size and roles\n"
                        "2. Key metrics and numbers\n"
                        "3. Main tools or systems used\n"
                        "4. Direct complaints or pain points from staff"
                    )
                )
            with st.expander("📋 Step 1: Team & Metrics Analysis", expanded=True):
                st.markdown(step1)

            # Step 2
            with st.spinner("🩺 Step 2: Diagnosing bottlenecks and calculating cost..."):
                step2 = call_claude(
                    client,
                    system_prompt=(
                        "You are a business process consultant. Identify problems and calculate real cost. "
                        "Show your math. Use specific numbers."
                    ),
                    user_message=(
                        f"Team analysis:\n\n{step1}\n\n"
                        "Identify the top 3 bottlenecks. Use EXACTLY this format and nothing else:\n\n"
                        "BOTTLENECK 1: [problem name]\n"
                        "Cost: [hours/year] hours × $25 = $[total]/year\n"
                        "Affected: [who]\n\n"
                        "BOTTLENECK 2: [problem name]\n"
                        "Cost: [hours/year] hours × $25 = $[total]/year\n"
                        "Affected: [who]\n\n"
                        "BOTTLENECK 3: [problem name]\n"
                        "Cost: [hours/year] hours × $25 = $[total]/year\n"
                        "Affected: [who]\n\n"
                        "Nothing else. No extra paragraphs."
                    )
                )
            with st.expander("🩺 Step 2: Bottleneck Diagnosis", expanded=True):
                st.markdown(step2)

            # Step 3
            with st.spinner("💡 Step 3: Generating AI-powered recommendations..."):
                step3 = call_claude(
                    client,
                    system_prompt=(
                        "You are an AI solutions architect. Recommend specific, practical AI automations. "
                        "Match each recommendation to a bottleneck. Be concrete and practical."
                    ),
                    user_message=(
                        f"Bottlenecks identified:\n\n{step2}\n\n"
                        "For each bottleneck, recommend one AI automation:\n"
                        "- Name the solution\n"
                        "- Explain how it works in plain language\n"
                        "- Estimate time saved per week\n"
                        "- Difficulty: Easy / Medium / Hard\n"
                        "- One free or low-cost tool that could power it"
                    )
                )
            with st.expander("💡 Step 3: AI Recommendations", expanded=True):
                st.markdown(step3)

            # Step 4
            with st.spinner("🗓️ Step 4: Building your 30-day action plan..."):
                step4 = call_claude(
                    client,
                    system_prompt=(
                        "You are a project manager. Create a realistic, prioritized action plan. "
                        "Quick wins first, then bigger changes. Be specific."
                    ),
                    user_message=(
                        f"Recommended solutions:\n\n{step3}\n\n"
                        "Create a 30-day roadmap:\n\n"
                        "Week 1 (Days 1–7): Quick wins — what can start immediately, zero budget\n"
                        "Week 2 (Days 8–14): Setup — what needs to be built or configured\n"
                        "Week 3 (Days 15–21): Pilot — how to test with a small group first\n"
                        "Week 4 (Days 22–30): Measure — which metrics prove it's working\n\n"
                        "End with: Total hours saved per week once fully implemented."
                    )
                )
            with st.expander("🗓️ Step 4: 30-Day Action Plan", expanded=True):
                st.markdown(step4)

            st.success("✅ Analysis complete! You can copy any section above.")

    else:
        st.info("👈 Paste your workflow description and click **Analyze Workflow** to begin.")

# ── Footer ────────────────────────────────────────────────────────────────

st.divider()
st.caption(
    "Built with Claude AI · 4-step agent reasoning · "
    "Each step builds on the previous — this is what makes it an agent, not just a chatbot."
)
