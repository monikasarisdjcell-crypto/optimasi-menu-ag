import random
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Optimasi Menu Harian - Algoritma Genetika",
    page_icon="🥗",
    layout="wide",
)

# ==========================================
# 1. DATASET PANGAN (TABEL 1 JURNAL)
# ==========================================
FOOD_DATA = [
    {"id": 1, "nama": "Nasi Putih (200 g)", "kategori": "Makanan Pokok", "kalori": 350.0, "protein": 8.0, "lemak": 0.6},
    {"id": 2, "nama": "Nasi Jagung (150 g)", "kategori": "Makanan Pokok", "kalori": 535.0, "protein": 13.2, "lemak": 5.2},
    {"id": 3, "nama": "Nasi Merah (200 g)", "kategori": "Makanan Pokok", "kalori": 298.0, "protein": 5.6, "lemak": 0.8},
    {"id": 4, "nama": "Kentang Panggang (250 g)", "kategori": "Makanan Pokok", "kalori": 232.0, "protein": 5.0, "lemak": 0.3},
    {"id": 5, "nama": "Dada Ayam Bakar (120 g)", "kategori": "Lauk Hewani", "kalori": 198.0, "protein": 37.2, "lemak": 4.3},
    {"id": 6, "nama": "Telur Ayam Dadar (2 butir)", "kategori": "Lauk Hewani", "kalori": 250.0, "protein": 14.0, "lemak": 19.0},
    {"id": 7, "nama": "Ikan Kembung Goreng (100 g)", "kategori": "Lauk Hewani", "kalori": 215.0, "protein": 21.3, "lemak": 13.5},
    {"id": 8, "nama": "Daging Sapi Rendang (100 g)", "kategori": "Lauk Hewani", "kalori": 265.0, "protein": 22.6, "lemak": 15.8},
    {"id": 9, "nama": "Tempe Goreng (100 g)", "kategori": "Lauk Nabati", "kalori": 225.0, "protein": 14.0, "lemak": 13.0},
    {"id": 10, "nama": "Tahu Bacem (100 g)", "kategori": "Lauk Nabati", "kalori": 145.0, "protein": 10.9, "lemak": 7.5},
    {"id": 11, "nama": "Tumis Kangkung (100 g)", "kategori": "Sayur", "kalori": 52.0, "protein": 1.8, "lemak": 3.6},
    {"id": 12, "nama": "Sayur Bayam Bening (150 g)", "kategori": "Sayur", "kalori": 54.0, "protein": 1.8, "lemak": 0.6},
    {"id": 13, "nama": "Sayur Asem (150 g)", "kategori": "Sayur", "kalori": 68.0, "protein": 2.2, "lemak": 1.2},
    {"id": 14, "nama": "Pisang Ambon (1 buah)", "kategori": "Buah", "kalori": 110.0, "protein": 1.3, "lemak": 0.2},
    {"id": 15, "nama": "Alpukat Segar (100 g)", "kategori": "Buah", "kalori": 160.0, "protein": 2.0, "lemak": 14.7},
]

FOOD_BY_ID = {item["id"]: item for item in FOOD_DATA}

# Pool gen per posisi kromosom (9 gen: Sarapan g1-g3, Siang g4-g6, Malam g7-g9)
POKOK_IDS = [1, 2, 3, 4]
LAUK_IDS = [5, 6, 7, 8, 9, 10]
SAYUR_BUAH_IDS = [11, 12, 13, 14, 15]

GENE_POOLS = [
    POKOK_IDS, LAUK_IDS, SAYUR_BUAH_IDS,  # Sarapan (g1, g2, g3)
    POKOK_IDS, LAUK_IDS, SAYUR_BUAH_IDS,  # Makan Siang (g4, g5, g6)
    POKOK_IDS, LAUK_IDS, SAYUR_BUAH_IDS,  # Makan Malam (g7, g8, g9)
]

ACTIVITY_FACTORS = {
    "Sedentary (1,2)": 1.2,
    "Ringan (1,375)": 1.375,
    "Sedang (1,55)": 1.55,
    "Berat (1,725)": 1.725,
    "Sangat Berat (1,9)": 1.9,
}


