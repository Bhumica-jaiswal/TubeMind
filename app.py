"""
TubeMind

Entry point of the application.
"""

from transcript import get_transcript
from vector_store import create_vector_store
from rag import ask_question


def main():

    print("=" * 60)
    print("🎥 Welcome to TubeMind")
    print("=" * 60)

    video_id = input("\nEnter YouTube Video ID: ").strip()

    print("\nFetching transcript...")
    transcript = get_transcript(video_id)

    print("Transcript fetched successfully!")

    print("\nCreating Vector Store...")
    vector_store = create_vector_store(transcript)

    print("\nReady! Ask questions about the video.")

    while True:

        question = input("\nYou: ")

        if question.lower() in ["exit", "quit"]:
            print("\nGoodbye 👋")
            break

        answer = ask_question(vector_store, question)

        print("\nTubeMind:")
        print(answer)


if __name__ == "__main__":
    main()