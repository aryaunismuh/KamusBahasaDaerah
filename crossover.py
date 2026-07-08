import random
from typing import List, Tuple

from chromosome import Chromosome


class OnePointCrossover:
    def __init__(self, crossover_rate: float = 0.8) -> None:
        self.crossover_rate: float = crossover_rate
   
    def crossover(
        self, parent1: Chromosome, parent2: Chromosome
    ) -> Tuple[Chromosome, Chromosome]:
    
        if random.random() > self.crossover_rate:
            return parent1.copy(), parent2.copy()

        length = len(parent1.genes)
        cut = random.randint(1, length - 1)

        genes1 = parent1.genes[:cut] + parent2.genes[cut:]
        genes2 = parent2.genes[:cut] + parent1.genes[cut:]

        return Chromosome(genes=genes1), Chromosome(genes=genes2)

    # ------------------------------------------------------------------
    # Crossover batch tanpa output (digunakan pipeline GA)
    # ------------------------------------------------------------------

    def crossover_all(self, parents: List[Chromosome]) -> List[Chromosome]:
        
        children: List[Chromosome] = []
        for i in range(0, len(parents) - 1, 2):
            c1, c2 = self.crossover(parents[i], parents[i + 1])
            children.extend([c1, c2])
        if len(parents) % 2 != 0:
            children.append(parents[-1].copy())
        return children

    # ------------------------------------------------------------------
    # Crossover batch dengan output detail (digunakan Menu 7)
    # ------------------------------------------------------------------

    def display_crossover(self, parents: List[Chromosome]) -> List[Chromosome]:
        
        print("\n=== ONE POINT CROSSOVER ===")
        print(f"Crossover Rate : {self.crossover_rate}")
        print()

        children: List[Chromosome] = []
        pair_num: int = 1

        for i in range(0, len(parents) - 1, 2):
            p1 = parents[i]
            p2 = parents[i + 1]
            rand_val = random.random()

            print(f"Pasangan {pair_num} :")
            print(f"  Parent 1  : {p1.genes}")
            print(f"  Parent 2  : {p2.genes}")
            print(f"  Random    : {rand_val:.4f}  (Rate: {self.crossover_rate})")

            if rand_val <= self.crossover_rate:
                length = len(p1.genes)
                cut = random.randint(1, length - 1)

                genes1 = p1.genes[:cut] + p2.genes[cut:]
                genes2 = p2.genes[:cut] + p1.genes[cut:]

                c1 = Chromosome(genes=genes1)
                c2 = Chromosome(genes=genes2)

                print(f"  Cut Point : {cut}")
                print(
                    f"  Child 1   : {p1.genes[:cut]}|{p2.genes[cut:]}"
                    f"  →  {genes1}"
                )
                print(
                    f"  Child 2   : {p2.genes[:cut]}|{p1.genes[cut:]}"
                    f"  →  {genes2}"
                )
            else:
                c1 = p1.copy()
                c2 = p2.copy()
                print(f"  Status    : Tidak terjadi crossover (parent dipertahankan)")
                print(f"  Child 1   : {c1.genes}")
                print(f"  Child 2   : {c2.genes}")

            print()
            children.extend([c1, c2])
            pair_num += 1

        if len(parents) % 2 != 0:
            last = parents[-1].copy()
            children.append(last)
            print(f"Parent sisa (ganjil) : {last.genes}  →  disalin langsung")

        return children
