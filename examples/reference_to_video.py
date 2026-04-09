"""
Seedance 2.0 - Reference to Video (Multi-Modal)

Generate video using reference images, videos, and audio as conditioning inputs.
Use @Image1, @Video1, @Audio1 syntax in prompts to reference inputs.
Requires access: https://fal.ai/seedance-2.0#contact
"""

import fal_client


def on_queue_update(update):
    if isinstance(update, fal_client.InProgress):
        for log in update.logs:
            print(log["message"])


# Image references
result = fal_client.subscribe(
    "bytedance/seedance-2.0/reference-to-video",
    arguments={
        "prompt": "@Image1 walks confidently down a neon-lit city street at night, camera tracking alongside.",
        "image_urls": [
            "https://example.com/character-reference.jpg",
        ],
        "resolution": "720p",
        "duration": "10",
        "aspect_ratio": "16:9",
        "generate_audio": True,
    },
    with_logs=True,
    on_queue_update=on_queue_update,
)

print(f"Video URL: {result['video']['url']}")
print(f"Seed: {result['seed']}")


# Multi-modal: images + video + audio references
# result = fal_client.subscribe(
#     "bytedance/seedance-2.0/reference-to-video",
#     arguments={
#         "prompt": "@Image1 performs the dance from @Video1 while @Audio1 plays in the background.",
#         "image_urls": [
#             "https://example.com/character.jpg",
#         ],
#         "video_urls": [
#             "https://example.com/dance-reference.mp4",
#         ],
#         "audio_urls": [
#             "https://example.com/background-music.mp3",
#         ],
#         "resolution": "720p",
#         "duration": "10",
#         "aspect_ratio": "16:9",
#         "generate_audio": True,
#     },
#     with_logs=True,
#     on_queue_update=on_queue_update,
# )
