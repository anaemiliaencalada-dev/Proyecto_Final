import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Diccionario para guardar los puntajes
puntajes = {}

# Diccionario para guardar la pregunta actual de cada usuario
preguntas_activas = {}

# Lista de preguntas
preguntas = [
    {
        "pregunta": "Apagar las luces cuando sales de una habitación ayuda a reducir las emisiones de carbono.",
        "respuesta": "verdadero",
        "explicacion": "Al consumir menos electricidad, disminuye la generación de energía y las emisiones de CO₂."
    },
    {
        "pregunta": "Dejar los cargadores conectados no consume electricidad.",
        "respuesta": "falso",
        "explicacion": "Muchos cargadores siguen consumiendo una pequeña cantidad de energía."
    },
    {
        "pregunta": "Caminar o usar bicicleta ayuda a disminuir la contaminación.",
        "respuesta": "verdadero",
        "explicacion": "Al no utilizar gasolina o diésel, se reducen las emisiones contaminantes."
    },
    {
        "pregunta": "Usar el automóvil para recorrer distancias muy cortas siempre es la mejor opción para el medio ambiente.",
        "respuesta": "falso",
        "explicacion": "Caminar o usar bicicleta es una alternativa más sostenible."
    },
    {
        "pregunta": "Reducir el uso de calefacción cuando no es necesaria ayuda al planeta.",
        "respuesta": "verdadero",
        "explicacion": "Se consume menos energía y se reducen las emisiones de gases de efecto invernadero."
    }
]


@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}")


@bot.command()
async def start(ctx):
    await ctx.send(
        "🌍 **¡Bienvenido a EcoBot!** 🌍\n\n"
        "Aprende sobre el impacto del consumo de electricidad, la calefacción y el transporte en el cambio climático.\n\n"
        "**📋 Comandos disponibles:**\n"
        "▶️ `!quiz` → Recibe una pregunta de Verdadero o Falso.\n"
        "✅ `!responder verdadero` → Responde 'Verdadero'.\n"
        "❌ `!responder falso` → Responde 'Falso'.\n"
        "🏆 `!puntaje` → Consulta tus puntos.\n\n"
        "🎯 **¿Cómo jugar?**\n"
        "1. Escribe `!quiz`.\n"
        "2. Lee la pregunta.\n"
        "3. Responde con `!responder verdadero` o `!responder falso`.\n"
        "4. Si aciertas, ganarás **10 puntos**.\n"
        "5. Usa `!puntaje` para ver tu progreso.\n\n"
        "🌱 ¡Diviértete aprendiendo y ayudando al planeta!"
    )


@bot.command()
async def quiz(ctx):

    if len(preguntas) < 5:
        await ctx.send("Debes tener al menos 5 preguntas.")
        return

    preguntas_del_dia = random.sample(preguntas, 5)

    preguntas_activas[ctx.author.id] = {
        "preguntas": preguntas_del_dia,
        "indice": 0,
        "correctas": 0
    }

    primera = preguntas_del_dia[0]

    await ctx.send(
        "🌍 **¡Comenzó tu reto diario!**\n\n"
        "Responderás 5 preguntas.\n\n"
        f"**Pregunta 1/5**\n\n"
        f"{primera['pregunta']}\n\n"
        "Responde con:\n"
        "`!responder verdadero`\n"
        "o\n"
        "`!responder falso`"
    )


@bot.command()
async def responder(ctx, respuesta):

    if ctx.author.id not in preguntas_activas:
        await ctx.send("Primero escribe `!quiz`.")
        return

    datos = preguntas_activas[ctx.author.id]

    pregunta = datos["preguntas"][datos["indice"]]

    if respuesta.lower() == pregunta["respuesta"]:

        datos["correctas"] += 1

        if ctx.author.id not in puntajes:
            puntajes[ctx.author.id] = 0

        puntajes[ctx.author.id] += 10

        await ctx.send("✅ ¡Correcto! +10 puntos.")

    else:

        await ctx.send(
            f"❌ Incorrecto.\n"
            f"La respuesta correcta era **{pregunta['respuesta']}**.\n"
            f"{pregunta['explicacion']}"
        )

    datos["indice"] += 1

    if datos["indice"] < 5:

        siguiente = datos["preguntas"][datos["indice"]]

        await ctx.send(
            f"🌍 **Pregunta {datos['indice']+1}/5**\n\n"
            f"{siguiente['pregunta']}\n\n"
            f"Responde con:\n"
            f"`!responder verdadero`\n"
            f"o\n"
            f"`!responder falso`"
        )

    else:

        await ctx.send(
            f"🎉 **¡Terminaste el reto diario!**\n\n"
            f"✅ Correctas: {datos['correctas']}/5\n"
            f"🏆 Puntaje obtenido: {datos['correctas']*10} puntos\n\n"
            f"🌱 ¡Vuelve mañana para un nuevo reto!"
        )

        del preguntas_activas[ctx.author.id]


@bot.command()
async def puntaje(ctx):

    puntos = puntajes.get(ctx.author.id, 0)

    await ctx.send(f"🏆 {ctx.author.mention}, tienes **{puntos} puntos**.")

bot.run("token")
