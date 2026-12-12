"""ATLAS Genetics Lab - CRISPR Target Finder (v6.2.0)."""
VERSION = "6.2.0"

class CRISPRFinder:
    @staticmethod
    def find_pam_sequences(dna: str, pam: str = "NGG") -> list[int]:
        """Finds potential Cas9 cut sites (PAM sequences)."""
        dna = dna.upper()
        sites = []
        for i in range(len(dna) - 2):
            chunk = dna[i:i+3]
            # N matches any nucleotide
            if chunk[1:] == pam[1:]:
                sites.append(i)
        return sites

def self_test() -> bool:
    # Sequence has 'AGG' at index 2
    seq = "ATAGGCCT"
    assert CRISPRFinder.find_pam_sequences(seq) == [2]
    print("crispr_target_finder: OK")
    return True

if __name__ == "__main__": self_test()
