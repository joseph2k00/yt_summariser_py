from langchain.agents import create_agent

class Agent:
    def __init__(self, transcript):
        self.agent = create_agent(
            model="openai:gpt-5.2",
            system_prompt=f"""
            You answer questions from the given youtube transcript.
            If the question is outside of the transcript's context or irrelevant answer 'Sorry! I cannot find it in the video'.

            Transcript:
            {transcript}
            """,
        )

    def answer(self, qn: str):
        result = self.agent.invoke(
            {"messages": [{"role": "user", "content": qn}]}
        )
        return result["messages"][-1].content_blocks[0]['text']

    