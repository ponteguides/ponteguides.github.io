# Contenido de la sección "Práctica" (juegos gratis) en los 3 idiomas.
# Cada juego: lista de ítems {q, ok, bad, why}. "ok" es la respuesta correcta.
# Revisar con Yani cualquier cambio lingüístico.

# --- Falsos amigos: palabra en portugués, ¿qué significa? (para quien aprende PT) ---
FA_PT = [  # (palabra PT, significado ES, trampa ES, significado EN, trampa EN)
 ("esquisito", "raro, extraño", "exquisito, delicioso", "strange, weird", "delicious"),
 ("polvo", "pulpo", "polvo (de tierra)", "octopus", "dust"),
 ("borracha", "goma de borrar", "mujer borracha", "rubber, eraser", "drunk woman"),
 ("apelido", "apodo", "apellido", "nickname", "surname"),
 ("cadeira", "silla", "cadera", "chair", "hip"),
 ("talher", "cubierto (para comer)", "taller", "piece of cutlery", "workshop"),
 ("largo", "ancho", "largo", "wide", "long"),
 ("rato", "ratón", "un rato", "mouse, rat", "a little while"),
 ("salsa", "perejil", "salsa", "parsley", "sauce"),
 ("propina", "soborno", "propina (para el mozo)", "bribe", "tip for the waiter"),
]
# --- Falsos amigos para brasileños: palabra en español, ¿qué significa? ---
FA_ES = [  # (palabra ES, significado PT, trampa PT)
 ("exquisito", "delicioso", "esquisito, estranho"),
 ("polvo", "pó, poeira", "polvo (animal)"),
 ("borracha", "bêbada", "borracha de apagar"),
 ("apellido", "sobrenome", "apelido"),
 ("cadera", "quadril", "cadeira"),
 ("taller", "oficina", "talher"),
 ("largo", "comprido", "largo"),
 ("rato", "um momento, um tempinho", "rato (animal)"),
 ("propina", "gorjeta", "propina, suborno"),
 ("embarazada", "grávida", "envergonhada"),
]
# --- ¿Cuál está bien? Portugués de Brasil (para quien aprende PT) ---
OK_PT = [  # (correcta, portuñol, por qué ES, por qué EN)
 ("Eu gosto de café.", "Me gosta o café.", "En portugués «gostar» se conjuga con la persona y lleva «de».", "In Portuguese «gostar» agrees with the person and takes «de»."),
 ("Tem muita gente aqui.", "Hay muita gente aqui.", "En Brasil, «hay» se dice «tem» (o «há», más formal).", "Brazilians say «tem» (or the more formal «há») for «there is»."),
 ("Eu estou no escritório.", "Eu estou em o escritório.", "«em + o» se contrae en «no».", "«em + o» always contracts to «no»."),
 ("Vou viajar amanhã.", "Vou a viajar amanhã.", "«Ir + infinitivo» va sin «a».", "«Ir + infinitive» takes no «a» in Portuguese."),
 ("Ela é muito bonita.", "Ela é mui bonita.", "Delante de adjetivos se usa «muito».", "Use «muito» before adjectives."),
 ("Faz calor hoje.", "Hace calor hoje.", "El verbo es «fazer»: «faz calor».", "The verb is «fazer»: «faz calor»."),
 ("A gente vai à praia.", "A gente vamos à praia.", "«A gente» va con el verbo en tercera persona del singular.", "«A gente» takes a third-person singular verb."),
 ("Obrigada pela ajuda.", "Obrigada por a ajuda.", "«por + a» se contrae en «pela».", "«por + a» contracts to «pela»."),
 ("Eu me chamo Ana.", "Eu me llamo Ana.", "«Llamar» en portugués es «chamar».", "Spanish «ll» often becomes «ch»: «chamar»."),
 ("Eu tenho uma pergunta.", "Eu tenho uma pregunta.", "Ojo con la r: «pergunta».", "Watch the r: «pergunta»."),
]
# --- ¿Cuál está bien? Español (para brasileños) ---
OK_ES = [  # (correcta, portunhol, por qué PT)
 ("Me gusta el café.", "Yo gusto del café.", "Em espanhol, «gustar» funciona ao contrário: o café «agrada» a mim."),
 ("Hay mucha gente aquí.", "Tiene mucha gente aquí.", "Para existência, o espanhol usa «hay», não «tiene»."),
 ("Estoy en la oficina.", "Estoy na oficina.", "Em espanhol não há contração: «en la»."),
 ("Voy a viajar mañana.", "Voy viajar mañana.", "«Ir + a + infinitivo»: o «a» é obrigatório."),
 ("Ella es muy bonita.", "Ella es mucho bonita.", "Antes de adjetivo se usa «muy»."),
 ("Hace calor hoy.", "Está calor hoy.", "Para o clima, o espanhol usa «hace»."),
 ("Tengo una pregunta.", "Tengo una pergunta.", "Em espanhol é «pregunta», com «re»."),
 ("Gracias por la ayuda.", "Gracias pela ayuda.", "«Por la» não se contrai em espanhol."),
 ("Me llamo Ana.", "Me chamo Ana.", "O «ch» do português costuma ser «ll» em espanhol: «llamar»."),
 ("Mañana voy a la playa.", "Mañana voy en la playa.", "Com verbos de movimento se usa «a»: «voy a la playa»."),
]

