import streamlit as st
import time

# --- CONFIGURACIÓN DE LA PÁGINA (LO VISUAL DEL NIVEL 3) ---
st.set_page_config(page_title="FELIZ CUMPLEAÑOSSS MI VIDA HERMOSAAAA", page_icon="❤️")

# 💖 CÓDIGO ESPECIAL PARA LA LLUVIA DE CORAZONES 💖
# (Esto es como el maquillaje de tu página)
custom_css = """
<style>
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #a2c2e1 0%, #1c3d5a 100%);
        color: #f0f8ff;
    }

    div.stButton > button {
       background-color: #1a2a6c;
       color: white;
       border-radius: 20px;
       border: 2px solid #ffffff;
       width: 100%;

   }

    @keyframes heart {
        0% { transform: translateY(-10%) rotate(0deg); opacity: 0; }
        50% { opacity: 1; }
        100% { transform: translateY(110vh) rotate(360deg); opacity: 0; }
    }
    .heart {
        position: fixed; top: -10%; font-size: 1.5rem; color: #00e5ff;
        animation: heart 10s linear infinite;
    }
    .h1 { left: 10%; animation-delay: 0s; } .h2 { left: 30%; animation-delay: 2s; }
    .h3 { left: 50%; animation-delay: 4s; } .h4 { left: 70%; animation-delay: 6s; }
    .h5 { left: 90%; animation-delay: 8s; }
</style>
<div class="heart h1">❤️</div><div class="heart h2">💖</div><div class="heart h3">💝</div>
<div class="heart h4">💗</div><div class="heart h5">💓</div>
"""
st.markdown(custom_css, unsafe_allow_html=True) #

st.title("🎂FELICIDADES MIAMORRRR😽😽")

# --- INICIALIZAR EL "CEREBRO" (STATE) PARA RECORDAR RESPUESTAS ---
# Esto es vital en Streamlit para quizzes interactivos
if 'pregunta_actual' not in st.session_state:
    st.session_state.pregunta_actual = 1

# --- PREGUNTA 1 (COMO EL CAJERO O EL PIN) ---
if st.session_state.pregunta_actual == 1:
    respuesta1 = st.text_input("*1. antes de darte tu regalo quiero que respondas esto: en que salon fue nuestro primer beso 💞?*", key="p1")
    
    if st.button("Siguiente ->", key="b1"):
        if "en el de quimica" in respuesta1.lower(): #
            st.success("ESOOO, me alegra que te acuerdesss🥳", icon="✅")
            st.session_state.pregunta_actual = 2
            time.sleep(1) #
            st.rerun() #
        else:
            st.error("noi, piensa piensa, ese dia andaba muy felizz, hasta dijo eso tania🤔", icon="❌")

# --- PREGUNTA 2 ---
elif st.session_state.pregunta_actual == 2:
    respuesta2 = st.text_input("*2. ahora esta, quien era el personaje que tenia apenas 307 añitos?*", key="p2")
    
    if st.button("Siguiente ->", key="b2"):
        if "heimerdinger" in respuesta2.lower(): #
            st.success("ese mero, q integilente eres😍", icon="✅")
            st.session_state.pregunta_actual = 3
            time.sleep(1) #
            st.rerun() #
        else:
            st.error("como q no es, a ver prueba con ¨h¨🤔", icon="❌")

# --- PREGUNTA 3 (ÚLTIMA VALIDACIÓN) ---
elif st.session_state.pregunta_actual == 3:
    respuesta3 = st.text_input("*3.y por ultima esta que es muy importante, eres mi femvoi?*", key="p3") #
    
    if st.button("Siguiente ->", key="b3"):
        if "ti" in respuesta3.lower(): # Supongamos que son 18 meses
            st.session_state.pregunta_actual = 4
            st.rerun() #
        else:
            st.error("porq no😭, q te cuesta poner un ¨ti¨", icon="❌")

# --- EL REGALO FINAL (NIVEL 3 LOGRADO CON EXCEPCIÓN) ---
elif st.session_state.pregunta_actual == 4:
    # Mostramos los efectos visuales más pro
    st.snow()
    
    st.header("🎉 FELICIDADES MI SOLECITO HERMOSO, DESBLOQUEASTE TU REGALOOOO")
    
    st.markdown("""
        <div style="background-color:#1c3d5a; padding: 30px; border-radius: 20px; border: 3px dashed #ffffff; text-align: center;">
            <h1 style="color: white; font-size: 4rem;">TE AMO MUCHIOOO MI MUJERSOTA HERMOSA</h1>
            <p style="font-size: 20px; color: white;">
                Hoy es un día muy especial, porque nació la persona que más amo en este mundo o sea tú. Y aunque no pueda estar contigo, te mando un abrazo y un besote por bluetooth🔥.

Quiero empezar este mensaje diciéndote FELIZ CUMPLEAÑOS MI VIDAAAAA. No sabes lo agradecido que estoy con la vida por haberte puesto en mi camino. Desde que llegaste, todo es más bonito, más alegre y más especial. Eres esa persona que con solo una sonrisa puede cambiar mi día por completo.

Me encanta todo de ti tu forma de ser, tu manera de pensar, tu risa, tus ojos todo. Pero más que nada, amo la forma en la que me haces sentir. A tu lado me siento tranquilo feliz,  completo y básicamente eres mi lugar seguro🥺.

Hoy quiero que recuerdes lo increíble que eres. Eres fuerte, inteligente, herrrrmosa, muy pro, preciosa, bellísima, la chiava más guapota de todas. Nunca dudes de lo mucho que vales, porque eres una persona que merece todo lo bonito de este mundo 🌎.

Y aunque hoy celebramos tu cumpleaños, yo celebro el tenerte en mi vida todos los días💞.

Deseo que este nuevo año en tu vida esté lleno de felicidad, sueños cumplidos, metas alcanzadas y momentos inolvidables y si la vida nos lo permite, yo pueda estar contigo en cada uno de ellos, porque sinceramente te amo demasiado, amo tu cabello ondulado como las olas del mar, rizado cómo un árbol o lacio como la calma que me da tenerte conmigo, amo tu hermoso rostro, amo todo tu cuerpo. También amo como eres cómo persona, eres la perfección hecha persona en serio.

TE AMO MUCHSISISISIMO MI SOLECITO HERMOSO, PERDÓN SI NO PUEDO ESTAR EN PERSONA CONTIGO, PERO ESO NO IMPEDIRÁ QUE TE FELICITE.
        </p>
 </div>
  """, unsafe_allow_html=True)
    st.image("foto.jpeg", use_container_width=True)
    st.markdown("<p style='text-align: center; color: white; font-style: italic;'>✨ TE AMO DEMASIADOOO ✨</p>", unsafe_allow_html=True)
    st.balloons()