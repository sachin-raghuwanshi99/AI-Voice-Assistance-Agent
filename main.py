# import asyncio

# from dotenv import load_dotenv

# from livekit.agents import AutoSubscribe, JobContext, WorkerOptions, cli, llm
# from livekit.agents.voice_assistant import VoiceAssistant

# from livekit.plugins import silero, google

# load_dotenv()

# async def entrypoint(ctx: JobContext):
#     initial_Ctx = llm.ChatContext().append(
#         role="system",
#         text=(
#             "You are a voice assistant created by LiveKit. Your interface with users will be voice. "
#             "You should use short and concise responses, and avoiding usage of unpronouncable punctuation."
#         ),
#     )
#     await ctx.connect(auto_subscribe=AutoSubscribe.AUDIO_ONLY)

#    # fnc_ctx = AssistantFnc()

#     assistant = VoiceAssistant(
#         vad=silero.VAD.load(),
#         stt=google.beta.GeminiSTT(
#             model="gemini-transcribe-live-1"
#         ),
#         llm=google.LLM(
#             model="gemini-2.5-flash"
#         ),
#         tts=google.beta.GeminiTTS(
#             model="gemini-3.8-flash-tts",
#             voice_name="Zephyr"
#         ),
#         chat_ctx=initial_Ctx,
#        # fnc_ctx=fnc_ctx,
#     )
    
#     assistant.start(ctx.room)

#     await asyncio.sleep(1)

#     await assistant.say(
#         "Hey, how can I help you today!",
#         allow_interruptions=True
#     )

# if __name__ == "__main__":
#     cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))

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
        llm=google.LLM(model="gemini-3.8-flash"),
        tts=google.beta.GeminiTTS(model="gemini-3.8-flash-tts", voice_name="Zephyr"),
    )

    await session.start(room=ctx.room, agent=AssistantFnc())
    await session.say("Hey, how can I help you today!", allow_interruptions=True)


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))