def games(lang):
    if lang == "es":
        return [
          dict(id="falsos", title="Falsos amigos del portugués", sub="¿Qué significa esta palabra en portugués?", ask="En portugués, «{q}» significa…",
               items=[dict(q=w, ok=a, bad=b, why=f"«{w}» en portugués es «{a}». Parece «{b}», pero no.") for w,a,b,_,_ in FA_PT]),
          dict(id="portunol", title="¿Portugués o portuñol?", sub="Elige la frase correcta en portugués de Brasil.", ask="¿Cuál es correcta?",
               items=[dict(q="", ok=a, bad=b, why=w) for a,b,w,_ in OK_PT]),
        ]
    if lang == "en":
        return [
          dict(id="falsos", title="Portuguese false friends", sub="Spanish speakers fall for these every time.", ask="In Portuguese, «{q}» means…",
               items=[dict(q=w, ok=a, bad=b, why=f"«{w}» means «{a}» in Portuguese, but Spanish makes you think «{b}».") for w,_,_,a,b in FA_PT]),
          dict(id="portunol", title="Portuguese or Portuñol?", sub="Pick the correct Brazilian Portuguese sentence.", ask="Which one is correct?",
               items=[dict(q="", ok=a, bad=b, why=w) for a,b,_,w in OK_PT]),
        ]
    return [
      dict(id="falsos", title="Falsos amigos do espanhol", sub="O que esta palavra significa em espanhol?", ask="Em espanhol, «{q}» significa…",
           items=[dict(q=w, ok=a, bad=b, why=f"«{w}» em espanhol é «{a}». Parece «{b}», mas não é.") for w,a,b in FA_ES]),
      dict(id="portunol", title="Espanhol ou portunhol?", sub="Escolha a frase correta em espanhol.", ask="Qual está correta?",
           items=[dict(q="", ok=a, bad=b, why=w) for a,b,w in OK_ES]),
    ]

UI = {
 "es": dict(path="es/practica/", h1="Practica gratis", lead="Dos juegos de 10 preguntas para hispanohablantes que aprenden portugués de Brasil. Sin registro.",
            title="Práctica gratis de portugués para hispanohablantes: falsos amigos y portuñol | Ponte Guides",
            desc="Juegos gratis para practicar portugués de Brasil desde el español: falsos amigos y frases en portuñol, con explicación de cada error.",
            right="¡Bien!", wrong="Casi.", next="Siguiente", again="Jugar de nuevo", score="Puntaje", of="de", best="Tu mejor marca", done="Terminaste",
            cta="¿Quieres todas las reglas, 40 falsos amigos y más de 90 ejercicios?", ctab="Ver la guía «Del español al portugués de Brasil»", ctah="../#guia-es", back="Volver a la tienda"),
 "en": dict(path="practice/", h1="Free practice", lead="Two 10-question games for English speakers who know Spanish and are learning Brazilian Portuguese. No sign-up.",
            title="Free Brazilian Portuguese practice for Spanish speakers: false friends and Portuñol | Ponte Guides",
            desc="Free games to practise Brazilian Portuguese from Spanish: false friends and Portuñol sentences, with an explanation for every mistake.",
            right="Right!", wrong="Not quite.", next="Next", again="Play again", score="Score", of="of", best="Your best", done="Done",
            cta="Want all the rules, 40 false friends and 90+ exercises?", ctab="See “From Spanish to Brazilian Portuguese”", ctah="../#guia-en", back="Back to the shop"),
 "pt": dict(path="pt/pratica/", h1="Pratique grátis", lead="Dois jogos de 10 perguntas para brasileiros que aprendem espanhol. Sem cadastro.",
            title="Prática grátis de espanhol para brasileiros: falsos amigos e portunhol | Ponte Guides",
            desc="Jogos grátis para praticar espanhol a partir do português: falsos amigos e frases em portunhol, com explicação de cada erro.",
            right="Isso!", wrong="Quase.", next="Próxima", again="Jogar de novo", score="Pontos", of="de", best="Seu recorde", done="Fim",
            cta="É professor de espanhol? Tenha 40 fichas prontas para imprimir.", ctab="Ver «Espanhol para brasileiros A1–A2»", ctah="../#pack-ele", back="Voltar à loja"),
}
