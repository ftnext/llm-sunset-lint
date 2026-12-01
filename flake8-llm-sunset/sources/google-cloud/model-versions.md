This document defines key terms related to the lifecycle stages and important dates for generally available Gemini and embedding models that are available on Google Cloud Gemini Enterprise Agent Platform. It also gives you the recommended upgrades for the models and points you to available migration paths.

<br />

## Latest available models

The following tables list the generally available (GA) models and their
retirement dates. While retirement timelines may be extended, they won't be
moved to an earlier date than what is listed.

> [!NOTE]
> **Note:** Preview models aren't included in these tables. Each Preview model's documentation page lists its version IDs and release dates. For more information about available Preview models, see the Preview sections of the [Google models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt) page.

### Models available for at least 12 months after release

The following table lists the models that will be available for at least 12
months after initial release:

### Gemini models


| Model ID | Release date | Retirement date | Replacement model ID |
|---|---|---|---|
| [`gemini-4-argon`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt) | October 13, 2026 | October 13, 2027 or later |   |
| [`gemini-3.8-live`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt) | September 24, 2026 | September 25, 2027 or later |   |
| [`gemini-3.8-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) | September 2, 2026 | September 2, 2027 or later |   |
| [`gemini-3.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) | July 21, 2026 | July 21, 2027 or later |   |
| [`gemini-3.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) | May 19, 2026 | May 19, 2027 or later |   |
| [`gemini-3.1-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt) | May 7, 2026 | May 7, 2027 or later |   |
| [`gemini-2.5-pro`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt) | June 17, 2025 | October 20, 2026 | [`gemini-3.8-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) or [`gemini-3.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) |
| [`gemini-2.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) | June 17, 2025 | October 20, 2026 | [`gemini-3.8-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) or [`gemini-3.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) |
| [`gemini-2.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) | July 22, 2025 | October 20, 2026 | [`gemini-3.8-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) or [`gemini-3.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) or [Gemma 4](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma4) |
| [`gemini-live-2.5-flash-native-audio`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api.md.txt) | December 12, 2025 | December 13, 2026 | [`gemini-3.8-live`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt) |

<br />

### Gemini image models


| Model ID | Release date | Retirement date | Replacement model ID |
|---|---|---|---|
| [`gemini-3.1-flash-lite-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt) | June 23, 2026 | June 28, 2027 or later |   |
| [`gemini-3-pro-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt) | May 28, 2026 | May 28, 2027 or later |   |
| [`gemini-3.1-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) | May 28, 2026 | May 28, 2027 or later |   |
| [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) | October 2, 2025 | March 15, 2027 | [`gemini-3.1-flash-lite-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt) |

<br />

### Gemini Omni models


