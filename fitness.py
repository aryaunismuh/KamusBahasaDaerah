from typing import List
from chromosome import Chromosome


class FitnessCalculator:

    def __init__(self, target: str) -> None:
        self.target: str = target.upper()

    # ------------------------------------------------------------------
    # Perhitungan fitness
    # ------------------------------------------------------------------

    def calculate(self, chromosome: Chromosome) -> float:
        if len(chromosome.genes) != len(self.target):
            chromosome.fitness = 0.0
            return 0.0

        matches = sum(
            1
            for gene, tgt in zip(chromosome.genes, self.target)
            if gene == tgt
        )
        chromosome.fitness = matches / len(self.target)
        return chromosome.fitness

    def calculate_all(self, chromosomes: List[Chromosome]) -> List[float]:
        return [self.calculate(c) for c in chromosomes]

    # ------------------------------------------------------------------
    # Tampilan
    # ------------------------------------------------------------------

    def display_fitness(self, chromosomes: List[Chromosome]) -> None:
    
        print("\n=== FITNESS ===")
        print(f"Target : {self.target}")
        print("-" * 58)
        print(f"{'No':<5}  {'Kromosom':<14}  {'Cocok':<12}  {'Fitness':<10}")
        print("-" * 58)

        for idx, chrom in enumerate(chromosomes, start=1):
            matches = sum(
                1 for g, t in zip(chrom.genes, self.target) if g == t
            )
            ratio = f"{matches}/{len(self.target)}"
            print(
                f"  {idx:<4}  {chrom.genes:<14}  {ratio:<12}  {chrom.fitness:.4f}"
            )

        print("-" * 58)
        best = max(chromosomes, key=lambda c: c.fitness)
        print(f"Best   : {best.genes}  |  Fitness: {best.fitness:.4f}")
        print("-" * 58)
