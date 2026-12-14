\# Known issues



| ID | Found | Issue | Impact | Gold-set test |

|----|-------|-------|--------|---------------|

| KI-01 | 2026-12-14 | Negation handling lost: old `is\_negated()` removed when moving to CSV-based lookup (HF version) | "Patient denies diabetes" likely returns E11.9 (false positive) | Negation cases: "no", "denies", "without", "negative for" |

| KI-02 | 2026-12-14 | HCC numbers are CMS-HCC V24, not V28 (E11.9→19, C92.00→8) | Wrong HCC and RAF for current payment year | Every gold note checked against the V28 mapping |

| KI-03 | 2026-12-14 | README uses N18.3, invalid since Oct 2020 (now N18.30/N18.31/N18.32) | Invalid code output | CKD stage 3 notes, with and without 3a/3b specified |

| KI-04 | 2026-12-14 | Old dictionary mapped I10 (hypertension) to an HCC; I10 is not a payment HCC | False HCC | Note with hypertension only → expect no HCC |

