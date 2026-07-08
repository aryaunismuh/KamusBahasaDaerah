import sys
from typing import Optional

from dictionary import KamusBahasaDaerah
from genetic_algorithm import GeneticAlgorithm
from utils import print_header, pause, format_word, is_valid_word


# ======================================================================
# KONFIGURASI PARAMETER ALGORITMA GENETIKA
# (ubah nilai di sini untuk menyesuaikan perilaku GA)
# ======================================================================
POPULATION_SIZE: int = 10       # Jumlah individu dalam populasi
MUTATION_RATE: float = 0.1      # Probabilitas mutasi per gen  (10%)
CROSSOVER_RATE: float = 0.8     # Probabilitas crossover       (80%)
MAX_GENERATIONS: int = 1        # Jumlah maksimum generasi


# ======================================================================
# FUNGSI TAMPIL MENU
# ======================================================================


def show_menu() -> None:
    print()
    print("=" * 44)
    print("      KAMUS BAHASA DAERAH (KONJO)      ".center(44))
    print("    Implementasi Algoritma Genetika    ".center(44))
    print("=" * 44)
    print("  1.  Tampilkan Kamus")
    print("  2.  Cari Kata")
    print("  3.  Jalankan Algoritma Genetika")
    print("  4.  Tampilkan Populasi")
    print("  5.  Hasil Fitness")
    print("  6.  Seleksi Roulette")
    print("  7.  Cross Over")
    print("  8.  Mutasi")
    print("  9.  Generasi Baru")
    print("  10. Keluar")
    print("=" * 44)


# ======================================================================
# HANDLER SETIAP MENU
# ======================================================================


def menu_tampilkan_kamus(kamus: KamusBahasaDaerah) -> None:
    kamus.display_all()
    pause()


def menu_cari_kata(
    kamus: KamusBahasaDaerah,
) -> tuple:

    print("\n=== CARI KATA ===")
    raw: str = input("Masukkan kata yang ingin dicari : ").strip()

    if not is_valid_word(raw):
        print("\n[!] Input tidak valid. Kata hanya boleh berisi huruf A-Z.")
        pause()
        return None, None

    target: str = format_word(raw)
    print(f"\n  Target disimpan : '{target}'")
    print(f"  Panjang kata    : {len(target)} karakter")

    # Cek langsung apakah ada di kamus
    result = kamus.search(target)
    if result:
        print(f"\n  [KAMUS] Kata '{target}' ditemukan secara langsung:")
        print(f"  Indonesia : {result.indonesia}")
        print(f"  Daerah    : {result.daerah}")
    else:
        print(
            f"\n  [INFO] Kata '{target}' tidak ditemukan langsung di kamus."
        )
        print(f"         Gunakan Menu 3 untuk mencari menggunakan Algoritma Genetika.")

    # Inisialisasi GA baru dengan populasi awal
    ga = GeneticAlgorithm(
        target=target,
        population_size=POPULATION_SIZE,
        mutation_rate=MUTATION_RATE,
        crossover_rate=CROSSOVER_RATE,
        max_generations=MAX_GENERATIONS,
    )
    ga.initialize_population()
    print(f"\n  [GA] Populasi awal ({POPULATION_SIZE} kromosom) telah dibangkitkan.")

    pause()
    return target, ga


def menu_jalankan_ga(
    kamus: KamusBahasaDaerah,
    search_target: Optional[str],
) -> Optional[GeneticAlgorithm]:
    if not search_target:
        print(
            "\n[!] Target belum ditentukan. "
            "Silakan gunakan Menu 2 terlebih dahulu."
        )
        pause()
        return None

    ga = GeneticAlgorithm(
        target=search_target,
        population_size=POPULATION_SIZE,
        mutation_rate=MUTATION_RATE,
        crossover_rate=CROSSOVER_RATE,
        max_generations=MAX_GENERATIONS,
    )
    best = ga.run_full()

    # Tampilkan terjemahan jika kata ditemukan
    if best and best.fitness >= 1.0:
        result = kamus.search(best.genes)
        if result:
            print(
                f"\n  Terjemahan  :  "
                f"{result.indonesia} → {result.daerah}"
            )

    pause()
    return ga


def menu_tampilkan_populasi(ga: Optional[GeneticAlgorithm]) -> None:
    if ga is None or not ga.population.chromosomes:
        print(
            "\n[!] Populasi belum ada. "
            "Gunakan Menu 2 atau Menu 3 terlebih dahulu."
        )
    else:
        ga.population.display(
            f"POPULASI GENERASI KE-{ga.population.generation}"
        )
    pause()