# ==========================================
# 2. PERHITUNGAN TARGET GIZI HARIAN
# ==========================================
def hitung_target_gizi(gender: str, usia: int, bb: float, tb: float, fa: float):
    if gender == "Laki-laki":
        bmr = (10 * bb) + (6.25 * tb) - (5 * usia) + 5
    else:
        bmr = (10 * bb) + (6.25 * tb) - (5 * usia) - 161

    k_target = bmr * fa
    p_target = (0.15 * k_target) / 4.0  # 15% kalori dari protein (1 g = 4 kkal)
    l_target = (0.25 * k_target) / 9.0  # 25% kalori dari lemak (1 g = 9 kkal)
    return bmr, k_target, p_target, l_target


# ==========================================
# 3. OPERATOR ALGORITMA GENETIKA
# ==========================================
def create_chromosome():
    return [random.choice(pool) for pool in GENE_POOLS]


def evaluate_chromosome(chrom, k_target, p_target, l_target, w_k=0.5, w_p=0.3, w_l=0.2):
    k_act = sum(FOOD_BY_ID[g]["kalori"] for g in chrom)
    p_act = sum(FOOD_BY_ID[g]["protein"] for g in chrom)
    l_act = sum(FOOD_BY_ID[g]["lemak"] for g in chrom)

    err_k = abs(k_act - k_target) / k_target if k_target > 0 else 0.0
    err_p = abs(p_act - p_target) / p_target if p_target > 0 else 0.0
    err_l = abs(l_act - l_target) / l_target if l_target > 0 else 0.0

    e_total = (w_k * err_k) + (w_p * err_p) + (w_l * err_l)

    unique_count = len(set(chrom))
    p_var = 0.03 * (7 - unique_count) if unique_count < 7 else 0.0

    fitness = 1.0 / (1.0 + e_total + p_var)
    return {
        "fitness": fitness,
        "kalori": k_act,
        "protein": p_act,
        "lemak": l_act,
        "unique_count": unique_count,
        "error": e_total,
        "penalty": p_var,
    }


def tournament_selection(population, fitness_list, k=3):
    candidates = random.sample(list(zip(population, fitness_list)), min(k, len(population)))
    winner = max(candidates, key=lambda x: x[1])
    return winner[0][:]


def one_point_crossover(parent1, parent2, pc=0.8):
    if random.random() < pc and len(parent1) > 1:
        point = random.randint(1, len(parent1) - 1)
        child1 = parent1[:point] + parent2[point:]
        child2 = parent2[:point] + parent1[point:]
        return child1, child2
    return parent1[:], parent2[:]


def mutate(chrom, pm=0.2):
    mutated = chrom[:]
    for idx in range(len(mutated)):
        if random.random() < pm:
            mutated[idx] = random.choice(GENE_POOLS[idx])
    return mutated


def run_genetic_algorithm(
    k_target, p_target, l_target,
    n_pop=50, max_gen=100, pc=0.8, pm=0.2, elite_size=2, k_tour=3, seed=None
):
    if seed is not None:
        random.seed(seed)

    population = [create_chromosome() for _ in range(n_pop)]
    history = []

    best_overall_chrom = None
    best_overall_eval = None

    for gen in range(1, max_gen + 1):
        evaluated = [
            (chrom, evaluate_chromosome(chrom, k_target, p_target, l_target))
            for chrom in population
        ]
        evaluated.sort(key=lambda x: x[1]["fitness"], reverse=True)

        gen_best_chrom, gen_best_eval = evaluated[0]
        if best_overall_eval is None or gen_best_eval["fitness"] > best_overall_eval["fitness"]:
            best_overall_chrom = gen_best_chrom[:]
            best_overall_eval = gen_best_eval

        history.append({
            "Generasi": gen,
            "Fitness": round(gen_best_eval["fitness"], 4),
            "Kalori Aktual (kkal)": round(gen_best_eval["kalori"], 2),
            "Protein Aktual (g)": round(gen_best_eval["protein"], 2),
            "Lemak Aktual (g)": round(gen_best_eval["lemak"], 2),
            "Item Unik": gen_best_eval["unique_count"],
        })

        # Elitism
        next_population = [chrom[:] for chrom, _ in evaluated[:elite_size]]
        fitness_scores = [ev["fitness"] for _, ev in evaluated]
        pop_sorted = [chrom for chrom, _ in evaluated]

        while len(next_population) < n_pop:
            p1 = tournament_selection(pop_sorted, fitness_scores, k=k_tour)
            p2 = tournament_selection(pop_sorted, fitness_scores, k=k_tour)
            c1, c2 = one_point_crossover(p1, p2, pc=pc)
            next_population.append(mutate(c1, pm=pm))
            if len(next_population) < n_pop:
                next_population.append(mutate(c2, pm=pm))

        population = next_population

    return best_overall_chrom, best_overall_eval, pd.DataFrame(history)


