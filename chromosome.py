
import random
import string


class Chromosome:
   
    def __init__(self, genes: str = "", length: int = 0) -> None:
        """
        Inisialisasi kromosom.

        Jika ``genes`` diberikan, kromosom diinisialisasi dengan gen tersebut.
        Jika tidak, gen dibangkitkan secara acak sepanjang ``length``.

        Args:
            genes  : String karakter gen (dikonversi ke huruf besar).
            length : Panjang gen acak yang diinginkan (digunakan jika
                     ``genes`` kosong).
        """
        if genes:
            self.genes: str = genes.upper()
        elif length > 0:
            self.genes: str = self._random_genes(length)
        else:
            self.genes: str = ""

        self.fitness: float = 0.0

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _random_genes(self, length: int) -> str:
      
        return "".join(random.choice(string.ascii_uppercase) for _ in range(length))

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def copy(self) -> "Chromosome":
       
        clone = Chromosome(genes=self.genes)
        clone.fitness = self.fitness
        return clone

    # ------------------------------------------------------------------
    # Dunder
    # ------------------------------------------------------------------

    def __str__(self) -> str:
        return f"Chromosome(genes={self.genes!r}, fitness={self.fitness:.4f})"

    def __repr__(self) -> str:
        return self.__str__()
