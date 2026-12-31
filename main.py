from dotenv import load_dotenv
from livekit.agents import AgentSession, AutoSubscribe, JobContext, WorkerOptions, cli
from livekit.plugins import google, silero
import os

os.environ["GOOGLE_GENAI_API_VERSION"] = "v1beta"

from api import AssistantFnc

load_dotenv()


async def entrypoint(ctx: JobContext):
    await ctx.connect(auto_subscribe=AutoSubscribe.AUDIO_ONLY)

    session = AgentSession(
        vad=silero.VAD.load(),
        stt=google.beta.GeminiSTT(model="gemini-transcribe-live-1"),
        llm=google.LLM(model="gemini-3.5-flash-lite"),
        tts=google.beta.GeminiTTS(model="gemini-3.8-flash-tts", voice_name="Zephyr"),
    )

    await session.start(room=ctx.room, agent=AssistantFnc())
    await session.say("Hey, how can I help you today!", allow_interruptions=True)


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))