from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import MaxMessageTermination
from autogen_ext.models.openai import AzureOpenAIChatCompletionClient

from config import settings


def build_model_client():
    return AzureOpenAIChatCompletionClient(
        azure_endpoint=settings.azure_openai_endpoint,
        api_key=settings.azure_openai_api_key,
        azure_deployment=settings.azure_openai_deployment,
        api_version=settings.azure_openai_api_version,
        model=settings.azure_openai_model,
    )


def build_linkedin_team():
    model_client = build_model_client()

    idea_agent = AssistantAgent(
        name="idea_agent",
        model_client=model_client,
        system_message=(
            "You are a LinkedIn content strategist for a fintech company. "
            "Generate strong post ideas that match the brand, topic, audience, "
            "tone, and key message."
        ),
    )

    drafting_agent = AssistantAgent(
        name="drafting_agent",
        model_client=model_client,
        system_message=(
            "You are a professional LinkedIn copywriter. "
            "Turn the best content idea into a concise, engaging, on-brand "
            "LinkedIn draft with a clear call to action."
        ),
    )

    hashtag_agent = AssistantAgent(
        name="hashtag_agent",
        model_client=model_client,
        system_message=(
            "You are a social-media optimization specialist. "
            "Generate a small set of relevant professional LinkedIn hashtags "
            "for the draft. Avoid spammy or unrelated hashtags."
        ),
    )

    reviewer_agent = AssistantAgent(
        name="reviewer_agent",
        model_client=model_client,
        system_message=(
            "You are a fintech brand and compliance reviewer. "
            "Check the LinkedIn draft for professionalism, brand consistency, "
            "clarity, unsupported claims, and compliance concerns. "
            "Suggest revisions when needed."
        ),
    )

    confidence_agent = AssistantAgent(
        name="confidence_agent",
        model_client=model_client,
        system_message=(
            "You are the final quality evaluator. "
            "Evaluate the proposed LinkedIn content and assign a confidence "
            "score between 0.0 and 1.0. Explain briefly why you chose the score."
        ),
    )

    termination = MaxMessageTermination(max_messages=6)

    team = RoundRobinGroupChat(
        participants=[
            idea_agent,
            drafting_agent,
            hashtag_agent,
            reviewer_agent,
            confidence_agent,
        ],
        termination_condition=termination,
    )

    return team
