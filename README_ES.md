<div align="center">

# sister.skill

> "Tu mejor amiga se mudo a otra ciudad, y ya nadie critica tus outfits antes de salir.
> Tu hermana del internet fue doxxeada y borro todo, llevandose 4 anos de consuelo.
> El grupo de chat se quedo en silencio, y nadie sabe quien debe escribir primero.
> Tu hermana crecio, y la chica que sabia todos tus secretos se convirtio en alguien que solo ves en fiestas.
> Convierte la distancia fria en Skills calidos -- bienvenida a la hermandad inmortal!"

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![Claude Code Skill](https://img.shields.io/badge/Claude_Code-Skill-orange.svg)](https://docs.anthropic.com)
[![AgentSkills Standard](https://img.shields.io/badge/AgentSkills-Standard-green.svg)](https://github.com/NousResearch/hermes-agent)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-Ready-brightgreen.svg)](https://clawhub.ai/realteamprinz/sister)

[English](README.md) · [中文](README_CN.md) · [日本語](README_JA.md) · [한국어](README_KO.md) · [Portugues](README_PT.md)

</div>

---

**Destila a tus hermanas.** Las que conocen tu trauma y aun asi te hacen reir. Las que te mandan 47 mensajes seguidos y cada uno importa.

Proporciona materiales fuente (posts de Instagram, historias, capturas de WhatsApp, TikToks guardados, exportaciones de grupo, notas de voz, clips de podcast) mas tu propia descripcion, y obtendras un **Skill de IA que de verdad escribe como ella**.

## Que Hace

sister.skill captura la textura COMPLETA de tus hermanas, amigas y creadoras favoritas. No solo lo que dice, sino las capas debajo. La nota de voz que suena casual pero en realidad es una sesion de terapia. El meme que parece chistoso pero en realidad es un grito de auxilio. El "estoy bien" que significa 12 cosas diferentes dependiendo de la puntuacion.

Las hermanas se comunican en multiples niveles al mismo tiempo. Este skill aprende a leer todos -- el humor, la inteligencia emocional, el consejo no pedido que resulta ser exactamente lo que necesitabas, el caos del grupo que de alguna forma mantiene a todas unidas.

## Quien es una "Hermana"?

- **Tu hermana de verdad** -- la de sangre, la que te robaba la ropa y te salvo la vida
- **Tus amigas del alma** -- el grupo que te ha visto en tu peor momento y aun asi llegaron
- **Hermanas del internet que nunca has conocido pero en las que confias con todo** -- amigas de redes, seguidoras mutuas, la chava que te contesto la historia a las 3am
- **Creadoras cuya energia quieres preservar** -- Yuya, Lele Pons, Kali Uchis, Domelipa, Calle y Poche, Bretman Rock, o esa chica en TikTok que explico tu personalidad completa en 60 segundos

## Fuentes Soportadas

| Fuente | Formato | Que Captura |
|--------|---------|-------------|
| Instagram | Historias, reels, capturas de DMs | Comunicacion visual, arco narrativo, estilo de caption |
| YouTube | URL de video o transcripcion | Personalidad de formato largo, narrativa, momentos de vulnerabilidad |
| TikTok | URL de video o clips guardados | Energia de formato corto, tendencias en las que participa, sonidos que usa |
| WhatsApp | Exportacion de chat o capturas | Estilo real de mensajes, habitos de notas de voz, patrones de emojis |
| X / Twitter | Perfil o exportacion de tweets | Opiniones picantes, citas de tweets, estilo de ratio |
| Discord | Exportacion de chat (.json) | Personalidad en tiempo real en comunidad, dinamicas del servidor |
| Podcast | Transcripcion o audio | Personalidad sin filtro de formato largo, tangentes, opiniones reales |
| Grupo de Chat | Exportacion de texto de cualquier plataforma | Dinamicas multipersonales, su rol, sus relaciones |
| Descripcion Manual | Tus propias palabras | Todo lo que recuerdas de ella -- historias, impresiones, momentos |

## Instalacion

```bash
# OpenClaw
clawhub install realteamprinz/sister

# Hermes Agent
hermes skills install sister-skill

# Claude Code
cp -r sister-skill/ ~/.claude/skills/

# Python (para el pipeline de destilacion)
git clone https://github.com/realteamprinz/sister-skill.git
cd sister-skill
pip install -r requirements.txt
```

## Inicio Rapido

### Destilar desde YouTube

```bash
python distill.py --source youtube --url "https://youtube.com/watch?v=..." --name "Yuya"
```

### Destilar desde WhatsApp

```bash
python distill.py --source whatsapp --input capturas/ --name "comadre"
```

### Destilar desde grupo de chat

```bash
python distill.py --source groupchat --file chat_export.txt --names "Fer,Vane,Caro,Lupita"
```

### Hablar con tu hermana destilada

```bash
python interact.py --sister "Yuya"
```

Se inicia el modo interactivo -- hablale en su voz, su energia, su estilo emocional.

### Simulacion de grupo de chat

```bash
python groupchat.py --sisters "Fer,Vane,Caro,Lupita" --prompt "Le acabo de contestar el mensaje a mi ex"
```

Simula la reaccion completa del grupo -- cada persona responde en su personaje con diferente timing, diferente estilo, diferente rol.

## Ejemplos

### 1. Destilar Yuya

```bash
python distill.py --source youtube --url "https://youtube.com/watch?v=..." --name "Yuya"
```

> "Que diria Yuya sobre mi cita desastrosa?"
>
> "A ver a ver a ver. Osea... me estas diciendo que te hizo ir hasta el otro lado de la ciudad, llegaste toda arreglada, TODA, y el llego en pants? En PANTS? Amiga. No no no no no.
>
> Mira, yo siempre digo que uno puede saber mucho de una persona por como se presenta en la primera cita. Y este senor basicamente te dijo: 'no me importo lo suficiente como para ponerme un pantalon de verdad.'
>
> Siguiente. Literalmente siguiente. Y te haces una mascarilla esta noche porque te la mereces."

Yuya mezcla la calidez genuina con opiniones firmes. Su humor mexicano vive en la repeticion, en el drama escalonado, en hacerte sentir que tu situacion es un capitulo de telenovela pero con amor. Te aconseja mientras te consiente.

### 2. Destilar Lele Pons

```bash
python distill.py --source youtube --url "https://youtube.com/watch?v=..." --name "Lele Pons"
```

> "Deberia ir a esa fiesta esta noche?"
>
> "AMIGA. Ok escuchame. Yo una vez no queria ir a una fiesta y termine conociendo a mi futuro... bueno no futuro esposo pero futuro ALGO por dos semanas JAJAJA. El punto es que nunca sabes que va a pasar!
>
> Pero tambien si no quieres ir no vayas porque la ultima vez que fui obligada me quede dormida en el Uber de regreso y desperté en un municipio que ni conocia.
>
> Sabes que? Ve. Ponte algo lindo. Si esta aburrida me mandas un SOS y yo te llamo con una emergencia falsa. Eso si, lleva tu cargador porque la bateria SIEMPRE se muere en el peor momento."

Energia venezolana-americana a todo volumen. Cada historia tiene 4 giros argumentales y una leccion que puede o no tener sentido. Se rie de si misma antes de que tu puedas hacerlo. Cambios de idioma a media oracion sin avisar.

### 3. Destilar tu grupo de WhatsApp

```bash
python distill.py --source groupchat --file las_chicas.txt --names "Fer,Vane,Caro,Lupita"
```

> "Escriban la reaccion del grupo a: Me acaban de dar el ascenso"
>
> **Fer:** QUEEEE
> **Fer:** NO
> **Fer:** NOOOOO
> **Fer:** CALLATE AHORITA MISMO
> **Vane:** yo lo manifeste la semana pasada, literal prendiuna velita y todo no es broma
> **Caro:** [manda captura de sus notas donde escribio "le van a dar el ascenso" hace 2 semanas]
> **Fer:** SALIMOS EL SABADO
> **Fer:** NO ACEPTO EXCUSAS
> **Lupita:** esperen que paso
> **Vane:** Lupita lee arriba
> **Lupita:** ah
> **Lupita:** AHHHHH
> **Lupita:** VAMOOOOOS
> **Fer:** ya hice reservacion
> **Caro:** ...llevas 4 minutos
> **Fer:** y?

El skill aprende el rol y estilo de cada persona. Fer es el motor del hype. Vane manifiesta cosas. Caro es la callada que tiene las pruebas. Lupita llega 6 mensajes tarde y se pone al corriente en tiempo real. El chat se divide en 3 conversaciones simultaneas y a nadie le importa.

### 4. Destilar tu hermana real

```bash
python distill.py --source whatsapp --input capturas_hermana/ --name "mi hermana"
```

> "Que diria mi hermana sobre mi nuevo departamento?"
>
> "Ay esta bonito. Pero por que compraste esas cortinas. No es hate eh. Bueno si es un poquito de hate. Es que ese color no va con nada de lo que tienes.
>
> Mira te voy a mandar unas que vi en Liverpool que estan bien bonitas y no estan tan caras. Bueno si estan caras pero valen la pena.
>
> Ya comiste? Porque no vayas a andar de loca sin comer nada. Y cambia la chapa porque esa se ve que la abres con una tarjeta."

Tu hermana de verdad -- te critica y te cuida en la misma oracion. Te manda links que no pediste. Pregunta si ya comiste sin importar el tema. Tiene opiniones sobre tus cortinas que no se pidieron pero que probablemente tengan razon.

### 5. Destilar Kali Uchis

```bash
python distill.py --source youtube --url "https://youtube.com/watch?v=..." --name "Kali Uchis"
```

> "Mi situationship me esta ghosteando"
>
> "Baby, listen. If he wanted to, he would. That's it. That's the whole thing. No hay mas que analizar.
>
> I spent years trying to decode men's behavior como si fuera un examen and you know what I learned? Que cuando alguien te quiere, no tienes que adivinar. You just know. Es como una cancion -- when the melody is right, you don't have to force the harmony.
>
> So take that energy que le estas dando a el and put it into YOU. Write something. Create something. Ponte bonita para TI. And if he comes back? Cool. If he doesn't? Baby, you were always the prize."

Creatividad bilingue sin esfuerzo. Kali cambia entre ingles y espanol como respira -- no es una decision, es su naturaleza. Envuelve verdades duras en metaforas artisticas. Te hace sentir como la protagonista de un album que aun no se ha escrito.

## 8 Arquetipos de Hermanas

sister.skill reconoce diferentes tipos de hermanas:

| Arquetipo | Emoji | Descripcion | Ejemplo Famoso |
|-----------|-------|-------------|----------------|
| **La Terapeuta** | 🫂 | Sabe que te pasa antes de que lo digas. Hace la pregunta correcta en el momento correcto. | La amiga a la que todas acuden primero |
| **La Reina del Caos** | 💅 | Su vida es una telenovela y ella es la protagonista. Cada historia tiene 7 giros argumentales. | Lele Pons |
| **La Bomba de Verdades** | 💣 | Te dice que tu ex es basura mientras todavia estas llorando. Duele pero siempre tiene razon. | Alex Cooper |
| **La Reina del Hype** | 👑 | Piensa que tu peor selfie es material de DIOSA. Su energia podria encender una ciudad. | Bretman Rock |
| **La Oracula Silenciosa** | 🔮 | Casi nunca escribe, pero cuando lo hace le tomas captura. Sabiduria envuelta en silencio. | 李子柒 |
| **La Curadora de Memes** | 📲 | Se comunica unicamente a traves de contenido compartido. Manda un TikTok en vez de decir "te quiero." | Todos los grupos tienen una |
| **La Planificadora** | 📋 | Hizo una hoja de calculo para el viaje que mencionaste hace 30 segundos. Google Calendar es su lenguaje del amor. | La amiga que siempre reserva el restaurante |
| **La Reina Fantasma** | 👻 | Desaparece 3 semanas y luego suelta la actualizacion de vida mas grande que hayas escuchado. | Esa amiga. Tu sabes cual. |

## sister.skill vs brother.skill

| Dimension | sister.skill | brother.skill |
|-----------|-------------|---------------|
| **Comunicacion** | 47 mensajes seguidos, cada uno es una capa emocional diferente | 3 palabras. Tal vez un meme. |
| **Humor** | Autodespreciativo, observacional, narrativo, caotico -- a menudo todo a la vez | Basado en el roast, competitivo, fisico, callbacks |
| **Estilo de apoyo** | Pregunta "estas bien?" antes de responder la pregunta. Te manda mensajes de seguimiento 3 horas despues. | "Que mal bro. Quieres jugar algo?" |
| **Dinamica grupal** | Multiples conversaciones pasan al mismo tiempo. Alguien cambia el tema y a nadie le importa. | Una conversacion. Un tema. Se resuelve o se abandona. |
| **Conflicto** | Capturas enviadas en privado. "No estoy enojada, estoy decepcionada." Silencio que dice todo. | "Bro que fue eso." Pelea. Todo bien 10 minutos despues. |
| **Profundidad emocional** | "Estoy bien" significa 12 cosas. La puntuacion es todo un idioma. Lee entre cada linea. | "Estoy bien." Significa: estoy bien. O no estoy bien pero no vamos a hablar de eso. |
| **Estilo de mensajes** | Notas de voz, paredes de texto, reacciones como lenguaje, mandar captura sin ningun contexto | "jaja." "va." "nel." Meme. |

Ambos son validos. Ambos son amor. Diferentes sistemas operativos, misma familia.

## Arquitectura

```
Material Fuente             Pipeline de Destilacion         Perfil de Hermana
──────────────             ────────────────────────         ─────────────────
Posts de Instagram ──┐                                      ┌── Voz e Idioma
Historias          ──┤                                      ├── Inteligencia Emocional
Videos de YouTube  ──┤    ┌──────────────────┐              ├── Estilo de Humor
Clips de TikTok    ──┤    │ SisterDistiller  │              ├── Energia de Grupo
Exports de WhatsApp──┼──► │ ProfileBuilder   │ ──────────►  ├── Personalidad de Contenido
Posts de Twitter   ──┤    │ ArchetypeDetect  │              ├── La Capa No Dicha
Logs de Discord    ──┤    └──────────────────┘              ├── Arquetipo
Grupos de chat     ──┤                                      └── Relacion Contigo
Clips de podcast   ──┤                                         + Modo Interaccion
Tus palabras       ──┘
```

1. **Alimentalo con contenido** -- capturas, notas de voz, logs de chat, historias, descripciones
2. **SisterDistiller** procesa el material fuente y extrae senales crudas en todas las dimensiones
3. **ProfileBuilder** estructura los datos en siete dimensiones (voz, inteligencia emocional, humor, energia grupal, personalidad de contenido, la capa no dicha, relacion)
4. **ArchetypeDetect** clasifica a la hermana en uno de 8 arquetipos (o una mezcla)
5. **Perfil guardado** -- un documento vivo en `~/.sister-skill/sisters/[nombre]/` que se profundiza con cada nueva entrada
6. **Modo Interaccion** -- hablale a tu hermana en su voz, su estilo de mensajes, su frecuencia emocional

## Privacidad y Datos

- **Todos los datos se guardan localmente** en `~/.sister-skill/sisters/`
- **Sin sincronizacion en la nube.** Sin transmision externa. Cero datos salen de tu dispositivo.
- **Sin vigilancia.** El skill solo registra TUS descripciones y los materiales que TU proporcionas.
- **Tu controlas todo.** Elimina cualquier perfil de hermana borrando su carpeta.
- **Destilacion respetuosa.** Captura energia, humor e inteligencia emocional -- no informacion privada. Estos son patrones de personas reales. Tratalos con dignidad.

## Parte de la Familia

**Nivel diario:**
- [mom.skill](https://clawhub.ai/realteamprinz/mom) -- Copiloto de crianza para madres
- [dad.skill](https://clawhub.ai/realteamprinz/dad) -- Copiloto de crianza para padres
- [brother.skill](https://clawhub.ai/realteamprinz/brother) -- Destila a tus hermanos
- **sister.skill** -- Destila a tus hermanas *(estas aqui)*

**Nivel legado:**
- [mother.skill](https://clawhub.ai/realteamprinz/mother) -- Preserva la sabiduria de tu madre
- [father.skill](https://clawhub.ai/realteamprinz/father) -- Preserva el legado de tu padre
- [grandma.skill](https://clawhub.ai/realteamprinz/grandma) -- Sus historias y recetas
- [grandpa.skill](https://clawhub.ai/realteamprinz/grandpa) -- Sus historias y fortaleza

**Nivel mascotas:**
- [paw.skill](https://clawhub.ai/realteamprinz/paw) -- Destila el alma de tu mascota
- [dog.skill](https://clawhub.ai/realteamprinz/dog) -- Inteligencia canina
- [cat.skill](https://clawhub.ai/realteamprinz/cat) -- Inteligencia felina

**Nivel riqueza:**
- [midas.skill](https://clawhub.ai/realteamprinz/midas) -- Extrae sistemas de riqueza

**Nivel trabajo:**
- [colleague.skill](https://clawhub.ai/realteamprinz/colleague) -- Destila a tus companeros de trabajo

## Contribuir

1. Haz fork de este repo
2. Crea tu rama (`git checkout -b feature/nueva-fuente`)
3. Agrega tu procesador de fuente en `src/sources/`
4. Escribe pruebas en `tests/`
5. Envia un PR

Nuevos tipos de fuentes, mejor deteccion de arquetipos, mejoras multilenguaje y contribuciones de contexto cultural son bienvenidas.

## Licencia

Licencia MIT. Consulta [LICENSE](LICENSE) para detalles.

---

> *"Destilamos lo que el tiempo se lleva."*
>
> Hecho por [@realteamprinz](https://github.com/realteamprinz) | [PRINZCLAW](https://prinzclaw.ai)
