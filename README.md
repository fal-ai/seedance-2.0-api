# Seedance 2.0 API

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![JavaScript](https://img.shields.io/badge/JavaScript-ES2020+-yellow.svg)](https://nodejs.org)
[![fal.ai](https://img.shields.io/badge/Platform-fal.ai-purple.svg)](https://fal.ai)

The official API for **Seedance 2.0** - ByteDance's most advanced video generation model. Cinematic-quality output with native audio, real-world physics, and director-level camera control.

Available on [fal.ai](https://fal.ai) with enterprise access.

> **[Request Access](https://fal.ai/seedance-2.0#contact)** - Seedance 2.0 is currently available to approved enterprise clients.

## What is Seedance 2.0?

Seedance 2.0 is ByteDance's state-of-the-art video generation model, available as a text to video API and image to video API through [fal.ai](https://fal.ai) - the authorized provider. It supports text-to-video, image-to-video, and multi-modal reference-to-video generation with native audio synthesis, real-world physics simulation, and cinematic camera control. The Seedance 2.0 video generation API produces up to 15-second clips at 720p across multiple aspect ratios.

---

## Features

- **Text to Video** - Generate cinematic video from text prompts
- **Image to Video** - Animate static images with realistic motion
- **Reference to Video** - Multi-modal generation with image, video, and audio references
- **Native Audio** - Synchronized sound effects, ambient audio, and lip-synced speech
- **Director-Level Camera Control** - Precise control over camera movement and framing
- **Up to 15 seconds** - Generate 4-15 second clips at 480p or 720p
- **Multiple Aspect Ratios** - 16:9, 9:16, 4:3, 3:4, 1:1, 21:9 ultrawide

## Quick Start

### Seedance 2.0 Python

```bash
pip install fal-client
```

```python
import fal_client

result = fal_client.subscribe(
    "bytedance/seedance-2.0/text-to-video",
    arguments={
        "prompt": "A cinematic slow-motion shot of a golden eagle soaring through a mountain valley at sunrise.",
        "resolution": "720p",
        "duration": "10",
        "aspect_ratio": "16:9",
        "generate_audio": True,
    },
)

print(result["video"]["url"])
```

### Seedance 2.0 JavaScript

```bash
npm install @fal-ai/client
```

```javascript
import { fal } from "@fal-ai/client";

const result = await fal.subscribe("bytedance/seedance-2.0/text-to-video", {
  input: {
    prompt:
      "A cinematic slow-motion shot of a golden eagle soaring through a mountain valley at sunrise.",
    resolution: "720p",
    duration: "10",
    aspect_ratio: "16:9",
    generate_audio: true,
  },
});

console.log(result.data.video.url);
```

### cURL

```bash
curl -X POST https://fal.run/bytedance/seedance-2.0/text-to-video \
  -H "Authorization: Key $FAL_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "A cinematic slow-motion shot of a golden eagle soaring through a mountain valley at sunrise.",
    "resolution": "720p",
    "duration": "10",
    "aspect_ratio": "16:9",
    "generate_audio": true
  }'
```

---

## Endpoints

Seedance 2.0 is available in **standard** and **fast** tiers across three generation modes.

### Standard Tier

Higher quality output.

| Endpoint | Model ID | Pricing |
|---|---|---|
| [Text to Video](https://fal.ai/models/bytedance/seedance-2.0/text-to-video) | `bytedance/seedance-2.0/text-to-video` | $0.3034/sec |
| [Image to Video](https://fal.ai/models/bytedance/seedance-2.0/image-to-video) | `bytedance/seedance-2.0/image-to-video` | $0.3024/sec |
| [Reference to Video](https://fal.ai/models/bytedance/seedance-2.0/reference-to-video) | `bytedance/seedance-2.0/reference-to-video` | $0.3024/sec |

### Fast Tier

Lower cost, faster generation.

| Endpoint | Model ID | Pricing |
|---|---|---|
| [Text to Video (Fast)](https://fal.ai/models/bytedance/seedance-2.0/fast/text-to-video) | `bytedance/seedance-2.0/fast/text-to-video` | $0.2419/sec |
| [Image to Video (Fast)](https://fal.ai/models/bytedance/seedance-2.0/fast/image-to-video) | `bytedance/seedance-2.0/fast/image-to-video` | $0.2419/sec |
| [Reference to Video (Fast)](https://fal.ai/models/bytedance/seedance-2.0/fast/reference-to-video) | `bytedance/seedance-2.0/fast/reference-to-video` | $0.2419/sec |

> Reference to Video endpoints with video inputs receive a **0.6x price multiplier**.

---

## API Reference

### Text to Video

Generate video from a text prompt.

**Model IDs:** `bytedance/seedance-2.0/text-to-video` | `bytedance/seedance-2.0/fast/text-to-video`

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `prompt` | string | Yes | - | Text description of the video to generate |
| `resolution` | string | No | `"720p"` | `"480p"` or `"720p"` |
| `duration` | string | No | `"auto"` | `"auto"` or `"4"` through `"15"` seconds |
| `aspect_ratio` | string | No | `"auto"` | `"auto"`, `"21:9"`, `"16:9"`, `"4:3"`, `"1:1"`, `"3:4"`, `"9:16"` |
| `generate_audio` | boolean | No | `true` | Generate synchronized audio |
| `seed` | integer | No | - | Random seed for reproducibility |
| `end_user_id` | string | No | - | Unique identifier for end-user tracking |

```python
result = fal_client.subscribe(
    "bytedance/seedance-2.0/text-to-video",
    arguments={
        "prompt": "A timelapse of a flower blooming in a sunlit garden, soft bokeh background.",
        "resolution": "720p",
        "duration": "10",
        "aspect_ratio": "16:9",
        "generate_audio": True,
    },
)
```

---

### Image to Video

Animate a static image with motion, physics, and optional audio.

**Model IDs:** `bytedance/seedance-2.0/image-to-video` | `bytedance/seedance-2.0/fast/image-to-video`

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `prompt` | string | Yes | - | Text description of the desired motion |
| `image_url` | string | Yes | - | URL of the starting frame image (JPEG, PNG, WebP, max 30 MB) |
| `end_image_url` | string | No | - | URL of the ending frame for start-to-end transitions |
| `resolution` | string | No | `"720p"` | `"480p"` or `"720p"` |
| `duration` | string | No | `"auto"` | `"auto"` or `"4"` through `"15"` seconds |
| `aspect_ratio` | string | No | `"auto"` | `"auto"`, `"21:9"`, `"16:9"`, `"4:3"`, `"1:1"`, `"3:4"`, `"9:16"` |
| `generate_audio` | boolean | No | `true` | Generate synchronized audio |
| `seed` | integer | No | - | Random seed for reproducibility |
| `end_user_id` | string | No | - | Unique identifier for end-user tracking |

```python
result = fal_client.subscribe(
    "bytedance/seedance-2.0/image-to-video",
    arguments={
        "prompt": "She slowly turns to face the camera, wind catching her hair.",
        "image_url": "https://example.com/portrait.jpg",
        "resolution": "720p",
        "duration": "8",
        "aspect_ratio": "auto",
        "generate_audio": True,
    },
)
```

#### Start-to-End Frame Transition

```python
result = fal_client.subscribe(
    "bytedance/seedance-2.0/image-to-video",
    arguments={
        "prompt": "Smooth transition from day to night, the sky gradually darkens as city lights turn on.",
        "image_url": "https://example.com/day.jpg",
        "end_image_url": "https://example.com/night.jpg",
        "resolution": "720p",
        "duration": "10",
        "aspect_ratio": "16:9",
    },
)
```

---

### Reference to Video (Omni-Modal)

The most powerful Seedance 2.0 endpoint. Generate video conditioned on any combination of reference images, videos, and audio - style transfer, lip-sync, motion transfer, character consistency, and scene composition all in one model.

Use `@Image1`, `@Video1`, `@Audio1` syntax in your prompt to reference inputs. Use scene cuts and timestamps to control pacing (e.g. "Cut scene to...", "At 5 seconds...").

**Model IDs:** `bytedance/seedance-2.0/reference-to-video` | `bytedance/seedance-2.0/fast/reference-to-video`

**Capabilities:** stylized generation, style transfer, lip-sync, motion transfer, character consistency, multi-scene composition

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `prompt` | string | Yes | - | Text prompt with `@Image1`, `@Video1`, `@Audio1` references. Supports scene cuts and timestamps for pacing control. |
| `image_urls` | list\<string\> | No | - | Up to 9 reference images (JPEG, PNG, WebP, max 30 MB each) |
| `video_urls` | list\<string\> | No | - | Up to 3 reference videos (MP4, MOV, 2-15s combined, max 50 MB, ~480p-720p resolution) |
| `audio_urls` | list\<string\> | No | - | Up to 3 audio files (MP3, WAV, max 15s combined, max 15 MB each). Requires at least one reference image or video. |
| `resolution` | string | No | `"720p"` | `"480p"` or `"720p"` |
| `duration` | string | No | `"auto"` | `"auto"` or `"4"` through `"15"` seconds |
| `aspect_ratio` | string | No | `"auto"` | `"auto"`, `"21:9"`, `"16:9"`, `"4:3"`, `"1:1"`, `"3:4"`, `"9:16"` |
| `generate_audio` | boolean | No | `true` | Generate synchronized audio including sound effects, ambient sounds, and lip-synced speech |
| `seed` | integer | No | - | Random seed for reproducibility |
| `end_user_id` | string | No | - | Unique identifier for end-user tracking |

> Total files across all modalities must not exceed 12. Video inputs receive a **0.6x price multiplier**.

#### Character-Consistent Generation

```python
# Use an image reference to maintain character identity across scenes
result = fal_client.subscribe(
    "bytedance/seedance-2.0/reference-to-video",
    arguments={
        "prompt": "@Image1 walks confidently down a neon-lit city street at night, camera tracking alongside.",
        "image_urls": [
            "https://example.com/character.jpg",
        ],
        "resolution": "720p",
        "duration": "10",
        "aspect_ratio": "16:9",
        "generate_audio": True,
    },
)
```

#### Style Transfer

```python
# Apply the visual style of a reference image to generated video
result = fal_client.subscribe(
    "bytedance/seedance-2.0/reference-to-video",
    arguments={
        "prompt": "A bustling Tokyo street scene at night in the style of @Image1, neon reflections on wet pavement.",
        "image_urls": ["https://example.com/art-style-reference.jpg"],
        "resolution": "720p",
        "duration": "10",
        "aspect_ratio": "21:9",
        "generate_audio": True,
    },
)
```

#### Lip-Sync with Audio Reference

```python
# Generate a talking-head video with lip-synced speech from an audio reference
result = fal_client.subscribe(
    "bytedance/seedance-2.0/reference-to-video",
    arguments={
        "prompt": "@Image1 speaks directly to the camera in a professional studio setting while saying @Audio1.",
        "image_urls": ["https://example.com/speaker.jpg"],
        "audio_urls": ["https://example.com/speech.mp3"],
        "resolution": "720p",
        "duration": "10",
        "aspect_ratio": "16:9",
        "generate_audio": True,
    },
)
```

#### Motion Transfer from Video Reference

```python
# Transfer motion from a reference video onto a character from an image
result = fal_client.subscribe(
    "bytedance/seedance-2.0/reference-to-video",
    arguments={
        "prompt": "@Image1 performs the dance moves from @Video1 on a rooftop at sunset.",
        "image_urls": ["https://example.com/dancer.jpg"],
        "video_urls": ["https://example.com/dance-reference.mp4"],
        "resolution": "720p",
        "duration": "10",
        "aspect_ratio": "16:9",
        "generate_audio": True,
    },
)
```

#### Multi-Scene Composition with Scene Cuts

```python
# Use scene cuts in the prompt to control pacing and transitions
result = fal_client.subscribe(
    "bytedance/seedance-2.0/reference-to-video",
    arguments={
        "prompt": "@Image1 finds a football in the ocean and picks it up excitedly. Cut scene to @Image1 calling friends over. Cut scene to a group of characters playing football underwater.",
        "image_urls": [
            "https://example.com/character.jpg",
        ],
        "resolution": "720p",
        "duration": "15",
        "aspect_ratio": "16:9",
        "generate_audio": True,
    },
)
```

#### Full Multi-Modal - Images, Video, and Audio Combined

```python
# Combine all modalities: image for character, video for motion, audio for soundtrack
result = fal_client.subscribe(
    "bytedance/seedance-2.0/reference-to-video",
    arguments={
        "prompt": "@Image1 performs the choreography from @Video1 on stage while @Audio1 plays in the background.",
        "image_urls": ["https://example.com/performer.jpg"],
        "video_urls": ["https://example.com/choreography.mp4"],
        "audio_urls": ["https://example.com/track.mp3"],
        "resolution": "720p",
        "duration": "15",
        "aspect_ratio": "16:9",
        "generate_audio": True,
    },
)
```

---

## Output Format

All endpoints return the same response structure:

```json
{
  "video": {
    "url": "https://v3b.fal.media/files/output/video.mp4"
  },
  "seed": 42
}
```

---

## Authentication

Set your fal API key as an environment variable:

```bash
export FAL_KEY="your_fal_api_key"
```

The fal client libraries automatically read `FAL_KEY` from the environment. See [fal.ai authentication docs](https://docs.fal.ai/clients/authentication) for more options.

---

## Examples

Complete runnable examples in Python and JavaScript:

| Example | Python | JavaScript |
|---|---|---|
| Text to Video | [text_to_video.py](examples/text_to_video.py) | [text_to_video.js](examples/text_to_video.js) |
| Image to Video | [image_to_video.py](examples/image_to_video.py) | [image_to_video.js](examples/image_to_video.js) |
| Reference to Video | [reference_to_video.py](examples/reference_to_video.py) | [reference_to_video.js](examples/reference_to_video.js) |

---

## Resources

- [Request Access](https://fal.ai/seedance-2.0#contact) - Apply for Seedance 2.0 API access
- [fal.ai Documentation](https://docs.fal.ai) - Platform docs
- [Python Client](https://docs.fal.ai/clients/python) - `fal-client` reference
- [JavaScript Client](https://docs.fal.ai/clients/javascript) - `@fal-ai/client` reference
- [fal.ai Pricing](https://fal.ai/pricing) - Full pricing details

## Disclaimer

Seedance 2.0 is developed by ByteDance. [fal.ai](https://fal.ai) is an authorized provider of Seedance 2.0 API access. This repository contains documentation and examples for the fal.ai platform. Seedance is a trademark of ByteDance Ltd. For terms of use, see [fal.ai Terms of Service](https://fal.ai/terms).
