import streamlit as st
import plotly.graph_objects as go
import qrcode
from io import BytesIO

st.set_page_config(page_title="Ақылды өлке — Аранды", page_icon="🗺️", layout="wide")

APP_URL = "https://СЕНІҢ-STREAMLIT-СІЛТЕМЕҢ"

# Нүктелердің координаталары Word құжатындағы сұлба-картадан шамамен алынды.
# Қажет болса, нақты GPS координаталарымен кейін жаңартуға болады.
SITES = [
    {"id": 1, "name": "Сарт өлген көлі", "x": 60, "y": 39, "group": "Тарихи оқиғалар", "desc": "Шығыс бағыт (1 км). Жаңқожа батыр шайқасы.", "detail": "Бұл атау Жаңқожа батыр шайқасына қатысты тарихи оқиғамен байланыстырылады. Құжаттағы дерек бойынша нысан ауылдан шығыс бағытта шамамен 1 км жерде орналасқан.", "color": "#2676b8"},
    {"id": 2, "name": "Қазанбай шүңгілі", "x": 75, "y": 22, "group": "Кісі есімімен байланысты", "desc": "Тарихи көл. Қазақбай қарттың елді қорғауы.", "detail": "Құжатта тарихи көл ретінде берілген. Атаудың түсіндірмесі Қазақбай қарттың елді қорғауы туралы жергілікті әңгімемен байланыстырылған.", "color": "#2676b8"},
    {"id": 3, "name": "Тайжеткен", "x": 28, "y": 46, "group": "Тұрмыс және оқиғалық", "desc": "Солтүстік-батыс (2 км). Жылқы сағыншысы аңызы.", "detail": "Құжаттағы сипаттама бойынша нысан ауылдан солтүстік-батыс бағытта шамамен 2 км жерде. Атауға қатысты жылқы сағыншысы туралы аңыз берілген.", "color": "#a44a35"},
    {"id": 4, "name": "Сары ат сайған", "x": 36, "y": 64, "group": "Тұрмыс және оқиғалық", "desc": "Арандықыр жайлауы. Өтеген байдың жомарттығы.", "detail": "Арандықыр жайлауымен және Өтеген байдың жомарттығы туралы әңгімемен байланысты атау.", "color": "#a44a35"},
    {"id": 5, "name": "Өтеген шүңгілі", "x": 58, "y": 50, "group": "Кісі есімімен байланысты", "desc": "Тарихи су көзі. Өтеген есімді тұлға мекені.", "detail": "Құжатта тарихи су көзі ретінде сипатталған. Атауы Өтеген есімді тұлғаның мекенімен байланыстырылады.", "color": "#2676b8"},
    {"id": 6, "name": "Жақсыбай шүңгілі", "x": 44, "y": 17, "group": "Кісі есімімен байланысты", "desc": "Ежелгі құдық-арна. Жақсыбай есімімен аталған.", "detail": "Ежелгі құдық-арна ретінде көрсетілген. Атауы Жақсыбай есімімен байланысты.", "color": "#2676b8"},
    {"id": 7, "name": "Сарыкөл", "x": 22, "y": 22, "group": "Табиғи ерекшелік", "desc": "Табиғи гидроним. Суының ерекшелігіне сай аталған.", "detail": "Табиғи гидроним. Құжаттағы түсіндірме бойынша атау суының ерекшелігіне сәйкес қалыптасқан.", "color": "#2676b8"},
    {"id": 8, "name": "Социализм", "x": 61, "y": 12, "group": "Тарихи-әлеуметтік", "desc": "XX ғасырдағы қоғамдық-тарихи қоныс орны.", "detail": "XX ғасырдағы қоғамдық-тарихи кезеңмен байланысты қоныс орны ретінде сипатталған.", "color": "#a44a35"},
    {"id": 9, "name": "Естекбай", "x": 16, "y": 38, "group": "Кісі есімімен байланысты", "desc": "Антропотопоним. Байырғы шаруа қонысы.", "detail": "Антропотопоним, яғни адам есімімен байланысты жер атауы. Құжатта байырғы шаруа қонысы ретінде берілген.", "color": "#27865a"},
    {"id": 10, "name": "Таңқай", "x": 80, "y": 44, "group": "Табиғи және тарихи-географиялық", "desc": "Тарихи-географиялық күрделі топоним.", "detail": "Тарихи-географиялық күрделі топоним ретінде жіктелген. Толық этимологиялық түсіндірмесі зерттеу деректерімен толықтырылады.", "color": "#a58b24"},
    {"id": 11, "name": "Таңабай", "x": 68, "y": 12, "group": "Кісі есімімен байланысты", "desc": "Антропотопоним. Аранды қырындағы атау.", "detail": "Антропотопоним. Құжатта Аранды қырындағы атау ретінде сипатталған.", "color": "#27865a"},
    {"id": 12, "name": "Қараой", "x": 88, "y": 28, "group": "Табиғи ерекшелік", "desc": "Кең, үлкен ойпан жер бедерінің атауы.", "detail": "Жер бедерінің сипатына қатысты атау. Құжаттағы түсіндірмеде кең, үлкен ойпан жерді білдіретіні көрсетілген.", "color": "#a58b24"},
]

