
from typing import List

from chromosome import Chromosome


class Population:
   

    def __init__(self, size: int, chromosome_length: int) -> None:
        
        self.size: int = size
        self.chromosome_length: int = chromosome_length
        self.chromosomes: List[Chromosome] = []
        self.generation: int = 0

    # ------------------------------------------------------------------
    # Inisialisasi
    # ------------------------------------------------------------------

    def initialize(self) -> None:
        
        self.chromosomes = [
            Chromosome(length=self.chromosome_length) for _ in range(self.size)
        ]
        self.generation = 0

    # ------------------------------------------------------------------
    # Operasi populasi
    # ------------------------------------------------------------------

    def get_best(self) -> Chromosome:
       
        return max(self.chromosomes, key=lambda c: c.fitness)

    def set_chromosomes(self, chromosomes: List[Chromosome], generation: int) -> None:
        
        self.chromosomes = list(chromosomes[: self.size])
        while len(self.chromosomes) < self.size:
            self.chromosomes.append(Chromosome(length=self.chromosome_length))
        self.generation = generation

    # ------------------------------------------------------------------
    # Tampilan
    # ------------------------------------------------------------------

    def display(self, title: str = "POPULASI") -> None:
       
        print(f"\n=== {title} ===")
        print(f"Generasi ke-{self.generation}  |  Ukuran Populasi: {self.size}")
        print("-" * 45)
        for idx, chrom in enumerate(self.chromosomes, start=1):
            fitness_info = (
                f"  |  Fitness: {chrom.fitness:.4f}" if chrom.fitness > 0 else ""
            )
            print(f"  {idx:>2}. {chrom.genes}{fitness_info}")
        print("-" * 45)
