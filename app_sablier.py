import streamlit as st

st.set_page_config(page_title="Portrait Numérologique (Arcanes)", layout="centered")

def reduce_arcane(n: int) -> int:
    """Réduit un nombre selon la règle >22 -> -22 (avec valeur absolue pour les différences)."""
    n = abs(int(n))
    if n == 0:
        return 22
    while n > 22:
        n -= 22
    return n

def sum_digits_year(year: int) -> int:
    """Additionne les chiffres de l'année puis réduit à <= 22."""
    total = sum(int(d) for d in str(abs(int(year))))
    return reduce_arcane(total)

def compute_arcanes(day: int, month: int, year: int) -> dict:
    # Triangle supérieur (Inversé)
    p1 = reduce_arcane(day)               # 1. База (Число)
    p2 = reduce_arcane(month)             # 2. Школа (Місяць)
    p3 = sum_digits_year(year)            # 3. Экзамен (Рік)
    
    p4 = reduce_arcane(p1 + p2)           # 4. Комплекси (1+2)
    p5 = reduce_arcane(p2 + p3)           # 5. Мислення (2+3)
    p6 = reduce_arcane(p5 + p4)           # 6. Сверхдар (5+4)

    # Triangle inférieur (Droit)
    pA = reduce_arcane(p1 + p4)           # A. Дитинство (1+4)
    pB = reduce_arcane(p2 + p4)           # B. Травма (2+4)
    pC = reduce_arcane(p2 + p5)           # C. Потр. души в самовыражении (2+5)
    pD = reduce_arcane(p3 + p5)           # D. Афект (3+5)
    pE = reduce_arcane(p4 + p6)           # E. Препятствие (4+6)
    pF = reduce_arcane(p5 + p6)           # F. Сила на экзамен (5+6)

    # Positions latérales & Liste inférieure
    p13 = reduce_arcane(p1 + p4 + p6)     # 13. Как я вижу себя сам (1+4+6)
    p14 = reduce_arcane(p3 + p5 + p6)     # 14. Как меня видят другие (3+5+6)

    p7 = reduce_arcane(p1 + p2 + p3)      # 7. Предназначение (1+2+3)
    p8 = reduce_arcane(p2 + p6)           # 8. Что в этом поможет (2+6)
    p9 = reduce_arcane(abs(p1 - p2))      # 9. Прошлая жизнь (|1-2|)
    p10 = reduce_arcane(abs(p2 - p3))     # 10. Самый большой страх (|2-3|)
    p11 = reduce_arcane(abs(p9 - p10))    # 11. Кармическая задача (|9-10|)
    p12 = reduce_arcane(p7 + p8)          # 12. Психолог. комфорт (7+8)
    p15 = reduce_arcane(abs((p9 + p10 + p11) - p7)) # 15. Что поможет в 11 ((9+10+11)-7)

    return {
        "1": p1, "2": p2, "3": p3, "4": p4, "5": p5, "6": p6,
        "A": pA, "B": pB, "C": pC, "D": pD, "E": pE, "F": pF,
        "7": p7, "8": p8, "9": p9, "10": p10, "11": p11, "12": p12,
        "13": p13, "14": p14, "15": p15
    }

