# ------------------------------------------------------------
# RC - Gerar gráficos a partir do texto do Monitor Serial
# Requisitos: Python 3 + matplotlib (pip install matplotlib)
# Formato por linha: <tempo_ms> <VR> <VC>   (separado por espaço, tab ou ;)
# Ex.: 0 5.00 0.00
# ------------------------------------------------------------

import re
import matplotlib.pyplot as plt

# ⬇️ COLE SEUS DADOS AQUI (substitua o conteúdo entre as aspas)
RAW = """
0 5.00 0.00
401 3.34 1.66
803 2.24 2.76
1205 1.50 3.50
1607 1.00 4.00
2010 0.67 4.33
2412 0.45 4.55
"""

# ---------- Parse ----------
t_ms, vR, vC = [], [], []
for line in RAW.strip().splitlines():
    line = line.strip()
    if not line:
        continue
    line = line.replace(",", ".")  # aceita vírgula decimal
    parts = re.split(r"[;\s]+", line)  # separa por ; ou espaços/tabs
    if len(parts) < 3:
        continue
    t_ms.append(float(parts[0]))
    vR.append(float(parts[1]))
    vC.append(float(parts[2]))

if not t_ms:
    raise SystemExit("Sem dados! Cole as linhas do Monitor Serial no bloco RAW.")

# ordena por tempo e normaliza para iniciar em 0 s
ordem = sorted(range(len(t_ms)), key=lambda i: t_ms[i])
t_ms = [t_ms[i] for i in ordem]
vR = [vR[i] for i in ordem]
vC = [vC[i] for i in ordem]
t0 = t_ms[0]
t_s = [(t - t0)/1000.0 for t in t_ms]  # ms -> s

# ---------- Gráfico 1: Carga no Capacitor (Vc) ----------
plt.figure()
plt.plot(t_s, vC, label="Tensão no C (Vc)")
plt.title("Carga no Capacitor (C)")
plt.xlabel("Tempo (s)")
plt.ylabel("Tensão (V)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("carga_capacitor.png", dpi=150)

# ---------- Gráfico 2: Descarga no Resistor (Vr) ----------
plt.figure()
plt.plot(t_s, vR, label="Tensão no R (Vr)")
plt.title("Descarga no Resistor (R)")
plt.xlabel("Tempo (s)")
plt.ylabel("Tensão (V)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("descarga_resistor.png", dpi=150)

# ---------- Gráfico 3: Comparação Vc vs Vr ----------
plt.figure()
plt.plot(t_s, vC, label="Vc (no C)")
plt.plot(t_s, vR, label="Vr (no R)")
plt.title("Comparação: C vs R")
plt.xlabel("Tempo (s)")
plt.ylabel("Tensão (V)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("comparacao_vc_vr.png", dpi=150)

plt.show()

# (opcional) checar se Vr + Vc ≈ Vcc
soma = [a + b for a, b in zip(vR, vC)]
print("Média de (Vr + Vc):", sum(soma)/len(soma))
