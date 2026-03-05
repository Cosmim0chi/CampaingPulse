# ==============================================================
# FICHIER : app_web.py
# LANCEMENT : streamlit run app_web.py
# ==============================================================

import streamlit as st
import json
import os
import csv
from datetime import datetime
import uuid

# ── Configuration de la page ───────────────────────────────────
st.set_page_config(
    page_title="CampaignPulse – Salt & Sesame",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Style CSS personnalisé ─────────────────────────────────────
st.markdown("""
<style>
    /* Fond général */
    .stApp { background-color: #1a1a2e; color: #eaeaea; }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #16213e;
    }

    /* Titres */
    h1, h2, h3 { color: #e94560 !important; }

    /* Boutons */
    .stButton > button {
        background-color: #e94560;
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: bold;
        padding: 8px 20px;
    }
    .stButton > button:hover {
        background-color: #c73652;
        color: white;
    }

    /* Badges statut */
    .badge-active    { background:#0d3320; color:#4ecca3;
                       padding:4px 12px; border-radius:20px;
                       font-weight:bold; display:inline-block; }
    .badge-brouillon { background:#2a2a3a; color:#a0a0b0;
                       padding:4px 12px; border-radius:20px;
                       font-weight:bold; display:inline-block; }
    .badge-pausee    { background:#3a2a00; color:#f5a623;
                       padding:4px 12px; border-radius:20px;
                       font-weight:bold; display:inline-block; }
    .badge-terminee  { background:#3a0d15; color:#e94560;
                       padding:4px 12px; border-radius:20px;
                       font-weight:bold; display:inline-block; }

    /* Cartes */
    .carte {
        background-color: #0f3460;
        border-radius: 12px;
        padding: 16px;
        margin: 8px 0;
    }

    /* Inputs */
    .stTextInput > div > input,
    .stNumberInput > div > input,
    .stSelectbox > div { color: #eaeaea !important; }

    /* Metric */
    [data-testid="metric-container"] {
        background-color: #0f3460;
        border-radius: 10px;
        padding: 12px;
    }
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# DONNÉES – chargement / sauvegarde JSON
# ══════════════════════════════════════════════════════════════

FICHIER = "data.json"

CANAUX  = ["Email","Réseaux Sociaux","SEA / Google Ads","Affiliation","SMS"]
STATUTS = ["Brouillon","Active","Pausée","Terminée"]
TYPES_KPI = ["Impressions","Clics","Conversions","CTR (%)","CPC (€)","ROI (%)"]

STATUT_ICONE = {
    "Active":    "🟢",
    "Brouillon": "⚪",
    "Pausée":    "🟡",
    "Terminée":  "🔴",
}
STATUT_BADGE = {
    "Active":    "badge-active",
    "Brouillon": "badge-brouillon",
    "Pausée":    "badge-pausee",
    "Terminée":  "badge-terminee",
}


def charger_data():
    if not os.path.exists(FICHIER):
        return _demo_data()
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return _demo_data()


def sauvegarder_data(data):
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def _demo_data():
    c1_id = str(uuid.uuid4())[:8]
    c2_id = str(uuid.uuid4())[:8]
    c3_id = str(uuid.uuid4())[:8]
    c4_id = str(uuid.uuid4())[:8]
    data = {
        "campagnes": [
            {"id": c1_id, "nom": "Lancement Été 2024",
             "canal": "Email", "budget": 2500,
             "date_debut": "2024-06-01", "date_fin": "2024-08-31",
             "objectif": "Ventes +20%", "statut": "Terminée",
             "date_creation": "2024-05-01 10:00"},
            {"id": c2_id, "nom": "Black Friday Google Ads",
             "canal": "SEA / Google Ads", "budget": 5000,
             "date_debut": "2024-11-20", "date_fin": "2024-11-30",
             "objectif": "Max conversions", "statut": "Terminée",
             "date_creation": "2024-11-01 09:00"},
            {"id": c3_id, "nom": "Awareness Instagram Q1",
             "canal": "Réseaux Sociaux", "budget": 1200,
             "date_debut": "2025-01-01", "date_fin": "2025-03-31",
             "objectif": "50K impressions", "statut": "Active",
             "date_creation": "2024-12-15 14:00"},
            {"id": c4_id, "nom": "Retargeting Clients",
             "canal": "Affiliation", "budget": 800,
             "date_debut": "2025-02-01", "date_fin": "2025-04-30",
             "objectif": "ROI > 300%", "statut": "Active",
             "date_creation": "2025-01-20 11:00"},
        ],
        "kpis": [
            {"id": str(uuid.uuid4())[:8], "campagne_id": c1_id,
             "type_kpi": "Impressions", "valeur": 45000, "periode": "Semaine 1"},
            {"id": str(uuid.uuid4())[:8], "campagne_id": c1_id,
             "type_kpi": "Clics", "valeur": 3200, "periode": "Semaine 1"},
            {"id": str(uuid.uuid4())[:8], "campagne_id": c2_id,
             "type_kpi": "Conversions", "valeur": 890, "periode": "Black Friday"},
            {"id": str(uuid.uuid4())[:8], "campagne_id": c2_id,
             "type_kpi": "ROI (%)", "valeur": 420, "periode": "Black Friday"},
            {"id": str(uuid.uuid4())[:8], "campagne_id": c3_id,
             "type_kpi": "Impressions", "valeur": 18000, "periode": "Janvier"},
            {"id": str(uuid.uuid4())[:8], "campagne_id": c4_id,
             "type_kpi": "ROI (%)", "valeur": 280, "periode": "Février"},
        ]
    }
    sauvegarder_data(data)
    return data


# ══════════════════════════════════════════════════════════════
# INITIALISATION SESSION
# ══════════════════════════════════════════════════════════════

if "data" not in st.session_state:
    st.session_state.data = charger_data()

if "page" not in st.session_state:
    st.session_state.page = "dashboard"

if "campagne_sel" not in st.session_state:
    st.session_state.campagne_sel = None


def data():
    return st.session_state.data

def sauver():
    sauvegarder_data(st.session_state.data)


# ══════════════════════════════════════════════════════════════
# SIDEBAR – Navigation
# ══════════════════════════════════════════════════════════════

with st.sidebar:
    # Logo Salt & Sesame
    st.markdown("""
    <div style='text-align:center; padding: 10px 0 20px 0;'>
        <div style='font-size:48px;'>🧂</div>
        <div style='font-family:Georgia; font-size:20px;
                    font-style:italic; font-weight:bold;
                    color:#e8b84b;'>Salt & Sesame</div>
        <div style='font-size:11px; color:#fecfef;
                    letter-spacing:2px;'>✦ digital marketing studio ✦</div>
    </div>
    <hr style='border-color:#e94560; margin-bottom:20px;'/>
    """, unsafe_allow_html=True)

    st.markdown("### ⚡ CampaignPulse")

    # Menu navigation
    pages = {
        "dashboard":  "🏠  Tableau de Bord",
        "campagnes":  "📋  Campagnes",
        "nouvelle":   "➕  Nouvelle Campagne",
        "kpis":       "📈  KPIs",
        "rapport":    "📊  Rapport",
        "export":     "💾  Export CSV",
    }
    for cle, label in pages.items():
        if st.button(label, key=f"nav_{cle}", use_container_width=True):
            st.session_state.page = cle
            st.rerun()

    st.markdown("---")

    # Stats rapides sidebar
    campagnes = data()["campagnes"]
    actives   = len([c for c in campagnes if c["statut"] == "Active"])
    st.markdown(f"""
    <div style='font-size:12px; color:#a0a0b0;'>
        📊 {len(campagnes)} campagnes &nbsp;|&nbsp; 🟢 {actives} actives
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# PAGE : TABLEAU DE BORD
# ══════════════════════════════════════════════════════════════

def page_dashboard():
    st.title("🏠 Tableau de Bord")

    campagnes = data()["campagnes"]
    kpis      = data()["kpis"]

    if not campagnes:
        st.info("Aucune campagne. Créez-en une !")
        return

    # Métriques principales
    col1, col2, col3, col4 = st.columns(4)
    total   = len(campagnes)
    actives = len([c for c in campagnes if c["statut"] == "Active"])
    budget  = sum(c["budget"] for c in campagnes)
    nb_kpis = len(kpis)

    col1.metric("📊 Campagnes",  total)
    col2.metric("🟢 Actives",    actives)
    col3.metric("💶 Budget Total", f"{budget:,.0f} €")
    col4.metric("📈 KPIs",       nb_kpis)

    st.markdown("---")

    # Répartition par statut
    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown("### 📌 Répartition par statut")
        for statut in STATUTS:
            nb    = len([c for c in campagnes if c["statut"] == statut])
            pct   = int(nb / total * 100) if total else 0
            icone = STATUT_ICONE.get(statut, "•")
            st.markdown(f"{icone} **{statut}** — {nb} campagne(s) ({pct}%)")
            st.progress(pct / 100)

    with col_b:
        st.markdown("### 💰 Budget par canal")
        par_canal = {}
        for c in campagnes:
            par_canal[c["canal"]] = par_canal.get(c["canal"], 0) + c["budget"]
        budget_max = max(par_canal.values()) if par_canal else 1
        for canal, bgt in sorted(par_canal.items(),
                                  key=lambda x: x[1], reverse=True):
            pct = int(bgt / budget_max * 100)
            st.markdown(f"📡 **{canal}** — {bgt:,.0f} €")
            st.progress(pct / 100)

    st.markdown("---")

    # Dernières campagnes
    st.markdown("### 🕐 Campagnes récentes")
    for c in campagnes[-3:][::-1]:
        icone = STATUT_ICONE.get(c["statut"], "•")
        badge = STATUT_BADGE.get(c["statut"], "")
        st.markdown(f"""
        <div class='carte'>
            <b>{icone} {c['nom']}</b>
            &nbsp;&nbsp;
            <span class='{badge}'>{c['statut']}</span>
            &nbsp;&nbsp;
            <span style='color:#a0a0b0; font-size:13px;'>
                {c['canal']} &nbsp;|&nbsp; {c['budget']:,.0f} €
            </span>
        </div>
        """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# PAGE : LISTE CAMPAGNES
# ══════════════════════════════════════════════════════════════

def page_campagnes():
    st.title("📋 Campagnes")

    campagnes = data()["campagnes"]

    # Recherche + filtre
    col1, col2 = st.columns([3, 1])
    with col1:
        recherche = st.text_input("🔍 Rechercher", placeholder="Nom, canal, objectif...")
    with col2:
        filtre = st.selectbox("Filtrer", ["Tous"] + STATUTS)

    # Appliquer filtres
    resultats = campagnes
    if filtre != "Tous":
        resultats = [c for c in resultats if c["statut"] == filtre]
    if recherche:
        mot = recherche.lower()
        resultats = [c for c in resultats
                     if mot in c["nom"].lower()
                     or mot in c["canal"].lower()
                     or mot in c.get("objectif", "").lower()]

    st.markdown(f"**{len(resultats)} campagne(s) trouvée(s)**")
    st.markdown("---")

    if not resultats:
        st.warning("Aucune campagne trouvée.")
        return

    for c in resultats:
        icone = STATUT_ICONE.get(c["statut"], "•")
        badge = STATUT_BADGE.get(c["statut"], "")

        with st.expander(f"{icone}  {c['nom']}  —  {c['canal']}  —  {c['budget']:,.0f} €"):
            col1, col2, col3 = st.columns(3)
            col1.markdown(f"**ID :** `{c['id']}`")
            col1.markdown(f"**Canal :** {c['canal']}")
            col1.markdown(f"**Budget :** {c['budget']:,.2f} €")
            col2.markdown(f"**Début :** {c['date_debut']}")
            col2.markdown(f"**Fin :** {c['date_fin']}")
            col2.markdown(f"**Créée le :** {c['date_creation']}")
            col3.markdown(f"**Objectif :** {c.get('objectif','—')}")
            col3.markdown(f"**Statut :**")
            col3.markdown(
                f"<span class='{badge}'>{icone} {c['statut']}</span>",
                unsafe_allow_html=True
            )

            # Changer statut
            st.markdown("**Changer le statut :**")
            cols_statut = st.columns(4)
            for i, s in enumerate(STATUTS):
                if cols_statut[i].button(
                    f"{STATUT_ICONE.get(s,'')} {s}",
                    key=f"statut_{c['id']}_{s}"
                ):
                    c["statut"] = s
                    sauver()
                    st.success(f"Statut changé : {s}")
                    st.rerun()

            col_btn1, col_btn2, col_btn3 = st.columns(3)

            # Dupliquer
            if col_btn1.button("📋 Dupliquer", key=f"dup_{c['id']}"):
                copie = dict(c)
                copie["id"]  = str(uuid.uuid4())[:8]
                copie["nom"] = f"Copie – {c['nom']}"
                copie["statut"] = "Brouillon"
                copie["date_creation"] = datetime.now().strftime("%Y-%m-%d %H:%M")
                data()["campagnes"].append(copie)
                sauver()
                st.success("Campagne dupliquée !")
                st.rerun()

            # Supprimer
            if col_btn3.button("🗑️ Supprimer", key=f"del_{c['id']}"):
                data()["campagnes"] = [
                    x for x in data()["campagnes"] if x["id"] != c["id"]
                ]
                data()["kpis"] = [
                    k for k in data()["kpis"] if k["campagne_id"] != c["id"]
                ]
                sauver()
                st.success("Campagne supprimée.")
                st.rerun()


# ══════════════════════════════════════════════════════════════
# PAGE : NOUVELLE CAMPAGNE
# ══════════════════════════════════════════════════════════════

def page_nouvelle_campagne():
    st.title("➕ Nouvelle Campagne")

    with st.form("form_campagne"):
        col1, col2 = st.columns(2)
        with col1:
            nom        = st.text_input("Nom de la campagne *")
            canal      = st.selectbox("Canal marketing *", CANAUX)
            budget     = st.number_input("Budget (€) *", min_value=0.0, step=100.0)
        with col2:
            date_debut = st.text_input("Date début (AAAA-MM-JJ)")
            date_fin   = st.text_input("Date fin   (AAAA-MM-JJ)")
            statut     = st.selectbox("Statut", STATUTS)
        objectif = st.text_input("Objectif")

        soumis = st.form_submit_button("✅ Créer la campagne",
                                        use_container_width=True)

    if soumis:
        if not nom.strip():
            st.error("Le nom est obligatoire.")
        else:
            nouvelle = {
                "id":            str(uuid.uuid4())[:8],
                "nom":           nom,
                "canal":         canal,
                "budget":        budget,
                "date_debut":    date_debut,
                "date_fin":      date_fin,
                "objectif":      objectif,
                "statut":        statut,
                "date_creation": datetime.now().strftime("%Y-%m-%d %H:%M"),
            }
            data()["campagnes"].append(nouvelle)
            sauver()
            st.success(f"✅ Campagne « {nom} » créée avec succès !")
            st.balloons()


# ══════════════════════════════════════════════════════════════
# PAGE : KPIs
# ══════════════════════════════════════════════════════════════

def page_kpis():
    st.title("📈 KPIs")

    campagnes = data()["campagnes"]
    if not campagnes:
        st.warning("Aucune campagne disponible.")
        return

    noms = [c["nom"] for c in campagnes]
    choix = st.selectbox("Sélectionner une campagne", noms)
    camp  = next(c for c in campagnes if c["nom"] == choix)

    st.markdown(f"**Campagne :** {camp['nom']}  |  "
                f"**Canal :** {camp['canal']}  |  "
                f"**Budget :** {camp['budget']:,.0f} €")
    st.markdown("---")

    # Ajouter KPI
    st.markdown("### Ajouter un KPI")
    with st.form("form_kpi"):
        col1, col2, col3 = st.columns(3)
        type_kpi = col1.selectbox("Type", TYPES_KPI)
        valeur   = col2.number_input("Valeur", min_value=0.0, step=1.0)
        periode  = col3.text_input("Période (ex: Semaine 1)")
        ajouter  = st.form_submit_button("➕ Ajouter", use_container_width=True)

    if ajouter:
        if not periode.strip():
            st.error("La période est obligatoire.")
        else:
            nouveau_kpi = {
                "id":          str(uuid.uuid4())[:8],
                "campagne_id": camp["id"],
                "type_kpi":    type_kpi,
                "valeur":      valeur,
                "periode":     periode,
            }
            data()["kpis"].append(nouveau_kpi)
            sauver()
            st.success("KPI ajouté !")
            st.rerun()

    # Liste KPIs
    kpis_camp = [k for k in data()["kpis"] if k["campagne_id"] == camp["id"]]
    st.markdown(f"### KPIs de cette campagne ({len(kpis_camp)})")

    if not kpis_camp:
        st.info("Aucun KPI enregistré pour cette campagne.")
    else:
        for k in kpis_camp:
            col1, col2, col3, col4 = st.columns([2, 2, 2, 1])
            col1.markdown(f"**{k['type_kpi']}**")
            col2.markdown(f"{k['valeur']}")
            col3.markdown(f"_{k['periode']}_")
            if col4.button("🗑️", key=f"delkpi_{k['id']}"):
                data()["kpis"] = [x for x in data()["kpis"] if x["id"] != k["id"]]
                sauver()
                st.rerun()


# ══════════════════════════════════════════════════════════════
# PAGE : RAPPORT
# ══════════════════════════════════════════════════════════════

def page_rapport():
    st.title("📊 Rapport Global")

    campagnes = data()["campagnes"]
    kpis      = data()["kpis"]

    if not campagnes:
        st.warning("Aucune donnée disponible.")
        return

    budgets = [c["budget"] for c in campagnes]

    col1, col2, col3 = st.columns(3)
    col1.metric("💶 Budget moyen",   f"{sum(budgets)/len(budgets):,.0f} €")
    col2.metric("⬆️ Budget max",     f"{max(budgets):,.0f} €")
    col3.metric("⬇️ Budget min",     f"{min(budgets):,.0f} €")

    st.markdown("---")

    # Meilleur ROI
    meilleur_roi = None
    meilleur_val = -1
    for k in kpis:
        if k["type_kpi"] == "ROI (%)" and k["valeur"] > meilleur_val:
            meilleur_val = k["valeur"]
            camp = next((c for c in campagnes
                         if c["id"] == k["campagne_id"]), None)
            if camp:
                meilleur_roi = f"{camp['nom']} ({k['valeur']}%)"

    st.markdown("### 🏆 Meilleur ROI")
    st.success(meilleur_roi or "Aucun ROI enregistré.")

    st.markdown("---")
    st.markdown("### 💰 Budget par canal")
    par_canal = {}
    for c in campagnes:
        par_canal[c["canal"]] = par_canal.get(c["canal"], 0) + c["budget"]
    for canal, bgt in sorted(par_canal.items(),
                              key=lambda x: x[1], reverse=True):
        col1, col2 = st.columns([3, 1])
        col1.progress(int(bgt / max(par_canal.values()) * 100))
        col2.markdown(f"**{bgt:,.0f} €**")
        st.caption(f"📡 {canal}")


# ══════════════════════════════════════════════════════════════
# PAGE : EXPORT CSV
# ══════════════════════════════════════════════════════════════

def page_export():
    st.title("💾 Export CSV")

    st.markdown("Téléchargez vos données directement depuis le navigateur.")
    st.markdown("---")

    campagnes = data()["campagnes"]
    kpis      = data()["kpis"]

    # Export campagnes
    st.markdown("### 📋 Exporter les Campagnes")
    if campagnes:
        lignes = ["ID,Nom,Canal,Budget,Début,Fin,Objectif,Statut"]
        for c in campagnes:
            lignes.append(
                f"{c['id']},{c['nom']},{c['canal']},{c['budget']},"
                f"{c['date_debut']},{c['date_fin']},"
                f"{c.get('objectif','')},"
                f"{c['statut']}"
            )
        csv_camp = "\n".join(lignes)
        st.download_button(
            label="⬇️ Télécharger campagnes.csv",
            data=csv_camp.encode("utf-8"),
            file_name="campagnes.csv",
            mime="text/csv",
            use_container_width=True
        )

    st.markdown("---")

    # Export KPIs
    st.markdown("### 📈 Exporter les KPIs")
    if kpis:
        lignes_k = ["ID,Campagne,Type KPI,Valeur,Période"]
        for k in kpis:
            camp = next((c for c in campagnes
                         if c["id"] == k["campagne_id"]), None)
            nom  = camp["nom"] if camp else "?"
            lignes_k.append(
                f"{k['id']},{nom},{k['type_kpi']},{k['valeur']},{k['periode']}"
            )
        csv_kpis = "\n".join(lignes_k)
        st.download_button(
            label="⬇️ Télécharger kpis.csv",
            data=csv_kpis.encode("utf-8"),
            file_name="kpis.csv",
            mime="text/csv",
            use_container_width=True
        )


# ══════════════════════════════════════════════════════════════
# ROUTEUR – affiche la bonne page
# ══════════════════════════════════════════════════════════════

page = st.session_state.page

if   page == "dashboard": page_dashboard()
elif page == "campagnes": page_campagnes()
elif page == "nouvelle":  page_nouvelle_campagne()
elif page == "kpis":      page_kpis()
elif page == "rapport":   page_rapport()
elif page == "export":    page_export()
