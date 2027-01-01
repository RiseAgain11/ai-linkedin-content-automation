import os
import requests
import streamlit as st


BACKEND_URL = os.getenv(
    "BACKEND_URL",
    "http://course6-n8n:5678/webhook-test/course6-content-review",
)


st.set_page_config(
    page_title="AI LinkedIn Content Automation",
    page_icon="💼",
    layout="wide",
)


st.title("AI-Powered LinkedIn Content Automation")
st.caption(
    "Agentic AI Workflow | Streamlit · FastAPI · AutoGen · Azure OpenAI · n8n"
)


with st.form("linkedin_form"):
    brand_name = st.text_input(
        "Brand name",
        value="FinEdge Mumbai",
    )

    brand_description = st.text_area(
        "Brand description",
        value="A fintech company focused on trusted digital financial solutions.",
    )

    topic = st.text_input(
        "Topic",
        value="AI-powered automation in fintech",
    )

    audience = st.text_input(
        "Target audience",
        value="Fintech leaders and digital transformation teams",
    )

    tone = st.selectbox(
        "Tone",
        [
            "Professional",
            "Thought leadership",
            "Educational",
            "Conversational",
            "Executive",
        ],
    )

    key_message = st.text_area(
        "Key message",
        value="AI agents can help fintech teams create consistent, timely content while keeping humans in the approval loop.",
    )

    call_to_action = st.text_input(
        "Call to action",
        value="What role do you see AI agents playing in fintech marketing?",
    )

    keywords_text = st.text_input(
        "Keywords",
        value="AI agents, fintech, automation, LinkedIn",
        help="Separate keywords with commas.",
    )

    max_words = st.slider(
        "Maximum post length",
        min_value=50,
        max_value=500,
        value=180,
        step=10,
    )

    minimum_confidence = st.slider(
        "Minimum confidence threshold",
        min_value=0.0,
        max_value=1.0,
        value=0.80,
        step=0.05,
    )

    dry_run = st.checkbox(
        "Dry run",
        value=True,
        help="Keep enabled during development to avoid accidental publishing.",
    )

    submitted = st.form_submit_button(
        "Generate LinkedIn Post"
    )


if submitted:
    keywords = [
        item.strip()
        for item in keywords_text.split(",")
        if item.strip()
    ]

    payload = {
        "brand_name": brand_name,
        "brand_description": brand_description,
        "topic": topic,
        "audience": audience,
        "tone": tone,
        "key_message": key_message,
        "call_to_action": call_to_action,
        "keywords": keywords,
        "max_words": max_words,
        "minimum_confidence": minimum_confidence,
        "dry_run": dry_run,
    }

    with st.spinner("Generating LinkedIn content..."):
        try:
            response = requests.post(
                BACKEND_URL,
                json=payload,
                timeout=120,
            )

            response.raise_for_status()
            result = response.json()

            st.success(
                f"Generation complete — status: {result['status']}"
            )

            st.subheader("Ideas")
            for index, idea in enumerate(
                result.get("ideas", []),
                start=1,
            ):
                st.write(f"{index}. {idea}")

            st.subheader("Draft")

            edited_draft = st.text_area(
                "Review or edit the generated post",
                value=result.get("draft", ""),
                height=300,
            )

            st.subheader("Hashtags")
            st.write(
                " ".join(
                    result.get("hashtags", [])
                )
            )

            left, right = st.columns(2)

            with left:
                st.metric(
                    "Confidence",
                    f"{result.get('confidence', 0):.2f}",
                )

            with right:
                st.metric(
                    "Confidence label",
                    result.get(
                        "confidence_label",
                        "Unknown",
                    ),
                )

            st.subheader("Reviewer notes")
            st.write(
                result.get(
                    "review_notes",
                    "No reviewer notes returned.",
                )
            )

            st.caption(
                f"Workflow ID: {result.get('workflow_id', 'N/A')}"
            )

            st.divider()

            st.subheader("Human review")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.button("Approve")

            with col2:
                st.button("Reject")

            with col3:
                st.button("Regenerate")

            col4, col5 = st.columns(2)

            with col4:
                st.button("Send to Slack")

            with col5:
                st.button(
                    "Publish",
                    disabled=dry_run,
                )

        except requests.RequestException as exc:
            st.error(
                f"Could not reach the FastAPI backend: {exc}"
            )