def menu_fitness(ga: Optional[GeneticAlgorithm]) -> None:
    if ga is None or not ga.population.chromosomes:
        print(
            "\n[!] Populasi belum ada. "
            "Gunakan Menu 2 atau Menu 3 terlebih dahulu."
        )
    else:
        ga.fitness_calc.calculate_all(ga.population.chromosomes)
        ga.fitness_calc.display_fitness(ga.population.chromosomes)
    pause()


def menu_seleksi(ga: Optional[GeneticAlgorithm]) -> None:
    if ga is None or not ga.population.chromosomes:
        print(
            "\n[!] Populasi belum ada. "
            "Gunakan Menu 2 atau Menu 3 terlebih dahulu."
        )
    else:
        selected = ga.selection_op.display_selection(ga.population.chromosomes)
        ga.selected_parents = selected
    pause()


def menu_crossover(ga: Optional[GeneticAlgorithm]) -> None:
    if ga is None:
        print(
            "\n[!] GA belum diinisialisasi. "
            "Silakan gunakan Menu 2 terlebih dahulu."
        )
    else:
        source = (
            ga.selected_parents
            if ga.selected_parents
            else ga.population.chromosomes
        )
        children = ga.crossover_op.display_crossover(source)
        ga.after_crossover = children
        print(f"\n  Total child hasil crossover : {len(children)}")
    pause()


def menu_mutasi(ga: Optional[GeneticAlgorithm]) -> None:
    if ga is None:
        print(
            "\n[!] GA belum diinisialisasi. "
            "Silakan gunakan Menu 2 terlebih dahulu."
        )
    else:
        source = (
            ga.after_crossover
            if ga.after_crossover
            else ga.population.chromosomes
        )
        mutated = ga.mutation_op.display_mutation(source)
        ga.after_mutation = mutated
        print(f"\n  Total kromosom setelah mutasi : {len(mutated)}")
    pause()


def menu_generasi_baru(
    ga: Optional[GeneticAlgorithm],
    kamus: KamusBahasaDaerah,
) -> None:
   
    if ga is None:
        print(
            "\n[!] GA belum diinisialisasi. "
            "Silakan gunakan Menu 2 terlebih dahulu."
        )
    else:
        ga.create_new_generation()

        # Tampilkan terjemahan jika kata ditemukan pada generasi ini
        if ga.best_chromosome and ga.best_chromosome.fitness >= 1.0:
            result = kamus.search(ga.best_chromosome.genes)
            if result:
                print(
                    f"\n  Terjemahan : "
                    f"{result.indonesia} → {result.daerah}"
                )
    pause()


# ======================================================================
# TITIK MASUK PROGRAM
# ======================================================================


def main() -> None:
    
    print()
    print_header(
        "KAMUS BAHASA DAERAH - ALGORITMA GENETIKA", width=46
    )

    # Muat kamus dari dictionary.json
    kamus: KamusBahasaDaerah = KamusBahasaDaerah(json_file="dictionary.json")

    # State sesi (target pencarian dan instance GA aktif)
    search_target: Optional[str] = None
    ga_instance: Optional[GeneticAlgorithm] = None

    # --------------------------------------------------------
    # Loop menu utama
    # --------------------------------------------------------
    while True:
        show_menu()
        choice: str = input("Pilih menu [1-10] : ").strip()

        # ---- Menu 1: Tampilkan Kamus ----
        if choice == "1":
            menu_tampilkan_kamus(kamus)

        # ---- Menu 2: Cari Kata ----
        elif choice == "2":
            target, new_ga = menu_cari_kata(kamus)
            if target is not None:
                search_target = target
                ga_instance = new_ga

        # ---- Menu 3: Jalankan GA ----
        elif choice == "3":
            new_ga = menu_jalankan_ga(kamus, search_target)
            if new_ga is not None:
                ga_instance = new_ga

        # ---- Menu 4: Tampilkan Populasi ----
        elif choice == "4":
            menu_tampilkan_populasi(ga_instance)

        # ---- Menu 5: Hasil Fitness ----
        elif choice == "5":
            menu_fitness(ga_instance)

        # ---- Menu 6: Seleksi Roulette ----
        elif choice == "6":
            menu_seleksi(ga_instance)

        # ---- Menu 7: Cross Over ----
        elif choice == "7":
            menu_crossover(ga_instance)

        # ---- Menu 8: Mutasi ----
        elif choice == "8":
            menu_mutasi(ga_instance)

        # ---- Menu 9: Generasi Baru ----
        elif choice == "9":
            menu_generasi_baru(ga_instance, kamus)

        # ---- Menu 10: Keluar ----
        elif choice == "10":
            print("\n  Terima kasih telah menggunakan program ini.")
            print("  Program selesai.\n")
            sys.exit(0)

        # ---- Input tidak valid ----
        else:
            print("\n[!] Pilihan tidak valid. Masukkan angka 1 hingga 10.")
            pause()


# ======================================================================
if __name__ == "__main__":
    main()
