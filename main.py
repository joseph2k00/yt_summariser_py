from modules.Youtube import Youtube
from modules.Agent import Agent

def main():
    link = input("Enter Youtube Link (or 'exit' to end the session): ")
    if link.lower() != 'exit':
        youtube = Youtube(link)
        transcript = youtube.getTranscript()
        agent = Agent(transcript)

        while True:
            qn = input("Enter Question (or 'exit' to end the session): ")
            if qn.lower() == 'exit':
                break
            print(agent.answer(qn))

if __name__ == "__main__":
    main()