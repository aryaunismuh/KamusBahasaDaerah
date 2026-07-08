from typing import List, Optional
from chromosome import Chromosome
from population import Population
from fitness import FitnessCalculator
from selection import RouletteWheelSelection
from crossover import OnePointCrossover
from mutation import Mutation


class GeneticAlgorithm:
    
    def __init__(
        self,
        target: str,
        population_size: int = 10,
        mutation_rate: float = 0.1,
        crossover_rate: float = 0.8,
        max_generations: int = 1,
    ) -> None:
      
        self.target: str = target.upper()
        self.population_size: int = population_size
        self.mutation_rate: float = mutation_rate
        self.crossover_rate: float = crossover_rate
        self.max_generations: int = max_generations

        # Komponen GA
        self.population: Population = Population(population_size, len(self.target))
        self.fitness_calc: FitnessCalculator = FitnessCalculator(self.target)
        self.selection_op: RouletteWheelSelection = RouletteWheelSelection()
        self.crossover_op: OnePointCrossover = OnePointCrossover(crossover_rate)
        self.mutation_op: Mutation = Mutation(mutation_rate)

        # State per-generasi
        self.current_generation: int = 0
        self.selected_parents: List[Chromosome] = []
        self.after_crossover: List[Chromosome] = []
        self.after_mutation: List[Chromosome] = []
        self.best_chromosome: Optional[Chromosome] = None

    # ------------------------------------------------------------------
    # Langkah 1 — Inisialisasi Populasi
    # ------------------------------------------------------------------

    def initialize_population(self) -> None:
        self.population.initialize()
        self.fitness_calc.calculate_all(self.population.chromosomes)
        self.best_chromosome = self.population.get_best()

        # Reset state langkah operasi
        self.selected_parents = []
        self.after_crossover = []
        self.after_mutation = []
        self.current_generation = 0

    # ------------------------------------------------------------------
    # Langkah 2 — Hitung Fitness
    # ------------------------------------------------------------------

    def calculate_fitness(self) -> None:
        self.fitness_calc.calculate_all(self.population.chromosomes)
        self.fitness_calc.display_fitness(self.population.chromosomes)
        self.best_chromosome = self.population.get_best()

    # ------------------------------------------------------------------
    # Langkah 3 — Roulette Wheel Selection
    # ------------------------------------------------------------------

    def perform_selection(self) -> List[Chromosome]:
        
        self.selected_parents = self.selection_op.display_selection(
            self.population.chromosomes
        )
        return self.selected_parents

    # ------------------------------------------------------------------
    # Langkah 4 — One Point Crossover
    # ------------------------------------------------------------------

    def perform_crossover(self) -> List[Chromosome]:
        source = self.selected_parents if self.selected_parents else self.population.chromosomes
        self.after_crossover = self.crossover_op.display_crossover(source)
        return self.after_crossover

    # ------------------------------------------------------------------
    # Langkah 5 — Mutation
    # ------------------------------------------------------------------

    def perform_mutation(self) -> List[Chromosome]:
       
        source = self.after_crossover if self.after_crossover else self.population.chromosomes
        self.after_mutation = self.mutation_op.display_mutation(source)
        return self.after_mutation

    # ------------------------------------------------------------------
    # Langkah 6 — Generasi Baru
    # ------------------------------------------------------------------

    def create_new_generation(self) -> None:
        if not self.after_mutation:
            # Jalankan pipeline diam-diam jika belum dilakukan manual
            print("[INFO] Menjalankan pipeline GA otomatis untuk generasi baru...")
            selected = self.selection_op.select_all(
                self.population.chromosomes, self.population_size
            )
            crossed = self.crossover_op.crossover_all(selected)
            self.after_mutation = self.mutation_op.mutate_all(crossed)

        self.current_generation += 1
        new_chromosomes = list(self.after_mutation)

        # Jaga ukuran populasi tetap
        while len(new_chromosomes) < self.population_size:
            new_chromosomes.append(Chromosome(length=len(self.target)))

        # Hitung fitness dan simpan populasi baru
        self.fitness_calc.calculate_all(new_chromosomes)
        self.population.set_chromosomes(new_chromosomes, self.current_generation)
        self.best_chromosome = self.population.get_best()

        # Tampilkan hasil generasi baru
        self.population.display(f"POPULASI GENERASI KE-{self.current_generation}")

        print("\n=== FITNESS BARU ===")
        self.fitness_calc.display_fitness(self.population.chromosomes)

        print("\n=== BEST CHROMOSOME ===")
        print(f"  Kromosom Terbaik : {self.best_chromosome.genes}")
        print(f"  Fitness Terbaik  : {self.best_chromosome.fitness:.4f}")

        # Reset state langkah operasi untuk generasi berikutnya
        self.selected_parents = []
        self.after_crossover = []
        self.after_mutation = []

    # ------------------------------------------------------------------
    # Langkah 7 — Evaluasi
    # ------------------------------------------------------------------

    def is_solved(self) -> bool:

        return (
            self.best_chromosome is not None
            and self.best_chromosome.fitness >= 1.0
        )

    # ------------------------------------------------------------------
    # Jalankan seluruh proses GA sekaligus (Menu 3)
    # ------------------------------------------------------------------

    def run_full(self) -> Optional[Chromosome]:
        
        sep = "=" * 54

        print(f"\n{sep}")
        print("  MENJALANKAN ALGORITMA GENETIKA")
        print(f"{sep}")
        print(f"  Target         : {self.target}")
        print(f"  Populasi       : {self.population_size}")
        print(f"  Generasi Maks  : {self.max_generations}")
        print(f"  Crossover Rate : {self.crossover_rate}")
        print(f"  Mutation Rate  : {self.mutation_rate}")
        print(f"{sep}")

        # Langkah 1 — Inisialisasi
        self.initialize_population()
        self.population.display("POPULASI AWAL")

        for gen_num in range(1, self.max_generations + 1):
            print(f"\n{sep}")
            print(f"  GENERASI {gen_num}")
            print(f"{sep}")

            # Langkah 2 — Fitness
            self.calculate_fitness()

            # Langkah 3 — Seleksi
            self.perform_selection()

            # Langkah 4 — Crossover
            self.perform_crossover()

            # Langkah 5 — Mutasi
            self.perform_mutation()

            # Langkah 6 — Generasi Baru
            self.create_new_generation()

            # Langkah 7 — Evaluasi
            if self.is_solved():
                print(
                    f"\n  [OK] Kata '{self.target}' DITEMUKAN"
                    f" pada generasi {self.current_generation}!"
                )
                break

        # Tampilkan ringkasan hasil akhir
        self._display_result()
        return self.best_chromosome

    # ------------------------------------------------------------------
    # Tampilan hasil akhir
    # ------------------------------------------------------------------

    def _display_result(self) -> None:
        sep = "=" * 54
        print(f"\n{sep}")
        print("  === HASIL TERBAIK ===")
        print(f"{sep}")
        if self.best_chromosome:
            print(f"  Target            : {self.target}")
            print(f"  Best Chromosome   : {self.best_chromosome.genes}")
            print(f"  Fitness           : {self.best_chromosome.fitness:.4f}")
            print(f"  Generasi          : {self.current_generation}")
            if self.is_solved():
                print(f"\n  STATUS : Kata Ditemukan!")
            else:
                print(
                    f"\n  STATUS : Kata belum ditemukan. "
                    f"Kandidat terbaik: {self.best_chromosome.genes}"
                )
        print(f"{sep}")