st.title("🗺️ «АҚЫЛДЫ ӨЛКЕ» — АРАНДЫ АУЫЛЫНЫҢ ИНТЕРАКТИВТІ КАРТАСЫ")
st.caption("Картадағы нүктені басыңыз немесе төмендегі тізімнен нысанды таңдаңыз. Координаталар бастапқы сұлба-картадан шамамен көшірілді.")

names = [s["name"] for s in SITES]
# QR-код арқылы келген нысанды анықтау
qr_site_id = st.query_params.get("site")

if qr_site_id:
    qr_site = next(
        (s for s in SITES if str(s["id"]) == str(qr_site_id)),
        None
    )
    if qr_site:
        st.session_state.selected_site = qr_site["name"]
if "selected_site" not in st.session_state:
    st.session_state.selected_site = names[0]

left, right = st.columns([1.8, 1])
with left:
    fig = go.Figure()
    # Бастапқы сұлбадағы бағыт сызықтарының жуық көрінісі
    fig.add_trace(go.Scatter(x=[12, 50, 88], y=[56, 34, 10], mode="lines", line=dict(color="#c9bea0", width=2), hoverinfo="skip", showlegend=False))
    fig.add_trace(go.Scatter(x=[12, 50, 88], y=[8, 34, 56], mode="lines", line=dict(color="#c9bea0", width=2), hoverinfo="skip", showlegend=False))
    fig.add_trace(go.Scatter(x=[50], y=[34], mode="markers+text", text=["АРАНДЫ\nАУЫЛЫ"], textposition="middle center", marker=dict(size=52, color="#e78b24", line=dict(color="#9b5b16", width=2)), textfont=dict(color="white", size=11), hoverinfo="skip", showlegend=False))
    fig.add_trace(go.Scatter(
        x=[s["x"] for s in SITES], y=[s["y"] for s in SITES],
        mode="markers+text", text=[f"{s['id']}. {s['name']}" for s in SITES],
        textposition="top center", customdata=[s["name"] for s in SITES],
        marker=dict(size=16, color=[s["color"] for s in SITES], line=dict(color="white", width=2)),
        hovertemplate="<b>%{customdata}</b><br>Мәліметті ашу үшін нүктені таңдаңыз<extra></extra>",
        showlegend=False
    ))
    fig.update_layout(height=610, margin=dict(l=10,r=10,t=20,b=20), plot_bgcolor="#fbf8ef", paper_bgcolor="#fbf8ef", clickmode="event+select", font=dict(family="Arial", color="#17365d"))
    fig.update_xaxes(range=[0,100], title="Шартты координата", showgrid=True, gridcolor="#e8e1d2", zeroline=False)
    fig.update_yaxes(range=[0,70], title="Шартты координата", showgrid=True, gridcolor="#e8e1d2", zeroline=False, scaleanchor="x", scaleratio=1)
    event = st.plotly_chart(fig, use_container_width=True, on_select="rerun", selection_mode="points", key="arandy_map")
    try:
        points = event.selection.points
        if points:
            idx = points[0].get("point_index", points[0].get("pointIndex"))
            if idx is not None and 0 <= idx < len(SITES):
                st.session_state.selected_site = SITES[idx]["name"]
    except Exception:
        pass

with right:
    st.subheader("📍 Нысанды таңдау")
    selected_name = st.selectbox("12 жер-су атауы", names, index=names.index(st.session_state.selected_site))
    st.session_state.selected_site = selected_name
    site = next(s for s in SITES if s["name"] == selected_name)
    st.markdown(f"### {site['id']}. {site['name']}")
    st.markdown(f"**Топтастырылуы:** {site['group']}")
    st.write(site["detail"])
    st.info(site["desc"])
        # Әр нысанға жеке QR-код
    qr_url = f"{APP_URL}?site={site['id']}"

    qr = qrcode.QRCode(box_size=8, border=3)
    qr.add_data(qr_url)
    qr.make(fit=True)

    qr_img = qr.make_image(
        fill_color="black",
        back_color="white"
    ).convert("RGB")

    bio = BytesIO()
    qr_img.save(bio, format="PNG")

    st.image(
        bio.getvalue(),
        caption=f"{site['name']} — QR арқылы мәлімет алу",
        width=180
    )
st.divider()
st.subheader("📚 Барлық 12 нысан")
cols = st.columns(3)
for i, s in enumerate(SITES):
    with cols[i % 3]:
        if st.button(f"{s['id']}. {s['name']}", key=f"site_{s['id']}", use_container_width=True):
            st.session_state.selected_site = s["name"]
            st.rerun()

st.caption("Ескерту: QR-кодтардың барлығы https://q.me-qr.com/njdb5e09 сілтемесін береді. Әр нысанға бөлек QR керек болса, жеке сілтемелерін беру қажет. Нысан координаталары сұлбадағы орналасуға сүйенген жуық мәндер.")
