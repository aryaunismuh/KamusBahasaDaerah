"""
mutation.py
===========
Modul untuk implementasi Mutasi dalam Algoritma Genetika.

Pada mutasi, setiap gen (karakter) dalam kromosom memiliki peluang
sebesar ``mutation_rate`` untuk diganti dengan karakter acak A-Z.
Mutasi menjaga keragaman genetik populasi dan mencegah konvergensi
prematur ke solusi lokal.

Contoh:
    Kromosom  : M A K A N
    Mutasi    : gen ke-2 (A) → Q
    Hasil     : M A Q A N
"""
import random
import string
from typing import List

from chromosome import Chromosome


class Mutation:

    def __init__(self, mutation_rate: float = 0.1) -> None:
        """
        Inisialisasi Mutation.

        Args:
            mutation_rate: Probabilitas mutasi per karakter gen.
        """
        self.mutation_rate: float = mutation_rate

    # ------------------------------------------------------------------
    # Mutasi tunggal
    # ------------------------------------------------------------------

    def mutate(self, chromosome: Chromosome) -> Chromosome:
       
        genes: List[str] = list(chromosome.genes)
        for i in range(len(genes)):
            if random.random() < self.mutation_rate:
                genes[i] = random.choice(string.ascii_uppercase)
        return Chromosome(genes="".join(genes))

    # ------------------------------------------------------------------
    # Mutasi batch tanpa output (digunakan pipeline GA)
    # ------------------------------------------------------------------

    def mutate_all(self, chromosomes: List[Chromosome]) -> List[Chromosome]:
        
        return [self.mutate(c) for c in chromosomes]

    # ------------------------------------------------------------------
    # Mutasi batch dengan output detail (digunakan Menu 8)
    # ------------------------------------------------------------------

    def display_mutation(self, chromosomes: List[Chromosome]) -> List[Chromosome]:
       
        print("\n=== MUTATION ===")
        print(f"Mutation Rate : {self.mutation_rate}")
        print()
        print(f"{'No':<5}  {'Sebelum':<14}  {'Sesudah':<14}  {'Perubahan'}")
        print("-" * 68)

        mutated_list: List[Chromosome] = []

        for idx, chrom in enumerate(chromosomes, start=1):
            before: str = chrom.genes
            result: Chromosome = self.mutate(chrom)
            after: str = result.genes

            changes: List[str] = [
                f"[pos {j}] {b}→{a}"
                for j, (b, a) in enumerate(zip(before, after))
                if b != a
            ]
            change_str: str = ", ".join(changes) if changes else "tidak ada mutasi"

            print(f"  {idx:<4}  {before:<14}  {after:<14}  {change_str}")
            mutated_list.append(result)

        print("-" * 68)
        mutated_count = sum(
            1
            for orig, res in zip(chromosomes, mutated_list)
            if orig.genes != res.genes
        )
        print(f"Kromosom termutasi : {mutated_count} dari {len(chromosomes)}")
        return mutated_list
