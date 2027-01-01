import re
import uuid
from typing import List

from fastapi import FastAPI, HTTPException

from agents import build_linkedin_team
from config import settings
from logging_utils import write_audit_log
from models import LinkedInRequest, LinkedInResponse


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="AI-powered LinkedIn content automation microservice",
)


@app.get("/")
async def root():
    """
    Simple health-check endpoint.
    """
    return {
        "message": "AI-Powered LinkedIn Content Automation API is running",
        "status": "ok",
    }


def extract_agent_message(result, agent_name: str) -> str:
    """
    Find the latest text response produced by a named AutoGen agent.
    """
    for message in reversed(result.messages):
        if getattr(message, "source", None) == agent_name:
            content = getattr(message, "content", "")
            if isinstance(content, str):
                return content.strip()

    return ""


def extract_ideas(text: str) -> List[str]:
    """
    Convert the idea agent's text into a list of ideas.
    """
    lines = []

    for line in text.splitlines():
        cleaned = re.sub(
            r"^\s*(?:[-*•]|\d+[.)])\s*",
            "",
            line,
        ).strip()

        if cleaned:
            lines.append(cleaned)

    return lines[:3]


def extract_hashtags(text: str) -> List[str]:
    """
    Extract unique hashtags from the hashtag agent's response.
    """
    hashtags = re.findall(r"#[A-Za-z0-9_]+", text)

    return list(dict.fromkeys(hashtags))


def extract_confidence(text: str) -> float:
    """
    Extract a confidence value between 0 and 1.

    Supports examples such as:
    0.89
    89%
    8.9/10
    """
    percent_match = re.search(
        r"(\d+(?:\.\d+)?)\s*%",
        text,
    )

    if percent_match:
        return min(
            float(percent_match.group(1)) / 100.0,
            1.0,
        )

    ten_point_match = re.search(
        r"(\d+(?:\.\d+)?)\s*/\s*10",
        text,
    )

    if ten_point_match:
        return min(
            float(ten_point_match.group(1)) / 10.0,
            1.0,
        )

    decimal_match = re.search(
        r"\b(0(?:\.\d+)?|1(?:\.0+)?)\b",
        text,
    )

    if decimal_match:
        return float(decimal_match.group(1))

    return 0.0


def confidence_label(score: float) -> str:
    """
    Convert the numeric confidence score into a readable label.
    """
    if score >= 0.85:
        return "High"

    if score >= 0.65:
        return "Medium"

    return "Low"


@app.post(
    "/linkedin",
    response_model=LinkedInResponse,
)
async def generate_linkedin_post(
    request: LinkedInRequest,
):
    """
    Generate LinkedIn content using the AutoGen multi-agent team.
    """

    workflow_id = str(uuid.uuid4())

    task = f"""
Create LinkedIn content using the following information.

Brand name:
{request.brand_name}

Brand description:
{request.brand_description or "Not provided"}

Topic:
{request.topic}

Target audience:
{request.audience}

Tone:
{request.tone}

Key message:
{request.key_message}

Call to action:
{request.call_to_action or "Not provided"}

Keywords:
{", ".join(request.keywords) if request.keywords else "None"}

Maximum words:
{request.max_words}

Minimum confidence threshold:
{request.minimum_confidence}

Dry run:
{request.dry_run}

Agent responsibilities:

1. idea_agent:
Generate exactly three distinct LinkedIn post ideas.

2. drafting_agent:
Choose the strongest idea and write the complete LinkedIn post.
Keep the draft within the requested maximum word count.

3. hashtag_agent:
Generate relevant professional hashtags.

4. reviewer_agent:
Review the draft for clarity, professionalism,
brand consistency, unsupported claims, and fintech compliance concerns.

5. confidence_agent:
Give the final content a confidence score from 0.0 to 1.0
and briefly explain the score.
"""

    try:
        team = build_linkedin_team()

        result = await team.run(task=task)

        idea_text = extract_agent_message(
            result,
            "idea_agent",
        )

        draft = extract_agent_message(
            result,
            "drafting_agent",
        )

        hashtag_text = extract_agent_message(
            result,
            "hashtag_agent",
        )

        review_notes = extract_agent_message(
            result,
            "reviewer_agent",
        )

        confidence_text = extract_agent_message(
            result,
            "confidence_agent",
        )

        ideas = extract_ideas(idea_text)
        hashtags = extract_hashtags(hashtag_text)
        confidence = extract_confidence(confidence_text)

        label = confidence_label(confidence)

        status = (
            "ready_for_human_review"
            if confidence >= request.minimum_confidence
            else "needs_revision"
        )

        response = LinkedInResponse(
            workflow_id=workflow_id,
            ideas=ideas,
            draft=draft,
            hashtags=hashtags,
            confidence=confidence,
            confidence_label=label,
            review_notes=review_notes,
            status=status,
            retry_count=0,
            error=None,
        )

        write_audit_log(
            {
                "workflow_id": workflow_id,
                "brand_name": request.brand_name,
                "topic": request.topic,
                "audience": request.audience,
                "tone": request.tone,
                "ideas": ideas,
                "draft": draft,
                "hashtags": hashtags,
                "confidence": confidence,
                "confidence_label": label,
                "review_notes": review_notes,
                "minimum_confidence": request.minimum_confidence,
                "dry_run": request.dry_run,
                "retry_count": 0,
                "status": status,
                "error": None,
            }
        )

        return response

    except Exception as exc:
        error_message = str(exc)

        write_audit_log(
            {
                "workflow_id": workflow_id,
                "brand_name": request.brand_name,
                "topic": request.topic,
                "status": "error",
                "retry_count": 0,
                "error": error_message,
            }
        )

        raise HTTPException(
            status_code=500,
            detail={
                "workflow_id": workflow_id,
                "message": "LinkedIn content generation failed.",
                "error": error_message,
            },
        ) from exc
