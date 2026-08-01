"""
transcript.py

Responsible for fetching the transcript of a YouTube video.
"""

from youtube_transcript_api import YouTubeTranscriptApi


def get_transcript(video_id: str) -> str:
    """
    Fetch the English transcript for a YouTube video.

    Args:
        video_id (str): YouTube video ID.

    Returns:
        str: Complete transcript as plain text.
    """

    try:
        # Create transcript API client
        ytt_api = YouTubeTranscriptApi()

        # Fetch English transcript
        fetched_transcript = ytt_api.fetch(
            video_id,
            languages=["en"]
        )

        # Convert transcript snippets into plain text
        transcript_text = "\n".join(
            snippet.text
            for snippet in fetched_transcript
        )

        if not transcript_text.strip():
            raise ValueError("Transcript was empty.")

        return transcript_text

    except Exception as e:
        raise RuntimeError(
            f"Unable to fetch transcript for video '{video_id}': {e}"
        ) from e

















# """
# transcript.py

# Responsible for fetching the transcript of a YouTube video.
# """

# from youtube_transcript_api import YouTubeTranscriptApi


# def get_transcript(video_id: str) -> str:
#     """
#     Fetch transcript for the given YouTube video ID.

#     Args:
#         video_id (str): YouTube video ID

#     Returns:
#         str: Complete transcript as plain text
#     """

#     try:
#         transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)

#         # Prefer manually created English transcript
#         try:
#             transcript = transcript_list.find_transcript(["en"])
#         except:
#             # Fall back to auto-generated English transcript
#             transcript = transcript_list.find_generated_transcript(["en"])

#         transcript_data = transcript.fetch()

#         transcript_text = "\n".join(
#             chunk["text"]
#             for chunk in transcript_data
#         )

#         return transcript_text

#     except Exception as e:
#         raise Exception(f"Unable to fetch transcript: {e}")