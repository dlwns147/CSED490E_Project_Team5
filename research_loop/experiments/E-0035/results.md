# Results — E-0035 HEADROOM-3 (2026-12-02 06:23 UTC; python poc/headroom.py run on gpu-server CPU, stored rows; KA passed: joint 186/200)

```
[Euler] population 170 (expected 170), rows complete True, duplicates 0; zero-token / error rows 0
   K=2: H = O_K - ONE = +7.14 [+5.10, +9.27] (simultaneous)  -> HEADROOM (C-0041 refuted)
        descriptive: U(ONE) 46.22, mean O_K 53.36; pass@1 51.5%, pass@2 59.1% (+7.6); O_K - ASC-2 +11.59 [+9.43, +13.92]
        descriptive: O_K - PHP = +5.71 [+0.84, +10.95] on 170 problems; U(PHP) 47.64
   K=3: H = O_K - ASC-2 = +14.30 [+11.23, +17.60] (simultaneous)  -> HEADROOM (C-0041 refuted)
        descriptive: U(ASC-2) 41.77, mean O_K 56.07; pass@1 51.5%, pass@3 62.2% (+10.7); O_K - ASC-2 +14.30 [+11.22, +17.58]
        descriptive: O_K - PHP = +8.43 [+3.51, +13.85] on 170 problems; U(PHP) 47.64
[OR] population 2596 (expected 2,596), missing/duplicate rows 0; zero-token / error rows 0
   K=2: H = O_K - ONE = +2.85 [+2.37, +3.35] (simultaneous)  -> HEADROOM (C-0041 refuted)
        descriptive: U(ONE) 82.38, mean O_K 85.23; pass@1 83.0%, pass@2 85.8% (+2.9); O_K - ASC-2 +2.73 [+2.16, +3.33]
        descriptive: O_K - PHP = +2.63 [+1.82, +3.52] on 2596 problems; U(PHP) 82.60
   K=3: H = O_K - ASC-2 = +3.89 [+3.02, +4.80] (simultaneous)  -> HEADROOM (C-0041 refuted)
        descriptive: U(ASC-2) 82.50, mean O_K 86.39; pass@1 83.0%, pass@3 87.0% (+4.1); O_K - ASC-2 +3.89 [+3.06, +4.80]
        descriptive: O_K - PHP = +3.79 [+2.84, +4.80] on 2596 problems; U(PHP) 82.60
[MathConstruct] population 276 (expected 276), rows complete True, duplicates 0; graded-right rows whose stored boxed text is empty 43; zero-token / error rows 5
   K=2: H = O_K - ONE = +6.45 [+4.34, +8.79] (simultaneous)  -> HEADROOM (C-0041 refuted)
        descriptive: U(ONE) 77.61, mean O_K 84.06; pass@1 80.2%, pass@2 86.9% (+6.7); O_K - ASC-2 +9.92 [+7.15, +13.17]
   K=3: H = O_K - ASC-2 = +12.32 [+8.72, +16.36] (simultaneous)  -> HEADROOM (C-0041 refuted)
        descriptive: U(ASC-2) 74.14, mean O_K 86.45; pass@1 80.2%, pass@3 89.5% (+9.3); O_K - ASC-2 +12.32 [+8.74, +16.32]
```
