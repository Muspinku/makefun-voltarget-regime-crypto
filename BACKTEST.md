# BACKTEST — Vol-Target Regime Trader (predicted-crypto-race-01)

Tanggal: 22 Des 2026. Data: Binance USDT hourly BTC/ETH/SOL, 220 hari
(2026-05-16 s/d 2026-12-22; harga sangat dekat Kraken, feed live bot
tetap Kraken 15m). Simulasi persis struktur lomba: 209 window 24 jam
mulai 12:00Z tiap hari, split 12–24Z dan 00–12Z, equity $100k,
MPPM gamma=10 (rf=0), biaya 11,5bp/sisi (roundtrip ~23bp), stress
1,75x biaya. Step simulasi 1 jam (live 5 menit untuk guard/exit;
rebalance sinyal 6 jam sekali di keduanya). Stop dicek per jam di
simulasi, jadi slippage stop intra-jam tidak terwakili penuh.
Parameter ditetapkan a priori dari doktrin juri; yang dipilih dari
data hanya cadence rebalance + band + budget biaya (plateau lebar,
bukan puncak tunggal). Edge di-shrink 50% di gate/sizing.

## Hasil utama (209 window)

| Strategi | Median MPPM | Mean MPPM | % MPPM>0 | Desil terburuk | p90 MPPM | Max MPPM | Median ret | Median DD | DD terburuk | Median biaya |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Vol-target (biaya 23bp) | -0,036 | -0,046 | 36,4% | -1,231 | 1,237 | 3,911 | -0,020% | 0,313% | 1,62% | $102 |
| Vol-target stress 1,75x | -0,140 | -0,154 | 30,6% | -1,375 | 1,173 | 3,240 | -0,075% | 0,331% | 1,73% | $174 |
| Baseline 12% long-only | -0,104 | -0,096 | 17,2% | -0,375 | 0,076 | 1,843 | -0,057% | 0,098% | 0,37% | $50 |
| Baseline stress 1,75x | -0,165 | -0,166 | 10,5% | -0,500 | 0,009 | 1,802 | -0,090% | 0,127% | 0,39% | $87 |

Pairwise window sama: vol-target mengalahkan baseline di 50,3%
window, tapi ekor kanannya jauh lebih gemuk (p90 1,24 vs 0,08;
P(MPPM>1) jauh di atas baseline) — itu yang dibeli untuk turnamen
juara 1, sesuai doktrin Vonis-2: median dikorbankan sedikit demi
ekor kanan, ekor kiri dipotong guard (DD terburuk 1,62%, tidak ada
window ruin/likuidasi).

Temuan churn (alasan cadence 6 jam): versi rebalance tiap jam
median traded $191k, biaya $220, median MPPM -0,340. Rebalance
6 jam: traded $89k, biaya $102, median MPPM -0,036, p90 tetap
~1,24. Gate entry 70bp (3x roundtrip) mengalahkan gate lebih
longgar di median dan mean.

## Per regime awal window (vol-target, biaya normal)

| Regime | n | Median MPPM | Mean | % >0 | p90 |
|---|---:|---:|---:|---:|---:|
| strong_up | 54 | -0,026 | -0,011 | 44,4% | 1,266 |
| up | 29 | 0,000 | -0,226 | 27,6% | 0,894 |
| chop | 28 | -0,184 | -0,173 | 25,0% | 0,601 |
| down | 49 | 0,000 | +0,017 | 34,7% | 1,237 |
| strong_down | 49 | -0,082 | +0,031 | 40,8% | 1,905 |

Short sleeve bekerja: regime down/strong_down mean positif.
Kelemahan jujur: chop dan up-lemah (sinyal long masuk terlambat
lalu mean-revert). Paruh pertama vs kedua data mirip
(median -0,085 vs -0,003) — tidak ada tanda overfit satu periode,
tapi juga tidak ada edge median positif yang terbukti.

## Batas jujur

Median MPPM masih sedikit negatif dan % window positif 36% —
gerbang contoh juri (median >0, >=60% positif) TIDAK tercapai;
tidak ada varian yang diuji (gate, cadence, scale, long-only,
sign-flip) yang mencapainya, karena biaya 23bp roundtrip melawan
sinyal 24 jam memang seberat itu. Yang terbukti: strategi ini
mengalahkan baseline 12% di median, mean, % positif, dan ekor
kanan, dengan risiko terburuk terukur. Peluang paid/juara tetap
bergantung ekor kanan + regime hari lomba; cash (MPPM 0) tidak
paid, jadi eksposur terkalibrasi tetap pilihan yang benar.
Short di venue belum terbukti diterima; bot mencatat penolakan
dan beralih ke cash-hedge bila ditolak.