# ==========================================
# 4. ANTARMUKA WEB (STREAMLIT)
# ==========================================
st.title("🥗 Optimasi Pemilihan Menu Makanan Harian (Algoritma Genetika)")
st.caption("Berbasis BMR Mifflin–St Jeor, TDEE, dan Dataset 15 Pangan Indonesia (TKPI / Panganku)")

with st.sidebar:
    st.header("1. Profil Pengguna")
    gender = st.selectbox("Jenis Kelamin", ["Laki-laki", "Perempuan"], index=0)
    usia = st.number_input("Usia (tahun, ≥ 6)", min_value=6, max_value=100, value=20, step=1)
    bb = st.number_input("Berat Badan (kg)", min_value=15.0, max_value=250.0, value=60.0, step=0.5)
    tb = st.number_input("Tinggi Badan (cm)", min_value=90.0, max_value=230.0, value=168.0, step=0.5)
    aktivitas_label = st.selectbox(
        "Tingkat Aktivitas Fisik",
        list(ACTIVITY_FACTORS.keys()),
        index=2,  # Sedang (1,55)
    )
    fa = ACTIVITY_FACTORS[aktivitas_label]

    st.header("2. Parameter Algoritma Genetika")
    n_pop = st.number_input("Ukuran Populasi (N_pop)", min_value=10, max_value=300, value=50, step=5)
    max_gen = st.number_input("Maksimum Generasi", min_value=10, max_value=500, value=100, step=5)
    pc = st.slider("Probabilitas Crossover (Pc)", min_value=0.0, max_value=1.0, value=0.8, step=0.05)
    pm = st.slider("Probabilitas Mutasi (Pm)", min_value=0.0, max_value=1.0, value=0.2, step=0.05)

    use_seed = st.checkbox("Gunakan Seed Acak Tetap (Reproducible)", value=False)
    seed_val = st.number_input("Nilai Seed", min_value=0, max_value=99999, value=42, step=1) if use_seed else None

    run_btn = st.button("🚀 Jalankan Optimasi", type="primary", use_container_width=True)

bmr, k_target, p_target, l_target = hitung_target_gizi(gender, usia, bb, tb, fa)

st.subheader("Target Kebutuhan Gizi Harian")
c1, c2, c3, c4 = st.columns(4)
c1.metric("BMR (Mifflin–St Jeor)", f"{bmr:,.2f} kkal")
c2.metric("Target Kalori (TDEE)", f"{k_target:,.2f} kkal")
c3.metric("Target Protein (15%)", f"{p_target:,.2f} g")
c4.metric("Target Lemak (25%)", f"{l_target:,.2f} g")

st.divider()

if run_btn or "ga_result" not in st.session_state:
    with st.spinner("Algoritma Genetika sedang mencari kombinasi menu terbaik..."):
        best_chrom, best_eval, df_history = run_genetic_algorithm(
            k_target=k_target,
            p_target=p_target,
            l_target=l_target,
            n_pop=int(n_pop),
            max_gen=int(max_gen),
            pc=float(pc),
            pm=float(pm),
            seed=int(seed_val) if seed_val is not None else None,
        )
        st.session_state["ga_result"] = (best_chrom, best_eval, df_history)

best_chrom, best_eval, df_history = st.session_state["ga_result"]

