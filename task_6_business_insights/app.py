import os
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Netflix Business Insights", page_icon="🎬", layout="wide")

st.markdown("""
<style>
.stApp { background: radial-gradient(1100px 500px at 85% -5%, rgba(229,9,20,.35), transparent 60%),
                     radial-gradient(900px 500px at -10% 30%, rgba(120,0,20,.35), transparent 55%),
                     linear-gradient(180deg,#07070a 0%,#101016 55%,#180408 100%); color:#f5f5f1; }
h1,h2,h3 { color:#fff !important; }
.hero { position:relative; overflow:hidden; border-radius:22px; padding:34px 38px 28px;
        background:linear-gradient(100deg,rgba(0,0,0,.88) 30%,rgba(90,0,8,.72) 68%,rgba(229,9,20,.55));
        border:1px solid rgba(229,9,20,.5); box-shadow:0 18px 50px rgba(0,0,0,.6); }
.hero .brand { font-size:64px; font-weight:900; letter-spacing:3px; color:#e50914; line-height:1;
               text-shadow:0 0 26px rgba(229,9,20,.75), 0 4px 0 rgba(0,0,0,.6); }
.hero .title { font-size:30px; font-weight:800; color:#fff; margin-top:8px; }
.hero .sub { color:#d8d8d8; font-size:16px; margin-top:6px; max-width:760px; }
.posters { display:flex; gap:10px; margin-top:20px; flex-wrap:wrap; }
.poster { flex:1; min-width:105px; height:118px; border-radius:12px; padding:12px;
          display:flex; align-items:flex-end; font-weight:800; font-size:15px; color:#fff;
          border:1px solid rgba(255,255,255,.22); box-shadow:0 10px 24px rgba(0,0,0,.5); }
.kpi { background:linear-gradient(160deg,rgba(255,255,255,.10),rgba(255,255,255,.03));
       border:1px solid rgba(229,9,20,.6); border-radius:18px; padding:18px 8px; text-align:center;
       box-shadow:0 12px 30px rgba(0,0,0,.5); backdrop-filter: blur(6px); }
.kpi .label { color:#ff3b47; font-size:12px; font-weight:900; letter-spacing:2px; }
.kpi .value { color:#fff; font-size:33px; font-weight:900; margin-top:5px; }
.kpi .note { color:#bdbdbd; font-size:12.5px; }
section[data-testid="stSidebar"] { background:#0c0c11; border-right:1px solid rgba(229,9,20,.35); }
.insight { background:linear-gradient(90deg,rgba(229,9,20,.18),rgba(255,255,255,.04));
           border-left:5px solid #e50914; border-radius:12px; padding:14px 18px; margin:9px 0; }
div[data-testid="stTabs"] button { font-size:17px; font-weight:700; }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    for path in ["Netflix_Cleaned.csv","../dataset/Netflix_Cleaned.csv","../../dataset/Netflix_Cleaned.csv",
                 "Dataset.csv","../dataset/Dataset.csv","../../dataset/Dataset.csv"]:
        if os.path.exists(path):
            return pd.read_csv(path), path
    return None, None

df, path = load_data()
if df is None:
    st.error("Dataset nahi mila. app.py ko task_6 folder me rakho, dataset folder me Netflix_Cleaned.csv hona chahiye.")
    st.stop()

df.columns = [c.strip().lower() for c in df.columns]
for col in ["country","director","rating","listed_in","type"]:
    df[col] = df[col].fillna("Not Given").astype(str).str.strip()
df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce")
df["genre_list"] = df["listed_in"].str.split(",").apply(lambda x: [g.strip() for g in x])

# ---------------- Hero ----------------
poster_tiles = [("DRAMAS","linear-gradient(160deg,#3b0a4f,#e50914)"),
                ("COMEDIES","linear-gradient(160deg,#b8860b,#ff7a00)"),
                ("THRILLERS","linear-gradient(160deg,#06121f,#005f73)"),
                ("ROMANCE","linear-gradient(160deg,#5c1031,#ff4d8d)"),
                ("DOCUMENTARIES","linear-gradient(160deg,#123524,#1db954)"),
                ("KIDS & FAMILY","linear-gradient(160deg,#1b2a6b,#00a8e1)")]
tiles = "".join(f'<div class="poster" style="background:{bg}">{name}</div>' for name,bg in poster_tiles)
st.markdown(f"""
<div class="hero">
  <div class="brand">NETFLIX</div>
  <div class="title">Business Insights Dashboard</div>
  <div class="sub">Movies, TV shows, countries, genres aur ratings ki poori kahani — ek hi jagah,
  interactive filters ke saath. Auspify Internship • Task 6 • Kratika Ojha</div>
  <div class="posters">{tiles}</div>
</div>""", unsafe_allow_html=True)
st.write("")

# ---------------- Filters ----------------
st.sidebar.markdown("## 🎛️ Filters")
st.sidebar.caption("Filter badlo, pura dashboard khud update ho jayega.")
sel_types = st.sidebar.multiselect("Content Type", sorted(df["type"].unique()), default=sorted(df["type"].unique()))
ymin, ymax = int(df["release_year"].min()), int(df["release_year"].max())
sel_years = st.sidebar.slider("Release Year", ymin, ymax, (ymin, ymax))
sel_countries = st.sidebar.multiselect("Country (top 15)", df["country"].value_counts().head(15).index.tolist())
sel_ratings = st.sidebar.multiselect("Rating", sorted(df["rating"].unique()))
search = st.sidebar.text_input("🔎 Title search karo", "")

f = df[df["type"].isin(sel_types) & df["release_year"].between(*sel_years)]
if sel_countries: f = f[f["country"].isin(sel_countries)]
if sel_ratings:   f = f[f["rating"].isin(sel_ratings)]
if search:        f = f[f["title"].astype(str).str.contains(search, case=False, na=False)]
if f.empty:
    st.warning("Is filter par koi title nahi mila. Filter thoda loose karo 🙂"); st.stop()

movies, shows = (f["type"]=="Movie").sum(), (f["type"]=="TV Show").sum()
top_country = f.loc[f["country"]!="Not Given","country"].mode().iloc[0]
genre_counts = f.explode("genre_list")["genre_list"].value_counts()
top_genre = genre_counts.index[0]
peak_year = int(f["release_year"].value_counts().idxmax())

kpis = [("TOTAL TITLES", f"{len(f):,}", f"{sel_years[0]}–{sel_years[1]}"),
        ("MOVIES", f"{movies:,}", f"{movies/len(f)*100:.1f}% of catalog"),
        ("TV SHOWS", f"{shows:,}", f"{shows/len(f)*100:.1f}% of catalog"),
        ("TOP COUNTRY", top_country, "sabse zyada content"),
        ("TOP GENRE", top_genre, f"{genre_counts.iloc[0]:,} titles"),
        ("PEAK YEAR", str(peak_year), "sabse zyada releases")]
for col,(label,value,note) in zip(st.columns(6),kpis):
    col.markdown(f'<div class="kpi"><div class="label">{label}</div><div class="value">{value}</div>'
                 f'<div class="note">{note}</div></div>', unsafe_allow_html=True)
st.write("")

RED = ["#5c060b","#b00610","#e50914","#ff4d4d","#ff8a8a"]
def style(fig,title,h=430):
    fig.update_layout(title=title, template="plotly_dark", height=h,
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(255,255,255,0.04)",
                      font=dict(color="#f5f5f1"), margin=dict(l=10,r=10,t=58,b=10),
                      title_font=dict(size=19,color="#ffffff"))
    return fig

tab1,tab2,tab3,tab4 = st.tabs(["🏠 Overview","🌍 Countries & Map","🎭 Genres & Ratings","🗂️ Explore Titles"])

with tab1:
    c1,c2 = st.columns([3,2])
    with c1:
        trend = f.groupby(["release_year","type"]).size().reset_index(name="Titles")
        fig = px.area(trend,x="release_year",y="Titles",color="type",
                      color_discrete_map={"Movie":"#e50914","TV Show":"#00c2c7"})
        st.plotly_chart(style(fig,"📈 Movies & TV Shows Added Over the Years"),use_container_width=True)
    with c2:
        mix = f["type"].value_counts().rename_axis("Type").reset_index(name="Titles")
        fig = px.pie(mix,names="Type",values="Titles",hole=0.58,color="Type",
                     color_discrete_map={"Movie":"#e50914","TV Show":"#00c2c7"})
        fig.update_traces(textinfo="percent+label",textfont_size=16)
        st.plotly_chart(style(fig,"🍿 TV Shows vs Movies"),use_container_width=True)
    c3,c4 = st.columns(2)
    with c3:
        dec = f.assign(Decade=(f["release_year"]//10*10).astype(int).astype(str)+"s")
        data = dec["Decade"].value_counts().sort_index().rename_axis("Decade").reset_index(name="Titles")
        fig = px.bar(data,x="Decade",y="Titles",color="Titles",color_continuous_scale=RED,text="Titles")
        fig.update_layout(coloraxis_showscale=False)
        st.plotly_chart(style(fig,"🕰️ Content by Release Decade"),use_container_width=True)
    with c4:
        st.markdown("### 💡 Key Insights")
        for text in [f"Catalog **movie-heavy** hai — {movies/len(f)*100:.1f}% titles Movies hain.",
                     f"**{top_country}** sabse bada content country hai; India dusre number par strong hai.",
                     f"**{top_genre}** sabse common genre hai ({genre_counts.iloc[0]:,} titles).",
                     f"Releases ka peak **{peak_year}** me aaya, uske baad growth slow hua.",
                     "TV-MA aur TV-14 aage hain — zyada content mature audience ke liye banta hai."]:
            st.markdown(f'<div class="insight">{text}</div>',unsafe_allow_html=True)

with tab2:
    countries = (f[f["country"]!="Not Given"]["country"].value_counts()
                 .rename_axis("Country").reset_index(name="Titles"))
    fig = px.choropleth(countries,locations="Country",locationmode="country names",
                        color="Titles",hover_name="Country",color_continuous_scale=RED,
                        title="🗺️ Total Movies & TV Shows by Country")
    fig.update_geos(bgcolor="rgba(0,0,0,0)",landcolor="#23232c",showframe=False,
                    showcoastlines=True,coastlinecolor="#444")
    fig.update_layout(template="plotly_dark",height=540,paper_bgcolor="rgba(0,0,0,0)",
                      font=dict(color="#f5f5f1"),title_font=dict(size=20,color="#fff"),
                      margin=dict(l=0,r=0,t=60,b=0))
    st.plotly_chart(fig,use_container_width=True)
    c1,c2 = st.columns(2)
    with c1:
        fig = px.bar(countries.head(10),x="Titles",y="Country",orientation="h",
                     color="Titles",color_continuous_scale=RED,text="Titles")
        fig.update_layout(yaxis=dict(autorange="reversed"),coloraxis_showscale=False)
        st.plotly_chart(style(fig,"🏆 Top 10 Content Countries"),use_container_width=True)
    with c2:
        st.markdown("### 🌏 Country kahani")
        top5 = countries.head(5)
        share = top5["Titles"].sum()/countries["Titles"].sum()*100
        for _,r in top5.iterrows():
            st.markdown(f'<div class="insight"><b>{r.Country}</b> — {r.Titles:,} titles</div>',unsafe_allow_html=True)
        st.markdown(f'<div class="insight">Top 5 countries milkar catalog ka <b>{share:.1f}%</b> hissa banate hain.</div>',unsafe_allow_html=True)

with tab3:
    c1,c2 = st.columns(2)
    with c1:
        g = genre_counts.head(12).rename_axis("Genre").reset_index(name="Titles")
        fig = px.treemap(g,path=["Genre"],values="Titles",color="Titles",color_continuous_scale=RED)
        st.plotly_chart(style(fig,"🎭 Top Genres — Treemap"),use_container_width=True)
    with c2:
        r = f["rating"].value_counts().head(10).rename_axis("Rating").reset_index(name="Titles")
        fig = px.bar(r,x="Titles",y="Rating",orientation="h",color="Titles",
                     color_continuous_scale=["#3b1470","#7c3aed","#a78bfa","#e9d5ff"],text="Titles")
        fig.update_layout(yaxis=dict(autorange="reversed"),coloraxis_showscale=False)
        st.plotly_chart(style(fig,"🔞 Top 10 Ratings"),use_container_width=True)
    c3,c4 = st.columns(2)
    with c3:
        g2 = genre_counts.head(10).rename_axis("Genre").reset_index(name="Titles")
        g2["x"] = range(len(g2)); g2["y"] = [1,2,1,2,1,2,1,2,1,2][:len(g2)]
        fig = px.scatter(g2,x="x",y="y",size="Titles",color="Titles",text="Genre",
                         color_continuous_scale=RED,size_max=95)
        fig.update_traces(textposition="middle center",textfont=dict(size=12,color="#fff"))
        fig.update_layout(xaxis=dict(visible=False),yaxis=dict(visible=False),coloraxis_showscale=False)
        st.plotly_chart(style(fig,"🫧 Top Genres — Bubble Chart"),use_container_width=True)
    with c4:
        sun = f.groupby(["type","rating"]).size().reset_index(name="Titles")
        fig = px.sunburst(sun,path=["type","rating"],values="Titles",
                          color="type",color_discrete_map={"Movie":"#e50914","TV Show":"#00c2c7"})
        st.plotly_chart(style(fig,"☀️ Type → Rating Sunburst"),use_container_width=True)

with tab4:
    cols = [c for c in ["title","type","director","country","release_year","rating","duration","listed_in"] if c in f.columns]
    st.dataframe(f[cols].sort_values("release_year",ascending=False),use_container_width=True,height=460)
    st.download_button("⬇️ Filtered data CSV download karo",f.to_csv(index=False).encode(),
                       "netflix_filtered.csv","text/csv")

st.caption(f"Data source: {path} • Python • Pandas • Plotly • Streamlit • Kratika Ojha")
