/**
 * Seedance 2.0 - Reference to Video (Multi-Modal)
 *
 * Generate video using reference images, videos, and audio as conditioning inputs.
 * Use @Image1, @Video1, @Audio1 syntax in prompts to reference inputs.
 * Requires access: https://fal.ai/seedance-2.0#contact
 */

import { fal } from "@fal-ai/client";

// Image references
const result = await fal.subscribe(
  "bytedance/seedance-2.0/reference-to-video",
  {
    input: {
      prompt:
        "@Image1 walks confidently down a neon-lit city street at night, camera tracking alongside.",
      image_urls: ["https://example.com/character-reference.jpg"],
      resolution: "720p",
      duration: "10",
      aspect_ratio: "16:9",
      generate_audio: true,
    },
    logs: true,
    onQueueUpdate: (update) => {
      if (update.status === "IN_PROGRESS") {
        update.logs.map((log) => log.message).forEach(console.log);
      }
    },
  }
);

console.log("Video URL:", result.data.video.url);
console.log("Seed:", result.data.seed);
