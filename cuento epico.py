import streamlit as st

class CuentoApp:

    def generar_cuento(self, nombre, escenario, personaje):

        cuento = f"""
📖 LA LEYENDA DE {nombre.upper()} EN {escenario.upper()}

Capítulo 1: El comienzo

En el misterioso mundo de {escenario}, vivía un joven llamado {nombre}. 
Desde pequeño, {nombre} sentía que su vida estaba destinada a algo mucho más grande que la rutina diaria.

Cada día, {nombre} exploraba los alrededores de {escenario}, observando luces extrañas en el cielo y escuchando historias antiguas que nadie creía.

Pero {nombre} sí creía.

---

Capítulo 2: El descubrimiento

Una mañana, {nombre} decidió adentrarse más profundo que nunca en {escenario}.

Mientras caminaba, {nombre} escuchó una voz pidiendo ayuda.

Siguiendo el sonido, {nombre} encontró a un {personaje} atrapado dentro de una estructura brillante.

El {personaje} miró a {nombre} y dijo:

—“Solo tú puedes ayudarme.”

{nombre} dudó por un momento… pero decidió ayudarlo.

Con esfuerzo, {nombre} liberó al {personaje}, y en ese instante, algo extraño ocurrió:
el cielo de {escenario} se abrió en luces doradas.

---

Capítulo 3: El vínculo

El {personaje} no era una criatura común. Era un guardián antiguo de {escenario}.

El {personaje} le reveló a {nombre} que el equilibrio del mundo estaba en peligro.

Desde ese momento, {nombre} y el {personaje} formaron una alianza.

Juntos comenzaron a viajar por todo {escenario}.

{nombre} aprendió habilidades nuevas, enfrentó peligros y descubrió secretos ocultos.

---

Capítulo 4: La amenaza

Pero no todo era paz.

Una sombra oscura comenzó a expandirse por {escenario}.

La energía del lugar estaba desapareciendo lentamente.

El {personaje} explicó a {nombre} que una fuerza antigua estaba despertando.

Y solo {nombre} tenía la capacidad de detenerla.

---

Capítulo 5: El entrenamiento

Durante días, {nombre} entrenó junto al {personaje}.

{nombre} aprendió a resistir el miedo, a pensar rápido y a confiar en sí mismo.

Cada prueba hacía a {nombre} más fuerte.

El {personaje} observaba con orgullo cómo {nombre} evolucionaba.

---

Capítulo 6: El viaje final

Finalmente, {nombre} y el {personaje} llegaron al centro oscuro de {escenario}.

El aire era pesado. Todo estaba en silencio.

{nombre} sintió miedo… pero no se detuvo.

---

Capítulo 7: La batalla

La oscuridad tomó forma frente a {nombre}.

Era enorme, peligrosa y parecía imposible de derrotar.

Pero {nombre} recordó todo lo aprendido.

Con ayuda del {personaje}, {nombre} enfrentó la oscuridad.

La batalla fue intensa.

El mundo entero de {escenario} temblaba.

---

Capítulo 8: La victoria

Con un último esfuerzo, {nombre} liberó toda su energía.

La oscuridad desapareció.

La luz volvió a {escenario}.

El {personaje} sonrió y dijo:

—“Lo lograste, {nombre}.”

---

Capítulo 9: El regreso

{nombre} regresó a su hogar cambiado para siempre.

Ya no era el mismo.

Ahora {nombre} entendía que dentro de cada persona existe un héroe esperando despertar.

---

Epílogo

La historia de {nombre} en {escenario} fue contada por generaciones.

Y el {personaje} siempre recordará al joven que salvó su mundo.
"""

        return cuento


    def run(self):

        st.title("📚 CUENTO ÉPICO ULTRA LARGO")

        nombre = st.text_input("Nombre del protagonista")
        escenario = st.selectbox("Escenario", ["selva", "espacio", "castillo", "océano", "reino mágico", "ciudad perdida"])
        personaje = st.selectbox("Personaje", ["dragón", "robot", "princesa", "pirata", "espíritu guardián", "criatura antigua"])

        if st.button("🔥 Generar mega cuento"):

            if not nombre.strip():
                st.error("Escribe el nombre del protagonista")
                return

            cuento = self.generar_cuento(nombre, escenario, personaje)

            st.subheader(f"📖 Leyenda de {nombre}")
            st.write(cuento)


app = CuentoApp()
app.run()