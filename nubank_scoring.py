# ============================================================
# SIMULACIÓN SCORING CREDITICIO — NUBANK (CASO ACADÉMICO)
# Incluye:
# - Pseudonimización (protección de identidad)
# - Modelo simple de scoring
# - Decisión automatizada
# - Logging auditable
# ============================================================

import hashlib
import json
import datetime
import uuid

# ------------------------------------------------------------
# 1. PSEUDONIMIZACIÓN
# ------------------------------------------------------------
def pseudonymize(identifier: str, salt: str = "NUBANK_SALT_2026") -> str:
    return hashlib.sha256((salt + identifier).encode()).hexdigest()

# ------------------------------------------------------------
# 2. FUNCIÓN DE SCORING (SIMPLIFICADA)
# Variables: ingresos, gastos, mora histórica
# ------------------------------------------------------------
def calcular_score(ingresos, gastos, mora):
    score = ingresos - gastos - (mora * 200000)
    return score

# ------------------------------------------------------------
# 3. DECISIÓN AUTOMATIZADA
# ------------------------------------------------------------
def tomar_decision(score):
    if score > 500000:
        return "aprobado", ["PERFIL APROBADO"]
    else:
        return "rechazado", ["PERFIL RECHAZADO"]

# ------------------------------------------------------------
# 4. LOGGING (TRAZABILIDAD)
# ------------------------------------------------------------
def generar_log(user_hash, score, decision, razones):
    log = {
        "event_id": str(uuid.uuid4()),
        "timestamp": datetime.datetime.now().isoformat(),
        "user_id_hash": user_hash,
        "score": score,
        "decision": decision,
        "reason_codes": razones
    }
    
    print(json.dumps(log, indent=4))
    return log

# ------------------------------------------------------------
# 5. EJECUCIÓN DEL SISTEMA
# ------------------------------------------------------------
if __name__ == "__main__":
    
    # Usuario (dato sensible)
    usuario_id = "CC123456789"
    
    # Pseudonimización
    usuario_hash = pseudonymize(usuario_id)
    
    # Datos financieros simulados
    ingresos = 2500000
    gastos = 1200000
    mora = 1
    
    # Cálculo de score
    score = calcular_score(ingresos, gastos, mora)
    
    # Decisión
    decision, razones = tomar_decision(score)
    
    # Generación de log
    generar_log(usuario_hash, score, decision, razones)