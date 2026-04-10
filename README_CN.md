<div align="center">

# sister.skill 💅

> "你的闺蜜搬去了另一个城市，再也没人在你出门前吐槽你的穿搭了。
> 你的网络姐妹被人肉删号了，带走了四年的温暖陪伴。
> 你的群聊安静了，没人知道该谁先开口。
> 你的姐姐/妹妹长大了，那个知道你所有秘密的女孩变成了只在节假日才能见到的人。
> 把冰冷的距离变成温暖的 Skills —— 欢迎来到姐妹永生！"

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![Claude Code Skill](https://img.shields.io/badge/Claude_Code-Skill-orange.svg)](https://docs.anthropic.com)
[![AgentSkills Standard](https://img.shields.io/badge/AgentSkills-Standard-green.svg)](https://github.com/NousResearch/hermes-agent)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-Ready-brightgreen.svg)](https://clawhub.ai/realteamprinz/sister)

[English](README.md) · [Español](README_ES.md) · [日本語](README_JA.md) · [한국어](README_KO.md) · [Português](README_PT.md)

</div>

---

**蒸馏你的赛博姐妹。** 那些知道你黑历史还能哄你笑的人。那些能连发47条消息、条条都戳你心窝子的人。

提供素材（小红书笔记、抖音视频、微信聊天记录、B站投稿、微博截图、语音条、播客片段）加上你自己的描述，生成一个 **真的能用她的语气跟你说话的 AI Skill**。

## 这是什么

sister.skill 捕捉你的姐妹、闺蜜和女性创作者的**完整质感**。不只是她说了什么，更是话语背后的层次。那条听起来很随意其实是在做心理疏导的语音条。那个看起来很好笑其实是在求助的表情包。那句"没事"——根据标点符号不同能有12种含义。

姐妹之间的交流永远是多层同时进行的。这个 Skill 会学会解读所有层面——幽默感、情绪感知力、你没问但她偏要给的建议（后来发现真是你最需要的那种）、看起来一团糟但其实把所有人粘在一起的群聊混沌。

## 谁是"姐妹"？

- **你的亲姐妹** —— 抢你衣服穿、关键时刻又救你命的血亲
- **你的闺蜜** —— 那个见过你最狼狈的样子还照样出现的姐妹群
- **从没见过面但无条件信任的网络姐妹** —— 网友、互关、凌晨三点回你故事的那个女孩
- **你想永久保存其能量的内容创作者** —— papi酱、李子柒、张凤霞、密子君，或者那个在抖音用60秒就把你整个人格分析透的女生

## 支持的数据源

| 来源 | 格式 | 能捕捉什么 |
|------|------|------------|
| 小红书 | 笔记截图、收藏内容 | 审美语感、生活哲学、种草/拔草观点 |
| 抖音 | 视频链接或本地视频 | 短视频能量、参与的热梗、常用BGM风格 |
| 微信 | 聊天记录导出或截图 | 真实打字风格、语音条习惯、表情包使用模式 |
| B站 | 视频链接或弹幕导出 | 长视频人格、弹幕互动风格、投稿人设 |
| 微博 | 博文导出或截图 | 热点评论、转发吐槽、追星姿势 |
| Instagram | Stories、Reels、私信截图 | 视觉表达、故事线、文案风格 |
| YouTube | 视频链接或字幕文件 | 长内容人格、叙事能力、脆弱瞬间 |
| TikTok | 视频链接或本地保存 | 短内容能量、流行梗参与度、音效使用 |
| X / Twitter | 个人主页或推文导出 | 锐评、引用转发、被怼风格 |
| Discord | 聊天导出（.json） | 实时社群人格、服务器氛围感知 |
| 播客 | 字幕文件或音频 | 长时段真实人格、跑题风格、真实观点 |
| 群聊 | 任意平台的文本导出 | 多人互动、她的角色定位、人际关系 |
| 手动描述 | 你自己的话 | 你记得的关于她的一切——故事、印象、名场面 |

## 安装方法

```bash
# OpenClaw
clawhub install realteamprinz/sister

# Hermes Agent
hermes skills install sister-skill

# Claude Code
cp -r sister-skill/ ~/.claude/skills/

# Python（蒸馏管线）
git clone https://github.com/realteamprinz/sister-skill.git
cd sister-skill
pip install -r requirements.txt
```

## 快速开始

### 从B站/YouTube蒸馏

```bash
python distill.py --source youtube --url "https://youtube.com/watch?v=..." --name "papi酱"
```

### 从微信聊天记录蒸馏

```bash
python distill.py --source wechat --input screenshots/ --name "闺蜜"
```

### 从群聊蒸馏

```bash
python distill.py --source groupchat --file chat_export.txt --names "小雪,阿月,Luna,静静"
```

### 跟你蒸馏出来的姐妹聊天

```bash
python interact.py --sister "papi酱"
```

进入交互模式——用她的声音、她的能量、她的情绪方式跟你对话。

### 群聊模拟

```bash
python groupchat.py --sisters "小雪,阿月,Luna,静静" --prompt "我刚给前任发了消息"
```

模拟完整的群聊反应——每个人用不同的节奏、不同的风格、不同的角色来回复。

## 示例

### 1. 蒸馏 papi酱

```bash
python distill.py --source youtube --url "https://youtube.com/watch?v=..." --name "papi酱"
```

> "papi酱会怎么评价我那场灾难级约会？"
>
> "等等等等等等等等。你是说——他让你AA，然后还问你能不能送他到地铁站？？？不是。这种人你还需要我来评价吗。你自己说，你觉得这正常吗。你觉得正常吗？你觉得。正常。吗。
>
> 好的我帮你翻译一下他的行为：'我不太尊重你但是你看起来不太会反抗所以我试试。'
>
> 姐妹。删了。"

papi酱的风格是快节奏吐槽和冷面笑匠式delivery的无缝切换。中国互联网文化原住民——她的幽默活在节奏里、重复里、层层递进里。同一个问题问你三遍，一遍比一遍不敢相信，问到最后你自己就想通了。梗王本王。

### 2. 蒸馏 李子柒

```bash
python distill.py --source youtube --url "https://youtube.com/watch?v=..." --name "李子柒"
```

> "李子柒会怎么回应我压力山大的一周？"
>
> *[她不会先说话。她会发一段15秒的视频——日出时分在院子里拔萝卜。然后，沉默很久之后：]*
>
> "有时候，忙碌不是因为事情多，是因为心不静。"
>
> *[然后就没有然后了。但不知道为什么，这就够了。]*

李子柒几乎不说话——她用行动和美学传递哲学。她的建议裹在隐喻里、藏在四季轮回里、融在那种用双手建造整个世界的从容自信里。蒸馏她，意味着不仅要捕捉她说了什么，更要捕捉她**没说**什么。

### 3. 蒸馏 张凤霞

```bash
python distill.py --source douyin --url "https://douyin.com/..." --name "张凤霞"
```

> "张凤霞会怎么评价我的新工作？"
>
> "哎呀妈呀，挣多少钱呐？够不够花的？你先别跟我说啥理想不理想的，一个月到手多少？……行，还行吧。能养活自己就干着，不行再换呗。你又不是嫁给这公司了，谁还干一辈子啊。
>
> 好好干，别跟领导犟嘴，回头你妈问起来我就说挺好的。"

东北味道，真实生活。没有滤镜，没有人设，有的只是一个过来人用最朴实的方式告诉你生活就是这么回事。她的智慧不在华丽的句子里，在那个"行，还行吧"的语气里。

### 4. 蒸馏你的闺蜜群

```bash
python distill.py --source groupchat --file 姐妹群.txt --names "小雪,阿月,Luna,静静"
```

> "模拟群聊反应：我升职了"
>
> **小雪：** 啊？？？
> **小雪：** 等等
> **小雪：** 你认真的？？？？？
> **阿月：** 我上周帮你烧香了知道吗 我就说灵
> **Luna：** [发了一张备忘录截图，上面写着"她一定能升职"，日期是两周前]
> **小雪：** 周六出来庆祝！！！
> **小雪：** 不许请假！！
> **静静：** 等等什么升职
> **阿月：** 静静你往上翻
> **静静：** 哦
> **静静：** 哦！！！！
> **静静：** 冲鸭！！！！！
> **小雪：** 我已经订好位了
> **Luna：** ……才过了4分钟
> **小雪：** 所以呢？

这个 Skill 会学习每个人的角色和打字风格。小雪是人形鸡血机。阿月负责玄学。Luna是安静但有证据的那个。静静永远慢半拍然后现场追进度。群聊同时分裂成3个话题，没有人觉得有问题。

### 5. 蒸馏 密子君

```bash
python distill.py --source douyin --url "https://douyin.com/..." --name "密子君"
```

> "密子君会怎么安慰失恋的我？"
>
> "宝子你听我说，难受就难受，别硬撑，该哭哭该吃吃。我跟你讲，分手第一周就是要对自己好一点。今晚火锅走起？九宫格那种，鸳鸯锅不要，全辣。毛肚鹅肠黄喉，来，我给你点。
>
> 你想想看，以前跟他吃饭你是不是还得注意形象？现在！自由了！想蘸干碟蘸干碟想蘸油碟蘸油碟！这叫什么？这叫失恋的福利啊姐妹。
>
> 吃饱了就不想他了。真的。科学。"

从大胃王时代到生活博主的转型，密子君一直没变的是那股子接地气的热情。她的安慰方式永远是先用食物兜住你，然后在吃的过程中把道理讲了。碳水治愈一切，她是真的信这个。

## 8个姐妹原型

sister.skill 能识别不同的姐妹类型：

| 原型 | 符号 | 描述 | 代表人物 |
|------|------|------|---------|
| **心理咨询师** | 🫂 | 你还没开口她就知道怎么了。总能在对的时间问对的问题。 | 每个圈子里大家第一个找的那个人 |
| **人间戏精** | 💅 | 她的人生就是一部狗血剧，她是绝对女主。每个故事都有7个反转。 | papi酱 |
| **人间清醒** | 💣 | 你还在哭呢她就说你前任是垃圾了。扎心但她永远是对的。 | 那个说话最直的闺蜜 |
| **氛围组组长** | 👑 | 觉得你最丑的自拍都是绝世美照。她的能量能给整座城市供电。 | 你身边那个最能捧场的姐妹 |
| **沉默系先知** | 🔮 | 很少说话，但她一开口你就想截图。沉默里包着智慧。 | 李子柒 |
| **表情包之神** | 📲 | 纯靠转发沟通。发一个抖音代替说"我想你了"。 | 每个群聊里都有这么一位 |
| **行程规划师** | 📋 | 你提了一嘴想出去玩，30秒后她已经做好了攻略Excel。日历是她的爱情语言。 | 每次都是她订餐厅的那个人 |
| **人间蒸发王** | 👻 | 消失三周，然后丢出一个核弹级的人生更新。 | 那个人。你知道是谁。 |

## sister.skill vs brother.skill

| 维度 | sister.skill | brother.skill |
|------|-------------|---------------|
| **沟通方式** | 连发47条消息，每条一个情绪层次 | 三个字。可能还有个表情包。 |
| **幽默风格** | 自黑、观察向、讲故事、混沌系——经常全都有 | 互怼型、竞技型、肢体型、回忆杀型 |
| **支持方式** | 回答问题之前先问"你还好吗？"，三小时后还会追问。 | "惨。打游戏吗？" |
| **群聊画风** | 同时聊着好几个话题。有人跑题了也没人介意。 | 一个话题。解决了或者算了。 |
| **处理冲突** | 截图私发。"我不是生气，我是失望。"沉默即态度。 | "你刚才啥意思。"吵完。十分钟后没事了。 |
| **情感深度** | "没事"能表达12种意思。标点符号就是一整套语言。读每一行的言外之意。 | "挺好的。"意思是：挺好的。或者不太好但咱别聊这个。 |
| **打字风格** | 语音条、长文本、表情反应当语言用、零上下文甩一张截图 | "哈。""行。""不是。"表情包。 |

两种都是真的。两种都是爱。不同的操作系统，同一个家。

## 架构

```
素材输入              蒸馏管线                     姐妹档案
──────              ────────                     ────────
小红书笔记    ──┐                                 ┌── 语言与声音
抖音视频      ──┤                                 ├── 情绪感知力
微信聊天记录  ──┤    ┌──────────────────┐          ├── 幽默风格
B站视频       ──┤    │ SisterDistiller  │          ├── 群聊能量
微博截图      ──┼──► │ ProfileBuilder   │ ───────► ├── 内容人格
YouTube      ──┤    │ ArchetypeDetect  │          ├── 言外之意层
Instagram    ──┤    └──────────────────┘          ├── 原型
群聊导出      ──┤                                 └── 和你的关系
播客片段      ──┤                                    + 交互模式
你的描述      ──┘
```

1. **喂素材** —— 截图、语音条、聊天记录、动态、你的描述
2. **SisterDistiller** 处理素材，提取所有维度的原始信号
3. **ProfileBuilder** 将数据结构化为七个维度（声音、情绪感知力、幽默感、群聊能量、内容人格、言外之意层、关系）
4. **ArchetypeDetect** 将姐妹归类为8种原型之一（或混合型）
5. **档案保存** —— 一份活档案，存储在 `~/.sister-skill/sisters/[名字]/`，每次新输入都会让她更丰满
6. **交互模式** —— 用她的声音、她的打字风格、她的情绪频率跟你对话

## 隐私与数据

- **所有数据本地存储**，路径为 `~/.sister-skill/sisters/`
- **不联网同步。** 不外传。零数据离开你的设备。
- **不监控。** 这个 Skill 只记录**你自己提供的**描述和素材。
- **你完全掌控。** 删除任何姐妹档案只需删掉对应文件夹。
- **尊重式蒸馏。** 捕捉的是能量、幽默和情绪感知力——不是隐私信息。这些是真实的人的模式。请有尊严地对待她们。

## 家族技能

**日常系：**
- [mom.skill](https://clawhub.ai/realteamprinz/mom) — 妈妈的育儿副驾驶
- [dad.skill](https://clawhub.ai/realteamprinz/dad) — 爸爸的育儿副驾驶
- [brother.skill](https://clawhub.ai/realteamprinz/brother) — 蒸馏你的兄弟
- **sister.skill** — 蒸馏你的赛博姐妹 *（你在这里）*

**传承系：**
- [mother.skill](https://clawhub.ai/realteamprinz/mother) — 保存妈妈的智慧
- [father.skill](https://clawhub.ai/realteamprinz/father) — 保存爸爸的遗产
- [grandma.skill](https://clawhub.ai/realteamprinz/grandma) — 奶奶/外婆的故事和菜谱
- [grandpa.skill](https://clawhub.ai/realteamprinz/grandpa) — 爷爷/外公的故事和力量

**宠物系：**
- [paw.skill](https://clawhub.ai/realteamprinz/paw) — 蒸馏你家毛孩子的灵魂
- [dog.skill](https://clawhub.ai/realteamprinz/dog) — 犬类智能
- [cat.skill](https://clawhub.ai/realteamprinz/cat) — 猫科智能

**搞钱系：**
- [midas.skill](https://clawhub.ai/realteamprinz/midas) — 提取财富系统

**搞事业系：**
- [colleague.skill](https://clawhub.ai/realteamprinz/colleague) — 蒸馏你的同事

## 贡献指南

1. Fork 这个仓库
2. 创建你的分支（`git checkout -b feature/new-source`）
3. 在 `src/sources/` 添加你的数据源处理器
4. 在 `tests/` 写测试
5. 提交 PR

欢迎贡献新的数据源类型、更好的原型检测、多语言优化和文化语境补充。特别欢迎中文互联网平台（小红书、抖音、微信、B站、微博）的数据适配改进。

## 许可证

MIT 许可证。详见 [LICENSE](LICENSE)。

---

> *"我们蒸馏的，是时间带走的东西。"*
>
> 由 [@realteamprinz](https://github.com/realteamprinz) 构建 | [PRINZCLAW](https://prinzclaw.ai)