# Ringkasan Hasil Optimasi
st.subheader("Hasil Optimasi Menu Harian Terbaik")
m1, m2, m3, m4 = st.columns(4)
m1.metric("Nilai Fitness Terbaik", f"{best_eval['fitness']:.4f}")
m2.metric(
    "Kalori Aktual",
    f"{best_eval['kalori']:,.2f} kkal",
    delta=f"{abs(best_eval['kalori'] - k_target) / k_target * 100:.2f}% deviasi",
    delta_color="off",
)
m3.metric(
    "Protein Aktual",
    f"{best_eval['protein']:,.2f} g",
    delta=f"{abs(best_eval['protein'] - p_target) / p_target * 100:.2f}% deviasi",
    delta_color="off",
)
m4.metric(
    "Lemak Aktual",
    f"{best_eval['lemak']:,.2f} g",
    delta=f"{abs(best_eval['lemak'] - l_target) / l_target * 100:.2f}% deviasi",
    delta_color="off",
)

st.write(f"**Kromosom Terbaik (9 Gen):** `{best_chrom}` | **Jumlah Item Unik:** `{best_eval['unique_count']} / 9`")

# Tabel Menu Harian
meal_slots = [
    ("Sarapan", "Makanan Pokok"),
    ("Sarapan", "Lauk"),
    ("Sarapan", "Sayur / Buah"),
    ("Makan Siang", "Makanan Pokok"),
    ("Makan Siang", "Lauk"),
    ("Makan Siang", "Sayur / Buah"),
    ("Makan Malam", "Makanan Pokok"),
    ("Makan Malam", "Lauk"),
    ("Makan Malam", "Sayur / Buah"),
]

menu_rows = []
for gene_id, (waktu, slot) in zip(best_chrom, meal_slots):
    item = FOOD_BY_ID[gene_id]
    menu_rows.append({
        "Waktu Makan": waktu,
        "Posisi Gen": slot,
        "ID": item["id"],
        "Menu Terpilih": item["nama"],
        "Kategori": item["kategori"],
        "Kalori (kkal)": item["kalori"],
        "Protein (g)": item["protein"],
        "Lemak (g)": item["lemak"],
    })

df_menu = pd.DataFrame(menu_rows)
st.dataframe(df_menu, use_container_width=True, hide_index=True)

# Tabel Perbandingan Akurasi
eval_rows = [
    {
        "Parameter Gizi": "Kalori",
        "Target Harian": round(k_target, 2),
        "Hasil Optimasi": round(best_eval["kalori"], 2),
        "Selisih Absolut": round(abs(best_eval["kalori"] - k_target), 2),
        "Persentase Deviasi": f"{abs(best_eval['kalori'] - k_target) / k_target * 100:.2f}%",
    },
    {
        "Parameter Gizi": "Protein",
        "Target Harian": round(p_target, 2),
        "Hasil Optimasi": round(best_eval["protein"], 2),
        "Selisih Absolut": round(abs(best_eval["protein"] - p_target), 2),
        "Persentase Deviasi": f"{abs(best_eval['protein'] - p_target) / p_target * 100:.2f}%",
    },
    {
        "Parameter Gizi": "Lemak",
        "Target Harian": round(l_target, 2),
        "Hasil Optimasi": round(best_eval["lemak"], 2),
        "Selisih Absolut": round(abs(best_eval["lemak"] - l_target), 2),
        "Persentase Deviasi": f"{abs(best_eval['lemak'] - l_target) / l_target * 100:.2f}%",
    },
]
st.subheader("Evaluasi Akurasi terhadap Target")
st.dataframe(pd.DataFrame(eval_rows), use_container_width=True, hide_index=True)

# Grafik Konvergensi Fitness & Dataset Referensi
col_chart, col_data = st.columns([1.3, 1])

with col_chart:
    st.subheader("Grafik Konvergensi Fitness")
    st.line_chart(df_history.set_index("Generasi")["Fitness"])
    with st.expander("Lihat Riwayat per Generasi"):
        st.dataframe(df_history, use_container_width=True, hide_index=True)

with col_data:
    st.subheader("Dataset Pangan (15 Item)")
    st.dataframe(pd.DataFrame(FOOD_DATA), use_container_width=True, hide_index=True)
