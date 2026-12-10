    targets = (target_k, target_p, target_l)
    with st.spinner("Algoritma Genetika sedang mencari kombinasi menu terbaik..."):
        chromosome, fitness, actual, error, unique_count, history = run_genetic_algorithm(
            targets,
            int(population_size),
            int(generations),
            float(crossover_rate),
            float(mutation_rate),
            int(seed),
        )
    st.session_state["ga_result"] = {
        "chromosome": chromosome, "fitness": fitness, "actual": actual,
        "error": error, "unique_count": unique_count, "history": history,
        "targets": targets,
    }

if "ga_result" in st.session_state:
    result = st.session_state["ga_result"]
    chromosome = result["chromosome"]
    actual = result["actual"]
    history = result["history"]
    targets = result["targets"]

    st.subheader("3. Hasil Rekomendasi Menu")
    st.success(f"Optimasi selesai. Nilai fitness terbaik: {result['fitness']:.4f}")
    menu_rows = []
    for gene_index, food_id in enumerate(chromosome):
        meal, category = SLOTS[gene_index]
        food = FOOD_BY_ID[food_id]
        menu_rows.append({
            "Waktu makan": meal,
            "Kategori": {"pokok": "Makanan pokok", "lauk": "Lauk", "pelengkap": "Sayur / buah"}[category],
            "ID": food_id,
            "Menu terpilih": food["nama"],
            "Kalori (kkal)": food["kalori"],
            "Protein (g)": food["protein"],
            "Lemak (g)": food["lemak"],
        })
    menu_df = pd.DataFrame(menu_rows)
    st.dataframe(menu_df, use_container_width=True, hide_index=True)

    st.subheader("4. Evaluasi Hasil terhadap Target")
    comparison = pd.DataFrame([
        {"Zat gizi": "Kalori", "Target": targets[0], "Hasil optimasi": actual["kalori"], "Satuan": "kkal"},
        {"Zat gizi": "Protein", "Target": targets[1], "Hasil optimasi": actual["protein"], "Satuan": "g"},
        {"Zat gizi": "Lemak", "Target": targets[2], "Hasil optimasi": actual["lemak"], "Satuan": "g"},
    ])
    comparison["Selisih"] = (comparison["Hasil optimasi"] - comparison["Target"]).abs()
    comparison["Deviasi (%)"] = comparison["Selisih"] / comparison["Target"] * 100
    st.dataframe(comparison.style.format({
        "Target": "{:,.2f}", "Hasil optimasi": "{:,.2f}",
        "Selisih": "{:,.2f}", "Deviasi (%)": "{:.2f}%"
    }), use_container_width=True, hide_index=True)

    m1, m2, m3 = st.columns(3)
    m1.metric("Total kalori", f"{actual['kalori']:,.2f} kkal",
              f"{(actual['kalori']-targets[0]):+,.2f} kkal")
    m2.metric("Total protein", f"{actual['protein']:,.2f} g",
              f"{(actual['protein']-targets[1]):+,.2f} g")
    m3.metric("Total lemak", f"{actual['lemak']:,.2f} g",
              f"{(actual['lemak']-targets[2]):+,.2f} g")

    st.subheader("5. Grafik Konvergensi Algoritma Genetika")
    st.line_chart(history.set_index("Generasi")[["Fitness Terbaik"]])
    st.caption("Grafik menunjukkan perubahan fitness terbaik pada setiap generasi.")
    st.subheader("6. Grafik Perbandingan Target dan Hasil")
    chart_df = comparison.set_index("Zat gizi")[["Target", "Hasil optimasi"]]
    st.bar_chart(chart_df)

    st.write(f"Jumlah item makanan unik: **{result['unique_count']} dari 9 slot**.")
    st.download_button(
        "⬇️ Unduh hasil rekomendasi (CSV)",
        data=menu_df.to_csv(index=False).encode("utf-8-sig"),
        file_name="hasil_rekomendasi_menu.csv",
        mime="text/csv",
    )
    st.download_button(
        "⬇️ Unduh riwayat fitness (CSV)",
        data=history.to_csv(index=False).encode("utf-8-sig"),
        file_name="riwayat_fitness.csv",
        mime="text/csv",
    )
else:
    st.subheader("3. Hasil Rekomendasi Menu")
    st.write("Isi profil pengguna pada panel kiri, kemudian klik **Proses Optimasi Menu** untuk menghasilkan rekomendasi sarapan, makan siang, dan makan malam.")

st.divider()
st.caption("Catatan: hasil merupakan rekomendasi komputasi berdasarkan dataset dan rumus pada jurnal, bukan diagnosis atau pengganti saran ahli gizi. Kecocokan kebutuhan gizi setiap orang dapat dipengaruhi kondisi kesehatan, tujuan diet, alergi, dan kebutuhan khusus.")
