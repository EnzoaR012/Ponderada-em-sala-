# ------------------------------------------------------------
# RC - Gerar gráficos (carga no C, descarga no R e comparação)
# Requisitos: Python 3 + matplotlib (pip install matplotlib)
# ------------------------------------------------------------

import re
import matplotlib.pyplot as plt

# ⬇️ SEUS DADOS (cole mais linhas se quiser)
# Formato por linha: <tempo_ms> <VR> <VC>
RAW = """
12432 1.02 3.98
12833 0.98 4.02
13234 0.94 4.06
13635 0.90 4.10
14036 0.87 4.13
14437 0.84 4.16
14838 0.81 4.19
15240 0.77 4.23
15641 0.74 4.26
16041 0.71 4.29
16443 0.68 4.32
"""

# --------- Parse ---------
t_ms, vR, vC = [], [], []
for line in RAW.strip().splitlines():
    line = line.strip()
    if not line:
        continue
    line = line.replace(",", ".")              # aceita vírgula decimal
    parts = re.split(r"[;\s]+", line)          # separa por ; ou espaços/tabs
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
vR   = [vR[i]   for i in ordem]
vC   = [vC[i]   for i in ordem]
t0 = t_ms[0]
t_s = [(t - t0)/1000.0 for t in t_ms]          # ms -> s

# --------- Gráfico 1: Carga no Capacitor (Vc) ---------
plt.figure()
plt.plot(t_s, vC, label="Tensão no C (Vc)")
plt.title("Carga no Capacitor (C)")
plt.xlabel("Tempo (s)")
plt.ylabel("Tensão (V)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("carga_capacitor.png", dpi=150)

# --------- Gráfico 2: Descarga no Resistor (Vr) ---------
plt.figure()
plt.plot(t_s, vR, label="Tensão no R (Vr)")
plt.title("Descarga no Resistor (R)")
plt.xlabel("Tempo (s)")
plt.ylabel("Tensão (V)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("descarga_resistor.png", dpi=150)

# --------- Gráfico 3: Comparação Vc vs Vr ---------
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