def render_sablier_svg(d: dict) -> str:
    """Génère le diagramme SVG en sablier fidèle au schéma manuscrit."""
    return f"""
    <svg viewBox="0 0 760 560" width="100%" style="max-width: 760px; display: block; margin: 0 auto; font-family: 'Segoe UI', Roboto, sans-serif;">
      <style>
        .tri {{ fill: #fdfbf7; stroke: #2c3e50; stroke-width: 2; }}
        .tri-accent {{ fill: #f4efe6; stroke: #2c3e50; stroke-width: 2; }}
        .title-label {{ font-size: 11px; font-weight: 700; fill: #34495e; text-anchor: middle; }}
        .sub-label {{ font-size: 10px; fill: #7f8c8d; text-anchor: middle; }}
        .val {{ font-size: 18px; font-weight: 800; fill: #c0392b; text-anchor: middle; }}
        .side-box {{ fill: #f8f9fa; stroke: #bdc3c7; stroke-width: 1.5; rx: 8; }}
      </style>

      <!-- ================= TRIANGLE SUPÉRIEUR (INVERSÉ) ================= -->
      <!-- 1. База -->
      <polygon points="160,30 306,30 233,115" class="tri"/>
      <text x="233" y="48" class="title-label">1 • БАЗА (Число)</text>
      <text x="233" y="73" class="val">{d['1']}</text>

      <!-- 2. Школа -->
      <polygon points="306,30 453,30 380,115" class="tri"/>
      <text x="380" y="48" class="title-label">2 • ШКОЛА (Місяць)</text>
      <text x="380" y="73" class="val">{d['2']}</text>

      <!-- 3. Экзамен -->
      <polygon points="453,30 600,30 526,115" class="tri"/>
      <text x="526" y="48" class="title-label">3 • ЭКЗАМЕН (Рік)</text>
      <text x="526" y="73" class="val">{d['3']}</text>

      <!-- 4. Комплекси (1+2) -->
      <polygon points="233,115 380,115 306,200" class="tri-accent"/>
      <text x="306" y="133" class="title-label">4 • КОМПЛЕКСИ</text>
      <text x="306" y="157" class="val">{d['4']}</text>
      <text x="306" y="173" class="sub-label">(1+2)</text>

      <!-- 5. Мислення (2+3) -->
      <polygon points="380,115 526,115 453,200" class="tri-accent"/>
      <text x="453" y="133" class="title-label">5 • МИСЛЕННЯ</text>
      <text x="453" y="157" class="val">{d['5']}</text>
      <text x="453" y="173" class="sub-label">(2+3)</text>

      <!-- 6. Сверхдар (5+4) -->
      <polygon points="306,200 453,200 380,285" class="tri"/>
      <text x="380" y="218" class="title-label">6 • СВЕРХДАР</text>
      <text x="380" y="242" class="val">{d['6']}</text>
      <text x="380" y="258" class="sub-label">(5+4)</text>

      <!-- ================= POSITIONS LATÉRALES 13 & 14 ================= -->
      <rect x="15" y="95" width="175" height="75" class="side-box"/>
      <text x="102" y="116" class="title-label">13 • КАК Я ВИЖУ СЕБЯ</text>
      <text x="102" y="142" class="val">{d['13']}</text>
      <text x="102" y="158" class="sub-label">(1 + 4 + 6)</text>

      <rect x="570" y="95" width="175" height="75" class="side-box"/>
      <text x="657" y="116" class="title-label">14 • КАК ВИДЯТ ДРУГИЕ</text>
      <text x="657" y="142" class="val">{d['14']}</text>
      <text x="657" y="158" class="sub-label">(3 + 5 + 6)</text>

      <!-- ================= TRIANGLE INFÉRIEUR (DROIT) ================= -->
      <!-- A. Дитинство (1+4) -->
      <polygon points="380,285 306,370 453,370" class="tri"/>
      <text x="380" y="328" class="title-label">A • (1+4)</text>
      <text x="380" y="349" class="val">{d['A']}</text>
      <text x="380" y="364" class="sub-label">ДИТИНСТВО</text>

      <!-- B. Травма (2+4) -->
      <polygon points="306,370 233,455 380,455" class="tri-accent"/>
      <text x="306" y="413" class="title-label">B • (2+4)</text>
      <text x="306" y="434" class="val">{d['B']}</text>
      <text x="306" y="449" class="sub-label">ТРАВМА</text>

      <!-- C. Потр. души в самовыражении (2+5) -->
      <polygon points="453,370 380,455 526,455" class="tri-accent"/>
      <text x="453" y="413" class="title-label">C • (2+5)</text>
      <text x="453" y="434" class="val">{d['C']}</text>
      <text x="453" y="449" class="sub-label">ПОТР. ДУШИ</text>

      <!-- D. Афект (3+5) -->
      <polygon points="233,455 160,540 306,540" class="tri"/>
      <text x="233" y="498" class="title-label">D • (3+5)</text>
      <text x="233" y="519" class="val">{d['D']}</text>
      <text x="233" y="534" class="sub-label">АФЕКТ</text>

      <!-- E. Препятствие (4+6) -->
      <polygon points="380,455 306,540 453,540" class="tri"/>
      <text x="380" y="498" class="title-label">E • (4+6)</text>
      <text x="380" y="519" class="val">{d['E']}</text>
      <text x="380" y="534" class="sub-label">ПРЕПЯТСТВИЕ</text>

      <!-- F. Сила на экзамен (5+6) -->
      <polygon points="526,455 453,540 600,540" class="tri"/>
      <text x="526" y="498" class="title-label">F • (5+6)</text>
      <text x="526" y="519" class="val">{d['F']}</text>
      <text x="526" y="534" class="sub-label">СИЛА НА ЭКЗАМЕН</text>
    </svg>
    """

st.title("Portrait Numérologique (Arcanes)")

col1, col2, col3, col4 = st.columns([2, 1, 1, 1])
with col1:
    name = st.text_input("Имя / Prénom", placeholder="Ex: Иван")
with col2:
    day = st.number_input("Число (Jour)", min_value=1, max_value=31, value=21)
with col3:
    month = st.number_input("Місяць (Mois)", min_value=1, max_value=12, value=10)
with col4:
    year = st.number_input("Рік (Année)", min_value=1900, max_value=2100, value=2008)

if name:
    st.subheader(f"Карта : {name} — {day:02d}.{month:02d}.{year}")
else:
    st.subheader(f"Дата : {day:02d}.{month:02d}.{year}")

res = compute_arcanes(day, month, year)

# Affichage visuel en sablier
st.markdown(render_sablier_svg(res), unsafe_allow_html=True)

st.divider()

# Affichage de la liste inférieure (7 à 15)
st.subheader("Дополнительные позиции (7 – 15)")

col_left, col_right = st.columns(2)

with col_left:
    st.markdown(f"""
    - **7. Предназначение** `(1+2+3)` : **{res['7']}**
    - **8. Что в этом поможет** `(2+6)` : **{res['8']}**
    - **9. Прошлая жизнь** `(|1-2|)` : **{res['9']}**
    - **10. Самый большой страх** `(|2-3|)` : **{res['10']}**
    - **11. Кармическая задача** `(|9-10|)` : **{res['11']}**
    """)

with col_right:
    st.markdown(f"""
    - **12. Психолог. комфорт** `(7+8)` : **{res['12']}**
    - **13. Как я вижу себя сам** `(1+4+6)` : **{res['13']}**
    - **14. Как меня видят другие** `(3+5+6)` : **{res['14']}**
    - **15. Что поможет в 11** `((9+10+11)-7)` : **{res['15']}**
    """)
