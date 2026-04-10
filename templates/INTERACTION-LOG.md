# Interaction Log Format

> Documentation for the JSONL-based interaction log used to track every data point
> that feeds into a sister profile. Each line in the `.jsonl` file is a self-contained
> JSON object representing one observation or interaction.

---

## File Location

Interaction logs are stored per-profile:

```
profiles/
  {sister_handle}/
    profile.md
    interactions.jsonl    <-- this file
```

---

## JSONL Record Schema

Each line in `interactions.jsonl` is a JSON object with the following fields:

### Required Fields

| Field                | Type     | Description |
|----------------------|----------|-------------|
| `timestamp`          | `string` | ISO 8601 timestamp of when the interaction was observed or logged. Example: `"2025-03-15T14:32:00Z"` |
| `source_type`        | `string` | Origin category of this data point. One of: `youtube`, `douyin`, `tiktok`, `weibo`, `instagram`, `twitter`, `wechat_export`, `imessage_export`, `manual_entry`, `live_observation`, `group_chat`, `dm`, `voice_note`, `video_call` |
| `input_type`         | `string` | The format of the raw input. One of: `video_transcript`, `chat_message`, `post_caption`, `comment`, `story`, `description`, `voice_transcript`, `image_ocr`, `manual_text` |
| `content_summary`    | `string` | A brief, non-verbatim summary of the interaction content. Should capture the essence without reproducing private messages. Example: `"Responded to bad news with humor deflection, then followed up with genuine check-in 2 hours later"` |
| `dimensions_updated` | `array`  | List of profile dimensions this data point informs. Values correspond to profile sections. Example: `["voice.catchphrases", "emotional.crisis_support", "humor.coping"]` |
| `data_point_number`  | `integer`| Sequential counter for this profile. Starts at 1, increments with each new record. Used for tracking total data points in profile metadata. |
| `confidence_delta`   | `float`  | How much this data point changes the overall profile confidence score. Positive values increase confidence, negative values decrease it (e.g., contradictory evidence). Typical range: `-0.05` to `+0.05`. |

---

## Dimension Paths

The `dimensions_updated` array uses dot-notation paths that map to profile sections:

### Identity
- `identity.name`
- `identity.relationship_type`
- `identity.platform`

### Voice & Language
- `voice.catchphrases`
- `voice.texting_style`
- `voice.emoji_vocabulary`
- `voice.punctuation`
- `voice.code_switching`
- `voice.conversation_starters`
- `voice.news_delivery`
- `voice.warning_signals`

### Emotional Intelligence
- `emotional.advice_style`
- `emotional.crisis_support`
- `emotional.her_crisis_style`
- `emotional.validation`
- `emotional.boundaries`
- `emotional.apology`

### Humor
- `humor.type`
- `humor.what_she_finds_funny`
- `humor.how_she_makes_you_laugh`
- `humor.coping`
- `humor.dark_topics`

### Group Chat
- `group_chat.role`
- `group_chat.messaging_pattern`
- `group_chat.conflict`
- `group_chat.relationships`

### Content Personality
- `content.platform`
- `content.niche`
- `content.authenticity`
- `content.community`
- `content.evolution`

### Unspoken Layer
- `unspoken.im_fine`
- `unspoken.something_wrong`
- `unspoken.avoided_topics`
- `unspoken.love_language`
- `unspoken.unasked_needs`

### Assessment
- `assessment.primary_archetype`
- `assessment.secondary_archetype`
- `assessment.ratings`

---

## Example Records

### Video Content Observation

```json
{"timestamp": "2025-03-15T14:32:00Z", "source_type": "youtube", "input_type": "video_transcript", "content_summary": "Used catchphrase 3 times in 5-minute video. Delivered bad news about product with humor-first approach, then got serious. Code-switched between casual internet slang and formal Mandarin.", "dimensions_updated": ["voice.catchphrases", "voice.code_switching", "voice.news_delivery", "humor.type"], "data_point_number": 42, "confidence_delta": 0.02}
```

### Chat Export Data Point

```json
{"timestamp": "2025-03-16T02:15:00Z", "source_type": "wechat_export", "input_type": "chat_message", "content_summary": "3am message burst: 12 messages in 2 minutes about work crisis. Used humor deflection initially, then shifted to vulnerability. Sent voice note instead of typing when emotions peaked.", "dimensions_updated": ["emotional.her_crisis_style", "humor.coping", "voice.texting_style", "group_chat.messaging_pattern"], "data_point_number": 108, "confidence_delta": 0.04}
```

### Manual Entry

```json
{"timestamp": "2025-03-17T10:00:00Z", "source_type": "manual_entry", "input_type": "manual_text", "content_summary": "User described sister's apology pattern: always brings food the next day instead of saying sorry directly. Never acknowledges the conflict verbally.", "dimensions_updated": ["emotional.apology", "unspoken.love_language"], "data_point_number": 5, "confidence_delta": 0.03}
```

---

## Confidence Delta Guidelines

| Scenario | Typical Delta | Rationale |
|----------|--------------|-----------|
| New dimension first observed | `+0.03` to `+0.05` | Filling in a blank is high-value |
| Reinforcing existing pattern | `+0.01` to `+0.02` | Confirmation adds modest confidence |
| Contradicting existing pattern | `-0.02` to `-0.05` | May need to revise profile section |
| High-quality source (DM, IRL) | `+0.03` to `+0.05` | Private/authentic contexts are more reliable |
| Low-quality source (public post) | `+0.01` to `+0.02` | Public personas may not reflect true self |
| Very old data point (2+ years) | `+0.005` to `+0.01` | People change; old data is less reliable |

---

## Processing Notes

- Interaction logs are **append-only**. Never modify or delete existing records.
- The distiller reads the log sequentially to build/update the profile.
- `data_point_number` must be globally unique within a profile's log.
- `content_summary` should NEVER contain raw private message text. Always summarize.
- Timestamps should reflect when the interaction **occurred**, not when it was logged.
- If the exact time is unknown, use the best estimate and note uncertainty in the summary.
