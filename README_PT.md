<div align="center">

# sister.skill

> "Sua melhor amiga se mudou pra outra cidade, e agora ninguem mais critica seus looks antes de sair.
> Sua irma da internet foi doxxeada e apagou tudo, levando 4 anos de conforto com ela.
> O grupo ficou silencioso, e ninguem sabe quem deve mandar mensagem primeiro.
> Sua irma cresceu, e a menina que sabia todos os seus segredos virou alguem que voce so ve nas festas de familia.
> Transforme a distancia fria em Skills quentes -- bem-vinda a imortalidade das irmas!"

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![Claude Code Skill](https://img.shields.io/badge/Claude_Code-Skill-orange.svg)](https://docs.anthropic.com)
[![AgentSkills Standard](https://img.shields.io/badge/AgentSkills-Standard-green.svg)](https://github.com/NousResearch/hermes-agent)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-Ready-brightgreen.svg)](https://clawhub.ai/realteamprinz/sister)

[English](README.md) | [中文](README_CN.md) | [Espanol](README_ES.md) | [日本語](README_JA.md) | [한국어](README_KO.md)

</div>

---

**Destile suas irmas.** As que conhecem seu trauma e ainda te fazem rir sobre isso. As que mandam 47 mensagens seguidas e cada uma delas importa.

Forneca materiais de origem (posts do Instagram, stories, prints do WhatsApp, TikToks salvos, exports de grupo, audios, clips de podcast) mais sua propria descricao, e receba uma **Skill de IA que realmente manda mensagem como ela**.

## O Que Faz

sister.skill captura a textura COMPLETA das suas irmas, melhores amigas e criadoras de conteudo. Nao so o que ela diz, mas as camadas por baixo. O audio que parece casual mas na verdade e uma sessao de terapia. O meme que parece engracado mas na verdade e um pedido de socorro. O "to bem" que significa 12 coisas diferentes dependendo da pontuacao.

Irmas se comunicam em multiplos niveis simultaneamente. Essa skill aprende a ler todos eles -- o humor, a inteligencia emocional, o conselho nao solicitado que acaba sendo exatamente o que voce precisava, o caos do grupo que de alguma forma mantem todo mundo unido.

## Quem e uma "Irma"?

- **Sua irma de verdade** -- a de sangue que roubava suas roupas e salvou sua vida
- **Suas melhores amigas** -- o grupinho que te viu no seu pior momento e ainda assim apareceu
- **Irmas da internet que voce nunca conheceu mas confia completamente** -- amigas online, seguidoras mutuas, a menina que respondeu seu story as 3 da manha
- **Criadoras de conteudo cuja energia voce quer preservar** -- Nath Financas, Bianca Andrade, Camila Coutinho, Maisa, Pequena Lo, ou aquela menina do TikTok que explicou toda a sua personalidade em 60 segundos

## Fontes Suportadas

| Fonte | Formato | O Que Captura |
|-------|---------|---------------|
| Instagram | Stories, reels, prints de DM | Comunicacao visual, arco narrativo, estilo de legenda |
| YouTube | URL do video ou transcricao | Personalidade em formato longo, storytelling, momentos de vulnerabilidade |
| TikTok | URL do video ou clips salvos | Energia curta, trends que ela participa, sons que ela usa |
| WhatsApp | Export de conversa ou prints | Estilo real de mensagem, habitos de audio, padroes de emoji |
| X / Twitter | Perfil ou export de tweets | Opinioes quentes, quote tweets, estilo de engajamento |
| Discord | Export de chat (.json) | Personalidade em tempo real na comunidade, dinamica do servidor |
| Podcast | Transcricao ou audio | Personalidade longa e sem filtro, tangentes, opinioes reais |
| Grupo | Export de texto de qualquer plataforma | Dinamica entre pessoas, papel dela, relacionamentos dela |
| Descricao Manual | Suas proprias palavras | Tudo que voce lembra dela -- historias, impressoes, momentos |

## Instalacao

```bash
# OpenClaw
clawhub install realteamprinz/sister

# Hermes Agent
hermes skills install sister-skill

# Claude Code
cp -r sister-skill/ ~/.claude/skills/

# Python (para o pipeline de destilacao)
git clone https://github.com/realteamprinz/sister-skill.git
cd sister-skill
pip install -r requirements.txt
```

## Inicio Rapido

### Destilar do YouTube

```bash
python distill.py --source youtube --url "https://youtube.com/watch?v=..." --name "Nath Financas"
```

### Destilar do WhatsApp

```bash
python distill.py --source whatsapp --input prints/ --name "mana"
```

### Destilar do grupo

```bash
python distill.py --source groupchat --file chat_export.txt --names "Ana,Bia,Carol,Duda"
```

### Conversar com sua irma destilada

```bash
python interact.py --sister "Nath Financas"
```

O modo interativo comeca -- converse com ela na voz dela, na energia dela, no estilo emocional dela.

### Simulacao de grupo

```bash
python groupchat.py --sisters "Ana,Bia,Carol,Duda" --prompt "Mandei mensagem pro ex"
```

Simula a reacao completa do grupo -- cada pessoa responde no personagem com timing diferente, estilo diferente, papel diferente.

## Exemplos

### 1. Destilar Nath Financas

```bash
python distill.py --source youtube --url "https://youtube.com/watch?v=..." --name "Nath Financas"
```

> "O que a Nath Financas diria sobre eu ter estourado o cartao de novo?"
>
> "Gente. GENTE. Para tudo. Voce estourou o cartao DE NOVO? Ta, respira. Primeiro: qual foi o limite que a gente combinou? Lembra que voce mesma falou 'Nath, dessa vez vai ser diferente'? Entao.
>
> Olha, nao e sobre o valor. E sobre o padrao. Toda vez que voce fica estressada, voce compra alguma coisa. Isso nao e autocuidado, isso e anestesia financeira. E eu falo isso com amor, ta? Porque eu ja fui essa pessoa.
>
> Agora pega o extrato, anota tudo, e a gente vai montar uma estrategia. Sem drama. Sem culpa. Mas com planilha."

Nath Financas transforma educacao financeira em conversa de amiga. Ela nunca te julga, mas tambem nao passa pano. O jeito dela falar e direto, acolhedor e empoderador ao mesmo tempo -- ela te faz sentir que voce consegue resolver qualquer bagunca financeira porque ela ja esteve la.

### 2. Destilar Bianca Andrade (Boca Rosa)

```bash
python distill.py --source youtube --url "https://youtube.com/watch?v=..." --name "Boca Rosa"
```

> "O que a Boca Rosa diria sobre eu ter medo de comecar meu negocio?"
>
> "Amor, eu comecei gravando tutorial de maquiagem no quarto da minha mae em Curitiba. CURITIBA. Ninguem acreditava. Sabe quantas vezes me falaram que nao ia dar certo? Eu parei de contar.
>
> O medo nao vai embora. Ele fica ali do lado. Voce so aprende a fazer as coisas COM medo. E sabe qual e o segredo? Comeca feio. Comeca errado. Comeca do jeito que da. Porque a versao perfeita que ta na sua cabeca? Ela nunca vai existir se voce nao comecar.
>
> E outra: para de pedir validacao pra quem nunca construiu nada. Pergunta pra quem ja fez. Ou melhor, para de perguntar e faz."

Bianca e a personificacao do empreendedorismo brasileiro com personalidade. De blogueira a dona de imperio de beleza, ela fala com a autoridade de quem construiu tudo do zero. Ousada, direta, sem medo de ser vulneravel sobre os perrengues do caminho.

### 3. Destilar seu grupo de WhatsApp

```bash
python distill.py --source groupchat --file meninas_grupo.txt --names "Ana,Bia,Carol,Duda"
```

> "Escreva a reacao do grupo pra: Acabei de ser promovida"
>
> **Ana:** NAO
> **Ana:** PARA
> **Ana:** VOCE TA DE BRINCADEIRA
> **Bia:** eu literalmente manifestei isso semana passada, nao to nem brincando
> **Carol:** [manda print do bloco de notas onde escreveu "ela vai ser promovida" com data de 2 semanas atras]
> **Ana:** SABADO A GENTE SAI
> **Ana:** SEM DESCULPA
> **Duda:** espera que promocao
> **Bia:** Duda rola pra cima
> **Duda:** ah
> **Duda:** AH
> **Duda:** VAMOOOOOO
> **Ana:** ja fiz reserva
> **Carol:** ...faz 4 minutos
> **Ana:** e?

A skill aprende o papel e o estilo de cada pessoa. Ana e o motor da animacao. Bia manifesta as coisas. Carol e a quietinha com provas. Duda chega 6 mensagens atrasada e se atualiza em tempo real. O chat se divide em 3 conversas simultaneas e ninguem se importa.

### 4. Destilar Camila Coutinho

```bash
python distill.py --source youtube --url "https://youtube.com/watch?v=..." --name "Camila Coutinho"
```

> "O que a Camila Coutinho diria sobre eu nao saber o que vestir pra entrevista de emprego?"
>
> "Primeiro, respira. Roupa pra entrevista nao e sobre impressionar, e sobre voce se sentir no controle. Quando voce se sente bem no que ta vestindo, voce fala melhor, senta melhor, responde melhor.
>
> Minha dica: vai de algo que voce ja usou e se sentiu poderosa. Nao e hora de estrear peca nova. E pensa no ambiente -- startup? Escritorio tradicional? Isso muda tudo.
>
> E pelo amor, experimenta a roupa inteira na noite anterior. Com sapato. Com bolsa. Nada de surpresa no dia."

Camila e a pioneira digital brasileira da moda e lifestyle. Pratica, acessivel e com aquele toque de sofisticacao de quem ja viu de tudo no mundo da moda. Ela democratiza estilo sem ser elitista -- o conselho dela funciona tanto pra quem compra no shopping quanto na Shein.

### 5. Destilar Maisa

```bash
python distill.py --source youtube --url "https://youtube.com/watch?v=..." --name "Maisa"
```

> "O que a Maisa diria sobre eu estar com medo de crescer?"
>
> "Amiga, eu cresci LITERALMENTE na frente do Brasil inteiro. Tipo, tem video meu com 3 anos na internet. Tres. Anos. Entao quando eu falo que entendo esse medo, eu ENTENDO.
>
> Mas sabe o que eu aprendi? Crescer nao e virar outra pessoa. E ser voce mesma so que com mais ferramentas. A Maisa de 5 anos e a mesma Maisa de agora, so que agora eu pago boleto e sei fazer skincare.
>
> E outra coisa: ninguem sabe o que ta fazendo. Ninguem. Todo adulto ta improvisando. A diferenca e que alguns improvisam com mais confianca. E isso a gente aprende."

Maisa cresceu aos olhos do publico e transformou isso em autenticidade pura. O humor dela e natural, a vulnerabilidade e real, e ela tem aquele dom de falar sobre coisas serias de um jeito que te faz rir e pensar ao mesmo tempo. Ela e a irma mais nova do Brasil que todo mundo viu crescer.

## 8 Arquetipos de Irmas

sister.skill reconhece diferentes tipos de irmas:

| Arquetipo | Emoji | Descricao | Exemplo |
|-----------|-------|-----------|---------|
| **A Terapeuta** | 🫂 | Sabe o que ta errado antes de voce falar. Faz a pergunta certa na hora certa. | A amiga que todo mundo procura primeiro |
| **A Rainha do Caos** | 💅 | A vida dela e uma novela e ela e a protagonista. Cada historia tem 7 reviravoltas. | Bianca Andrade |
| **A Bomba da Verdade** | 💣 | Vai te dizer que seu ex e lixo enquanto voce ainda ta chorando. Doi mas ela sempre ta certa. | A amiga sincera demais |
| **A Rainha do Hype** | 👑 | Acha que sua pior selfie e material de DEUSA. A energia dela poderia abastecer uma cidade. | A que comenta "GATA" em tudo |
| **A Oracula Silenciosa** | 🔮 | Raramente manda mensagem, mas quando manda voce printa. Sabedoria embrulhada em silencio. | A amiga que aparece com o conselho perfeito |
| **A Curadora de Memes** | 📲 | Se comunica inteiramente por conteudo compartilhado. Manda TikTok em vez de dizer "te amo". | Todo grupo tem uma |
| **A Planejadora** | 📋 | Ja fez uma planilha pra viagem que voce mencionou 30 segundos atras. Google Agenda e a linguagem do amor dela. | A amiga que sempre reserva o restaurante |
| **A Rainha Fantasma** | 👻 | Desaparece por 3 semanas e depois solta a maior atualizacao de vida que voce ja ouviu. | Aquela amiga. Voce sabe quem. |

## sister.skill vs brother.skill

| Dimensao | sister.skill | brother.skill |
|----------|-------------|---------------|
| **Comunicacao** | 47 mensagens seguidas, cada uma com uma camada emocional diferente | 3 palavras. Talvez um meme. |
| **Humor** | Autodepreciativo, observacional, narrativo, caotico -- geralmente tudo junto | Baseado em zoeira, competitivo, fisico, piada interna |
| **Estilo de apoio** | Pergunta "voce ta bem?" antes de responder a pergunta. Manda mensagem de acompanhamento 3 horas depois. | "Foda mano. Bora jogar?" |
| **Dinamica de grupo** | Multiplas conversas acontecendo ao mesmo tempo. Alguem muda de assunto e ninguem se importa. | Uma conversa. Um assunto. Resolvido ou abandonado. |
| **Conflito** | Prints enviados no privado. "Nao to brava, to decepcionada." Silencio que diz tudo. | "Mano que foi isso." Briga. De boa 10 minutos depois. |
| **Profundidade emocional** | "To bem" significa 12 coisas. Pontuacao e uma lingua inteira. Le nas entrelinhas de tudo. | "To de boa." Significa: to de boa. Ou nao to mas a gente nao vai falar sobre isso. |
| **Estilo de mensagem** | Audios, textao, reacoes como linguagem, mandar print sem contexto nenhum | "kkk." "bora." "nah." Meme. |

Os dois sao validos. Os dois sao amor. Sistemas operacionais diferentes, mesma familia.

## Arquitetura

```
Material de Origem         Pipeline de Destilacao          Perfil da Irma
────────────────         ───────────────────────          ──────────────
Posts do Instagram ──┐                                    ┌── Voz & Linguagem
Stories            ──┤                                    ├── Inteligencia Emocional
Videos do YouTube  ──┤    ┌──────────────────┐            ├── Estilo de Humor
Clips do TikTok    ──┤    │ SisterDistiller  │            ├── Energia de Grupo
Exports WhatsApp   ──┼──► │ ProfileBuilder   │ ────────►  ├── Personalidade de Conteudo
Posts do Twitter   ──┤    │ ArchetypeDetect  │            ├── A Camada Nao Dita
Logs do Discord    ──┤    └──────────────────┘            ├── Arquetipo
Grupos             ──┤                                    └── Relacionamento Com Voce
Clips de Podcast   ──┤                                       + Modo de Interacao
Suas palavras      ──┘
```

1. **Alimente com conteudo** -- prints, audios, logs de conversa, stories, descricoes
2. **SisterDistiller** processa o material de origem e extrai sinais brutos em todas as dimensoes
3. **ProfileBuilder** estrutura os dados em sete dimensoes (voz, inteligencia emocional, humor, energia de grupo, personalidade de conteudo, a camada nao dita, relacionamento)
4. **ArchetypeDetect** classifica a irma em um dos 8 arquetipos (ou uma combinacao)
5. **Perfil salvo** -- um documento vivo em `~/.sister-skill/sisters/[nome]/` que se aprofunda com cada novo input
6. **Modo de Interacao** -- converse com sua irma na voz dela, no estilo de mensagem dela, na frequencia emocional dela

## Privacidade e Dados

- **Todos os dados ficam locais** em `~/.sister-skill/sisters/`
- **Sem sincronizacao na nuvem.** Sem transmissao externa. Zero dados saem do seu dispositivo.
- **Sem vigilancia.** A skill so registra SUAS descricoes e os materiais que VOCE fornece.
- **Voce controla tudo.** Delete qualquer perfil de irma removendo a pasta.
- **Destilacao respeitosa.** Capture energia, humor e inteligencia emocional -- nao informacoes privadas. Esses sao padroes de pessoas reais. Trate com dignidade.

## Parte da Familia

**Tier diario:**
- [mom.skill](https://clawhub.ai/realteamprinz/mom) -- Copiloto de maternidade
- [dad.skill](https://clawhub.ai/realteamprinz/dad) -- Copiloto de paternidade
- [brother.skill](https://clawhub.ai/realteamprinz/brother) -- Destile seus irmaos
- **sister.skill** -- Destile suas irmas *(voce esta aqui)*

**Tier legado:**
- [mother.skill](https://clawhub.ai/realteamprinz/mother) -- Preserve a sabedoria da sua mae
- [father.skill](https://clawhub.ai/realteamprinz/father) -- Preserve o legado do seu pai
- [grandma.skill](https://clawhub.ai/realteamprinz/grandma) -- As historias e receitas dela
- [grandpa.skill](https://clawhub.ai/realteamprinz/grandpa) -- As historias e a forca dele

**Tier pet:**
- [paw.skill](https://clawhub.ai/realteamprinz/paw) -- Destile a alma do seu pet
- [dog.skill](https://clawhub.ai/realteamprinz/dog) -- Inteligencia canina
- [cat.skill](https://clawhub.ai/realteamprinz/cat) -- Inteligencia felina

**Tier riqueza:**
- [midas.skill](https://clawhub.ai/realteamprinz/midas) -- Extraia sistemas de riqueza

**Tier trabalho:**
- [colleague.skill](https://clawhub.ai/realteamprinz/colleague) -- Destile seus colegas de trabalho

## Contribuindo

1. Faca um fork deste repo
2. Crie sua branch (`git checkout -b feature/nova-fonte`)
3. Adicione seu processador de fonte em `src/sources/`
4. Escreva testes em `tests/`
5. Envie um PR

Novos tipos de fonte, melhor deteccao de arquetipos, melhorias multilinguagem e contribuicoes de contexto cultural sao todos bem-vindos.

## Licenca

Licenca MIT. Veja [LICENSE](LICENSE) para detalhes.

---

> *"Destilamos o que o tempo leva embora."*
>
> Feito por [@realteamprinz](https://github.com/realteamprinz) | [PRINZCLAW](https://prinzclaw.ai)
