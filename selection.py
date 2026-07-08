
import random
from typing import List, Tuple

from chromosome import Chromosome


class RouletteWheelSelection:
    
    # ------------------------------------------------------------------
    # Helper internal
    # ------------------------------------------------------------------

    def _build_cumulative(
        self, chromosomes: List[Chromosome]
    ) -> Tuple[float, List[float], List[float]]:
        total: float = sum(c.fitness for c in chromosomes)

        if total == 0.0:
            n = len(chromosomes)
            probs: List[float] = [1.0 / n] * n
        else:
            probs = [c.fitness / total for c in chromosomes]

        cumulative: List[float] = []
        running: float = 0.0
        for p in probs:
            running += p
            cumulative.append(running)

        return total, probs, cumulative

    def _spin(
        self,
        chromosomes: List[Chromosome],
        cumulative: List[float],
        rand_val: float,
    ) -> Chromosome:
       
        for chrom, cum in zip(chromosomes, cumulative):
            if rand_val <= cum:
                return chrom
        return chromosomes[-1]

    # ------------------------------------------------------------------
    # Seleksi tanpa output (digunakan oleh GA pipeline)
    # ------------------------------------------------------------------

    def select_all(self, chromosomes: List[Chromosome], n: int) -> List[Chromosome]:
       
        _, _, cumulative = self._build_cumulative(chromosomes)
        selected: List[Chromosome] = []
        for _ in range(n):
            rand_val = random.random()
            chosen = self._spin(chromosomes, cumulative, rand_val)
            selected.append(chosen.copy())
        return selected

    # ------------------------------------------------------------------
    # Seleksi dengan output detail (digunakan Menu 6)
    # ------------------------------------------------------------------

    def display_selection(self, chromosomes: List[Chromosome]) -> List[Chromosome]:
        total, probs, cumulative = self._build_cumulative(chromosomes)

        print("\n=== ROULETTE WHEEL SELECTION ===")
        print(f"Total Fitness : {total:.4f}")
        print()
        print(
            f"{'No':<5}  {'Kromosom':<12}  {'Fitness':<10}  "
            f"{'Probabilitas':<14}  {'Kumulatif':<10}"
        )
        print("-" * 62)

        for idx, (chrom, prob, cum) in enumerate(
            zip(chromosomes, probs, cumulative), start=1
        ):
            print(
                f"  {idx:<4}  {chrom.genes:<12}  {chrom.fitness:<10.4f}  "
                f"{prob:<14.4f}  {cum:.4f}"
            )

        print("-" * 62)

        print("\nProses Pemilihan (Bilangan Random → Individu Terpilih):")
        print("-" * 50)

        selected: List[Chromosome] = []
        for i in range(len(chromosomes)):
            rand_val = random.random()
            chosen = self._spin(chromosomes, cumulative, rand_val)
            selected.append(chosen.copy())
            print(f"  [{i + 1:>2}]  Random: {rand_val:.4f}  →  Terpilih: {chosen.genes}")

        print("-" * 50)
        print(f"Total individu terpilih : {len(selected)}")
        return selected
