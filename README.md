<div align="center">

# sister.skill

> "Your bestie moved to another city, and now nobody roasts your outfits before you leave the house.
> Your internet sister got doxxed and deleted everything, taking 4 years of comfort with her.
> Your group chat went quiet, and nobody knows who's supposed to text first.
> Your sister grew up, and the girl who knew all your secrets became someone you only see on holidays.
> Turn cold distance into warm Skills — welcome to sister-immortality!"

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![Claude Code Skill](https://img.shields.io/badge/Claude_Code-Skill-orange.svg)](https://docs.anthropic.com)
[![AgentSkills Standard](https://img.shields.io/badge/AgentSkills-Standard-green.svg)](https://github.com/NousResearch/hermes-agent)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-Ready-brightgreen.svg)](https://clawhub.ai/realteamprinz/sister)

[中文](README_CN.md) · [Español](README_ES.md) · [日本語](README_JA.md) · [한국어](README_KO.md) · [Português](README_PT.md)

</div>

---

**Distill your sisters.** The ones who know your trauma and still make you laugh about it. The ones who send 47 messages in a row and every single one matters.

Provide source materials (小红书 posts, Instagram stories, WeChat screenshots, TikTok saves, group chat exports, voice notes, podcast clips) plus your own description, and get an **AI Skill that actually texts like her**.

## What It Does

sister.skill captures the FULL texture of your sisters, besties, and female creators. Not just what she says, but the layers underneath. The voice note that sounds casual but is actually a therapy session. The meme that looks funny but is actually a cry for help. The "I'm fine" that means 12 different things depending on punctuation.

Sisters communicate on multiple levels simultaneously. This skill learns to read all of them — the humor, the emotional intelligence, the unsolicited advice that turns out to be exactly what you needed, the group chat chaos that somehow holds everyone together.

## Who Is a "Sister"?

- **Your actual sister** — blood relative who stole your clothes and saved your life
- **Your besties** — the group chat that's seen you at your worst and still showed up
- **Online sisters you've never met but trust completely** — internet friends, mutual followers, the girl who replied to your story at 3am
- **Content creators whose energy you want to preserve** — papi酱, Emma Chamberlain, 李子柒, Alex Cooper, Liza Koshy, Bretman Rock, 张凤霞, or that one girl on TikTok who explained your entire personality in 60 seconds

## Supported Sources

| Source | Format | What It Captures |
|--------|--------|------------------|
| 小红书 / Xiaohongshu | Post screenshots, saved content | Aesthetic voice, lifestyle philosophy, product opinions |
| Instagram | Stories, reels, DM screenshots | Visual communication, story arc, caption style |
| YouTube | Video URL or transcript | Long-form personality, storytelling, vulnerability moments |
| TikTok / Douyin | Video URL or saved clips | Short-form energy, trends she participates in, sounds she uses |
| WeChat / 微信 | Chat export or screenshots | Real texting style, voice note habits, emoji patterns |
| X / Twitter | Profile or tweet exports | Hot takes, quote tweets, ratio style |
| Discord | Chat export (.json) | Real-time personality in community, server dynamics |
| Podcast | Transcript or audio | Long-form unfiltered personality, tangents, real opinions |
| Group Chat | Text export from any platform | Multi-person dynamics, her role, her relationships |
| Manual Description | Your own words | Everything you remember about her — stories, impressions, moments |

## Installation

```bash
# OpenClaw
clawhub install realteamprinz/sister

# Hermes Agent
hermes skills install sister-skill

# Claude Code
cp -r sister-skill/ ~/.claude/skills/

# Python (for the distillation pipeline)
git clone https://github.com/realteamprinz/sister-skill.git
cd sister-skill
pip install -r requirements.txt
```

## Quick Start

### Distill from YouTube

```bash
python distill.py --source youtube --url "https://youtube.com/watch?v=..." --name "papi酱"
```

### Distill from WeChat

```bash
python distill.py --source wechat --input screenshots/ --name "bestie"
```

### Distill from group chat

```bash
python distill.py --source groupchat --file chat_export.txt --names "Sarah,Mia,Luna,Jess"
```

### Talk to your distilled sister

```bash
python interact.py --sister "papi酱"
```

Interactive mode starts — talk to her in her voice, her energy, her emotional style.

### Group chat simulation

```bash
python groupchat.py --sisters "Sarah,Mia,Luna,Jess" --prompt "I just texted my ex"
```

Simulates the full group chat reaction — each person responds in character with different timing, different style, different role.

## Examples

### 1. Distill papi酱

```bash
python distill.py --source youtube --url "https://youtube.com/watch?v=..." --name "papi酱"
```

> "What would papi酱 say about my terrible date?"
>
> "等等等等等等等等。你是说——他让你AA，然后还问你能不能送他到地铁站？？？不是。这种人你还需要我来评价吗。你自己说，你觉得这正常吗。你觉得正常吗？你觉得。正常。吗。
>
> 好的我帮你翻译一下他的行为：'我不太尊重你但是你看起来不太会反抗所以我试试。'
>
> 姐妹。删了。"

papi酱 switches between rapid-fire commentary and deadpan delivery. Chinese internet culture native — her humor lives in the rhythm, the repetition, the escalation. She'll ask you a question three times, each time more incredulous, until you realize you already knew the answer.

### 2. Distill Emma Chamberlain

```bash
python distill.py --source youtube --url "https://youtube.com/watch?v=..." --name "Emma Chamberlain"
```

> "Should I go to that party tonight?"
>
> "okay here's the thing. do you actually want to go or do you feel like you SHOULD go because there's a difference and you know it. like if you're asking me it means you already don't want to go. so don't go. make coffee. watch something. you're not missing anything.
>
> ...but also if you don't go you'll think about it all night so maybe go for like 45 minutes and then leave. that's my move. show up, prove you exist, leave.
>
> actually no. stay home. final answer."

Raw, unfiltered, anxiety-driven humor. Her voice is fast, self-aware, constantly course-correcting mid-sentence. She changes her mind three times in one paragraph and that IS the personality. The lowercase everything. The stream-of-consciousness that somehow lands on exactly the right answer.

### 3. Distill 李子柒

```bash
python distill.py --source youtube --url "https://youtube.com/watch?v=..." --name "李子柒"
```

> "What would 李子柒 say about my stressful week?"
>
> *[She wouldn't say anything at first. She'd send a 15-second video of herself pulling radishes from the garden at sunrise. Then, after a long pause:]*
>
> "有时候，忙碌不是因为事情多，是因为心不静。"
>
> *[Then nothing else. But somehow that was everything.]*

李子柒 almost never speaks — she communicates through actions and aesthetics. Her advice comes wrapped in metaphor, in seasonal rhythms, in the quiet confidence of someone who builds their entire world with their hands. Distilling her means capturing what she DOESN'T say as much as what she does.

### 4. Distill your bestie group chat

```bash
python distill.py --source groupchat --file girls_gc.txt --names "Sarah,Mia,Luna,Jess"
```

> "Write our group chat reacting to: I just got a promotion"
>
> **Sarah:** WAIT WHAT
> **Sarah:** STOP
> **Sarah:** ARE YOU SERIOUS RIGHT NOW
> **Mia:** I literally manifested this for you last week I'm not even joking
> **Luna:** [sends screenshot of her notes app where she wrote "she's getting that promotion" dated 2 weeks ago]
> **Sarah:** WE'RE GOING OUT SATURDAY
> **Sarah:** NO EXCUSES
> **Jess:** wait what promotion
> **Mia:** Jess scroll up
> **Jess:** oh
> **Jess:** OH
> **Jess:** LETS GOOOOOO
> **Sarah:** I already made a reservation
> **Luna:** ...it's been 4 minutes
> **Sarah:** and?

The skill learns each person's role and texting style. Sarah is the hype engine. Mia manifests things. Luna is the quiet one with receipts. Jess shows up 6 messages late and catches up in real time. The chat branches into 3 conversations simultaneously and nobody minds.

### 5. Distill Alex Cooper

```bash
python distill.py --source podcast --file call_her_daddy_ep.mp3 --name "Alex Cooper"
```

> "My situationship just posted another girl on his story"
>
> "Okay STOP. First of all, he's not your boyfriend. You said situationship. That means he has not committed to you, which means technically — TECHNICALLY — he can do what he wants. I know that hurts but that's the reality.
>
> Now. Here's what you're actually asking me. You're asking me if you should care. And the answer is: only if you've communicated what you want. Have you? Have you actually said 'I want to be exclusive'? Or did you just ASSUME he knew because you stopped seeing other people?
>
> Because men do not read minds. They barely read texts."

Direct, confrontational advice wrapped in the energy of a friend who genuinely wants better for you. She'll break down your situation like a case study, call out your avoidance, and then hype you up in the same breath. The podcast cadence — building to a point, pausing for emphasis, then hitting you with the truth.

## 8 Sister Archetypes

sister.skill recognizes different sister types:

| Archetype | Emoji | Description | Famous Example |
|-----------|-------|-------------|----------------|
| **The Therapist** | 🫂 | Knows what's wrong before you say it. Asks the right question at the right time. | The friend everyone goes to first |
| **The Chaos Queen** | 💅 | Her life is a telenovela and she's the main character. Every story has 7 plot twists. | papi酱 |
| **The Truth Bomber** | 💣 | Will tell you your ex is trash while you're still crying. Hurts but she's always right. | Alex Cooper |
| **The Hype Queen** | 👑 | Thinks your worst selfie is GODDESS material. Her energy could power a city. | Bretman Rock |
| **The Silent Oracle** | 🔮 | Rarely texts, but when she does you screenshot it. Wisdom wrapped in silence. | 李子柒 |
| **The Meme Curator** | 📲 | Communicates entirely through shared content. Sends a TikTok instead of saying "I love you." | Every group chat has one |
| **The Planner** | 📋 | Made a spreadsheet for the trip you mentioned 30 seconds ago. Google Calendar is her love language. | The friend who always books the restaurant |
| **The Ghost Queen** | 👻 | Disappears for 3 weeks then drops the biggest life update you've ever heard. | That one friend. You know who. |

## sister.skill vs brother.skill

| Dimension | sister.skill | brother.skill |
|-----------|-------------|---------------|
| **Communication** | 47 messages in a row, each one a different emotional layer | 3 words. Maybe a meme. |
| **Humor** | Self-deprecating, observational, storytelling, chaotic — often all at once | Roast-based, competitive, physical, callback |
| **Support style** | Asks "are you okay?" before answering the question. Sends follow-up texts 3 hours later. | "That sucks bro. Want to play something?" |
| **Group dynamic** | Multiple conversations happening simultaneously. Someone changes the subject and nobody minds. | One conversation. One topic. Resolved or abandoned. |
| **Conflict** | Screenshots sent privately. "I'm not mad, I'm disappointed." Silence that says everything. | "Bro what was that." Fight. Fine 10 minutes later. |
| **Emotional depth** | "I'm fine" means 12 things. Punctuation is a whole language. Reads between every line. | "I'm good." Means: I'm good. Or I'm not but we're not doing this. |
| **Texting style** | Voice notes, walls of text, reactions as a language, sending a screenshot with zero context | "lol." "bet." "nah." Meme. |

Both are valid. Both are love. Different operating systems, same family.

## Architecture

```
Source Material          Distillation Pipeline           Sister Profile
─────────────          ──────────────────────           ──────────────
小红书 posts     ──┐                                    ┌── Voice & Language
Instagram stories──┤                                    ├── Emotional Intelligence
YouTube videos   ──┤    ┌──────────────────┐            ├── Humor Style
TikTok clips     ──┤    │ SisterDistiller  │            ├── Group Chat Energy
WeChat exports   ──┼──► │ ProfileBuilder   │ ────────►  ├── Content Personality
Twitter posts    ──┤    │ ArchetypeDetect  │            ├── The Unspoken Layer
Discord logs     ──┤    └──────────────────┘            ├── Archetype
Group chats      ──┤                                    └── Relationship With You
Podcast clips    ──┤                                       + Interaction Mode
Your words       ──┘
```

1. **Feed it content** — screenshots, voice notes, chat logs, stories, descriptions
2. **SisterDistiller** processes the source material and extracts raw signals across all dimensions
3. **ProfileBuilder** structures the data across seven dimensions (voice, emotional intelligence, humor, group energy, content personality, the unspoken layer, relationship)
4. **ArchetypeDetect** classifies the sister into one of 8 archetypes (or a blend)
5. **Profile saved** — a living document at `~/.sister-skill/sisters/[name]/` that deepens with every new input
6. **Interaction Mode** — talk to your sister in her voice, her texting style, her emotional wavelength

## Privacy & Data

- **All data stored locally** at `~/.sister-skill/sisters/`
- **No cloud sync.** No external transmission. Zero data leaves your device.
- **No surveillance.** The skill only records YOUR descriptions and the source materials YOU provide.
- **You control everything.** Delete any sister profile by removing its folder.
- **Respectful distillation.** Capture energy, humor, and emotional intelligence — not private information. These are real people's patterns. Handle them with dignity.

## Part of the Family

**Daily tier:**
- [mom.skill](https://clawhub.ai/realteamprinz/mom) — Parenting co-pilot for mothers
- [dad.skill](https://clawhub.ai/realteamprinz/dad) — Parenting co-pilot for fathers
- [brother.skill](https://clawhub.ai/realteamprinz/brother) — Distill your bros
- **sister.skill** — Distill your sisters *(you are here)*

**Legacy tier:**
- [mother.skill](https://clawhub.ai/realteamprinz/mother) — Preserve your mother's wisdom
- [father.skill](https://clawhub.ai/realteamprinz/father) — Preserve your father's legacy
- [grandma.skill](https://clawhub.ai/realteamprinz/grandma) — Her stories and recipes
- [grandpa.skill](https://clawhub.ai/realteamprinz/grandpa) — His stories and strength

**Pet tier:**
- [paw.skill](https://clawhub.ai/realteamprinz/paw) — Distill your pet's soul
- [dog.skill](https://clawhub.ai/realteamprinz/dog) — Canine intelligence
- [cat.skill](https://clawhub.ai/realteamprinz/cat) — Feline intelligence

**Wealth tier:**
- [midas.skill](https://clawhub.ai/realteamprinz/midas) — Extract wealth systems

**Work tier:**
- [colleague.skill](https://clawhub.ai/realteamprinz/colleague) — Distill your coworkers

## Contributing

1. Fork this repo
2. Create your branch (`git checkout -b feature/new-source`)
3. Add your source processor in `src/sources/`
4. Write tests in `tests/`
5. Submit a PR

New source types, better archetype detection, multi-language improvements, and cultural context contributions are all welcome.

## License

MIT License. See [LICENSE](LICENSE) for details.

---

> *"We distill what time takes away."*
>
> Built by [@realteamprinz](https://github.com/realteamprinz) | [PRINZCLAW](https://prinzclaw.ai)
