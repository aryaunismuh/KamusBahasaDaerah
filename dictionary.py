import json
import os
from typing import Dict, List, Optional


class KamusEntry:

    def __init__(self, indonesia: str, daerah: str) -> None:
        self.indonesia: str = indonesia.upper()
        self.daerah: str = daerah.upper()

    def to_dict(self) -> Dict[str, str]:

        return {"indonesia": self.indonesia, "daerah": self.daerah}

    def __str__(self) -> str:
        return f"Indonesia: {self.indonesia:<15} | Daerah (Konjo): {self.daerah}"

    def __repr__(self) -> str:
        return self.__str__()

    def __init__(self, json_file: str = "dictionary.json") -> None:
    
        self.json_file: str = json_file
        self.entries: List[KamusEntry] = []
        self._load()

    # ------------------------------------------------------------------
    # Pemuatan data
    # ------------------------------------------------------------------

    def _load(self) -> None:
       
        if os.path.exists(self.json_file):
            try:
                with open(self.json_file, "r", encoding="utf-8") as f:
                    data: dict = json.load(f)
                self.entries = [
                    KamusEntry(item["indonesia"], item["daerah"])
                    for item in data.get("kamus", [])
                ]
                print(
                    f"[INFO] Kamus dimuat dari '{self.json_file}' "
                    f"({len(self.entries)} entri)."
                )
                return
            except (json.JSONDecodeError, KeyError, IOError) as exc:
                print(
                    f"[WARN] Gagal membaca '{self.json_file}': {exc}. "
                    f"Menggunakan data default."
                )
        else:
            print(
                f"[INFO] '{self.json_file}' tidak ditemukan. "
                f"Menggunakan data default."
            )

        # Fallback ke data bawaan
        self.entries = [
            KamusEntry(indo, daerah) for indo, daerah in self._DEFAULT_DATA
        ]
        print(f"[INFO] Data default dimuat ({len(self.entries)} entri).")

    # ------------------------------------------------------------------
    # Tampilan
    # ------------------------------------------------------------------

    def display_all(self) -> None:
        print("\n=== KAMUS BAHASA DAERAH (KONJO) ===")
        print(f"{'No':<5}  {'Indonesia':<15}  {'Bahasa Konjo':<15}")
        print("-" * 42)
        for idx, entry in enumerate(self.entries, start=1):
            print(f"  {idx:<4}  {entry.indonesia:<15}  {entry.daerah:<15}")
        print("-" * 42)
        print(f"Total : {len(self.entries)} kata")

    # ------------------------------------------------------------------
    # Pencarian
    # ------------------------------------------------------------------

    def search(self, keyword: str) -> Optional[KamusEntry]:
        keyword_upper: str = keyword.upper()
        for entry in self.entries:
            if entry.indonesia == keyword_upper:
                return entry
        return None

    # ------------------------------------------------------------------
    # Utilitas
    # ------------------------------------------------------------------

    def get_all_indonesian_words(self) -> List[str]:
        return [e.indonesia for e in self.entries]

    def get_all_daerah_words(self) -> List[str]:
        return [e.daerah for e in self.entries]