| Model ID | Release date | Retirement date | Replacement model ID |
|---|---|---|---|
| [`gemini-omni-1.2-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt) | November 5, 2026 | November 5, 2027 or later |   |

<br />

### Veo models


| Model ID | Release date | Retirement date | Replacement model ID |
|---|---|---|---|
| [`veo-3.1-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) | November 17, 2025 | May 4, 2027 or later | [`gemini-omni-1.2-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt) |
| [`veo-3.1-fast-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) | November 17, 2025 | May 4, 2027 or later | [`gemini-omni-1.2-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt) |

<br />

### Embeddings models


| Model ID | Release date | Retirement date | Replacement model ID |
|---|---|---|---|
| [`gemini-embedding-2`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/embedding-2.md.txt) | April 22, 2026 |   |   |
| [`gemini-embedding-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) | May 20, 2025 | No sooner than May 20, 2028 |   |
| [`text-embedding-005`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) | November 18, 2024 | April 1, 2027 |   |
| [`text-embedding-004`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) | May 14, 2024 | April 1, 2027 |   |
| [`text-multilingual-embedding-002`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) | May 14, 2024 | April 1, 2027 |   |
| [`multimodalembedding@001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings.md.txt) | February 12, 2024 | April 1, 2027 |   |

<br />

### Models available for shorter availability periods

Short-term availability models remain active until a replacement model is
released and a retirement date is announced. When we schedule a model for
retirement, we post a fixed date in the following table that gives you at least
45 days to migrate. Even after a replacement launches, a model remains active
until we announce its retirement date.

The following table lists models available for shorter terms:


| Model ID | Release date | Retirement date | Replacement model ID |
|---|---|---|---|
| [`gemini-4-neon`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt) | November 18, 2026 | No retirement date announced |   |
| [`gemini-4-neon-cyber-permissive`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber) | November 23, 2026 | No retirement date announced |   |
| [`gemini-4-hydrogen`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) | November 12, 2026 | No retirement date announced |   |
| [`gemini-4-carbon`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt) | November 10, 2026 | No retirement date announced |   |
| [`gemini-4-carbon-cyber-permissive`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber) | November 10, 2026 | No retirement date announced |   |
| [`gemini-4-argon-cyber-permissive`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber) | October 13, 2026 | No retirement date announced |   |
| [`gemini-3.8-flash-cyber`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt) | September 16, 2026 | No retirement date announced |   |
| [`gemini-3.7-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt) | August 13, 2026 | January 28, 2027 | [`gemini-4-hydrogen`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) |
| [`gemini-3.6-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) | July 21, 2026 | January 28, 2027 | [`gemini-4-hydrogen`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) |
| [`gemini-nano-banana-2.1`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt) | October 6, 2026 | No retirement date announced |   |

<br />

### Retired models

#### The following table lists the retired models (click to expand)

| Model ID | Release date | Retirement date | Recommended upgrade |
|---|---|---|---|
| `veo-3.0-generate-001` | July 29, 2025 | June 30, 2026 | [`veo-3.1-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) |
| `veo-3.0-fast-generate-001` | July 29, 2025 | June 30, 2026 | [`veo-3.1-fast-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-fast-generate-001) |
| `veo-2.0-generate-001` | May 27, 2025 | June 30, 2026 | [`veo-3.1-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate.md.txt#3.1-generate-001) |
| `imagen-4.0-generate-001` | August 14, 2025 | June 30, 2026 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |
| `imagen-4.0-ultra-generate-001` | August 14, 2025 | June 30, 2026 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |
| `imagen-3.0-generate-002` | January 29, 2025 | June 30, 2026 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |
| `imagen-3.0-generate-001` | December 10, 2024 | June 30, 2026 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |
| `imagegeneration@006` | March 27, 2024 | June 30, 2026 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |
| `imagegeneration@005` | November 22, 2023 | June 30, 2026 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |
| `imagegeneration@004` |   | June 30, 2026 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |
| `imagegeneration@003` |   | June 30, 2026 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |
| `imagegeneration@002` | August 17, 2023 | June 30, 2026 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |
| `gemini-2.0-flash` | February 5, 2025 | June 1, 2026 | [`gemini-3.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) |
| `gemini-2.0-flash-lite` | February 25, 2025 | June 1, 2026 | [`gemini-3.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) |
| `gemini-1.5-pro-001` | May 24, 2024 | May 24, 2025 | [`gemini-2.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) |
| `gemini-1.5-pro-002` | September 24, 2024 | September 24, 2025 | [`gemini-2.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) |
| `gemini-1.5-flash-001` | May 24, 2024 | May 24, 2025 | [`gemini-2.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) |
| `gemini-1.5-flash-002` | September 24, 2024 | September 24, 2025 | [`gemini-2.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) |
| `textembedding-gecko@003\*` | December 12, 2023 | May 24, 2025 | [`gemini-embedding-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) |
| `textembedding-gecko-multilingual@001` | November 2, 2023 | May 24, 2025 | [`gemini-embedding-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) |
| `gemini-1.0-pro-001` | February 15, 2024 | April 21, 2025 | [`gemini-2.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) |
| `gemini-1.0-pro-002` | April 9, 2024 | April 21, 2025 | [`gemini-2.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) |
| `gemini-1.0-pro-vision-001` | February 15, 2024 | April 21, 2025 | [`gemini-2.5-flash`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) |
| `text-bison` | May 2023 | April 21, 2025 | [`gemini-2.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) |
| `chat-bison` | May 2023 | April 21, 2025 | [`gemini-2.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) |
| `code-gecko` | May 2023 | April 21, 2025 | [`gemini-2.5-flash-lite`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) |
| `textembedding-gecko@002` | November 2, 2023 | April 21, 2025 | [`gemini-embedding-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) |
| `textembedding-gecko@001` | June 7, 2023 | April 21, 2025 | [`gemini-embedding-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt) |
| `imagetext` | June 7, 2023 | September 24, 2025 | [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) |

## Migrate to a latest available model

To learn how to migrate to a latest stable model, see
[Migrate to the latest Gemini models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate.md.txt).
This guide gives you a set of migration steps that aims to minimize some
potential risks involved in model migration and helps you use new models in an
optimal way.

However, if you don't have time to follow the guide and just need to quickly
resolve the errors caused by models reaching their retirement dates, do the following:

1. Update your application to point to the recommended upgrades.
2. Test all mission critical features to make sure everything works as expected.
3. Deploy the updates like you normally would.

## What's next

Resource

### [Deployment and endpoint locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)


Learn about deployment and endpoint locations for models in Agent Platform.