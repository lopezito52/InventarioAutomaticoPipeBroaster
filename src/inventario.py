# src/inventario.py
# Lógica central del sistema de inventario - Pipe Broaster

INVENTARIO_INICIAL = {
    # Carnes (en unidades / porciones)
    "pollo_entero":        {"nombre": "Pollo Entero",         "cantidad": 30,  "unidad": "unid",  "minimo": 10},
    "pollo_cuarto":        {"nombre": "Cuarto de Pollo",      "cantidad": 60,  "unidad": "unid",  "minimo": 20},
    "pechuga":             {"nombre": "Pechuga de Pollo",     "cantidad": 20,  "unidad": "unid",  "minimo": 8},
    "carne_hamburguesa":   {"nombre": "Carne Hamburguesa",    "cantidad": 25,  "unidad": "unid",  "minimo": 10},
    "cerdo_costilla":      {"nombre": "Costillas Cerdo",      "cantidad": 10,  "unidad": "kg",    "minimo": 3},
    "chuleta_cerdo":       {"nombre": "Chuleta Cerdo",        "cantidad": 10,  "unidad": "unid",  "minimo": 4},
    "chorizo":             {"nombre": "Chorizo",              "cantidad": 30,  "unidad": "unid",  "minimo": 10},
    "chicharron":          {"nombre": "Chicharrón",           "cantidad": 2,   "unidad": "kg",    "minimo": 0.5},
    "mojarra":             {"nombre": "Mojarra",              "cantidad": 10,  "unidad": "unid",  "minimo": 4},
    "bagre":               {"nombre": "Bagre",                "cantidad": 8,   "unidad": "unid",  "minimo": 3},
    # Arroz y granos
    "arroz_blanco":        {"nombre": "Arroz Blanco",         "cantidad": 20,  "unidad": "kg",    "minimo": 5},
    "arroz_oriental":      {"nombre": "Arroz Oriental (prep)","cantidad": 15,  "unidad": "porciones","minimo": 5},
    "arroz_paisa":         {"nombre": "Arroz Paisa (prep)",   "cantidad": 15,  "unidad": "porciones","minimo": 5},
    # Acompañamientos
    "papa_francesa":       {"nombre": "Papa Francesa",        "cantidad": 10,  "unidad": "kg",    "minimo": 3},
    "papa_salada":         {"nombre": "Papa Salada",          "cantidad": 60,  "unidad": "unid",  "minimo": 20},
    "papa_criolla":        {"nombre": "Papa Criolla",         "cantidad": 5,   "unidad": "kg",    "minimo": 2},
    "yuca":                {"nombre": "Yuca",                 "cantidad": 8,   "unidad": "kg",    "minimo": 3},
    "patacon":             {"nombre": "Patacón (unid)",       "cantidad": 80,  "unidad": "unid",  "minimo": 30},
    "platano_maduro":      {"nombre": "Plátano Maduro",       "cantidad": 20,  "unidad": "unid",  "minimo": 8},
    # Ensalada y vegetales
    "ensalada":            {"nombre": "Porción Ensalada",     "cantidad": 50,  "unidad": "porciones","minimo": 15},
    "mazorca":             {"nombre": "Mazorca",              "cantidad": 10,  "unidad": "unid",  "minimo": 4},
    # Panadería / Masas
    "arepa":               {"nombre": "Arepa",                "cantidad": 80,  "unidad": "unid",  "minimo": 30},
    "pan_hamburguesa":     {"nombre": "Pan Hamburguesa",      "cantidad": 25,  "unidad": "unid",  "minimo": 10},
    "rollo_chino":         {"nombre": "Rollo Chino",          "cantidad": 40,  "unidad": "unid",  "minimo": 15},
    "lumpia":              {"nombre": "Lumpia",               "cantidad": 30,  "unidad": "unid",  "minimo": 10},
    # Bebidas
    "gaseosa_15":          {"nombre": "Gaseosa 1.5L",         "cantidad": 24,  "unidad": "unid",  "minimo": 8},
    "gaseosa_25":          {"nombre": "Gaseosa 2.5L",         "cantidad": 12,  "unidad": "unid",  "minimo": 4},
    "gaseosa_personal":    {"nombre": "Gaseosa Personal",     "cantidad": 48,  "unidad": "unid",  "minimo": 15},
    "cerveza":             {"nombre": "Cerveza",              "cantidad": 24,  "unidad": "unid",  "minimo": 6},
    "agua":                {"nombre": "Agua Botella",         "cantidad": 20,  "unidad": "unid",  "minimo": 6},
    "jugo_botella":        {"nombre": "Jugo Botella 350ml",   "cantidad": 30,  "unidad": "unid",  "minimo": 10},
    # Salsas y condimentos
    "sobre_miel_salsa":    {"nombre": "Sobre Miel/Salsa",     "cantidad": 200, "unidad": "unid",  "minimo": 60},
    "salsa_soya":          {"nombre": "Salsa Soya",           "cantidad": 3,   "unidad": "litros","minimo": 1},
    # Lácteos
    "queso":               {"nombre": "Queso",                "cantidad": 3,   "unidad": "kg",    "minimo": 1},
    # Empaque
    "caja_llevar":         {"nombre": "Caja para Llevar",     "cantidad": 100, "unidad": "unid",  "minimo": 30},
    "icopor":              {"nombre": "Icopor",               "cantidad": 50,  "unidad": "unid",  "minimo": 15},
    "vaso_icopor":         {"nombre": "Vaso/Icopor/Bolsa",    "cantidad": 100, "unidad": "unid",  "minimo": 30},
}

# Recetas: qué consume cada plato del inventario
# Formato: "nombre_plato": {"insumo": cantidad_consumida, ...}
RECETAS = {
    "POLLO BROASTER": {
        "pollo_entero": 1, "arepa": 3, "sobre_miel_salsa": 2
    },
    "POLLO BROASTER+ 1,5": {
        "pollo_entero": 1, "arepa": 3, "sobre_miel_salsa": 2, "gaseosa_15": 1
    },
    "MEDIO POLLO BROASTER": {
        "pollo_cuarto": 2, "arepa": 2, "sobre_miel_salsa": 1
    },
    "CUARTO POLLO BROASTER": {
        "pollo_cuarto": 1, "arepa": 1, "sobre_miel_salsa": 1
    },
    "CUARTO POLLO BROASTER PP": {
        "pollo_cuarto": 1, "arepa": 1, "sobre_miel_salsa": 1
    },
    "BANDEJA CON POLLO BROASTER": {
        "pollo_cuarto": 2, "yuca": 0.2, "patacon": 2, "arroz_blanco": 0.25, "ensalada": 1, "sobre_miel_salsa": 1
    },
    "COMBO 1     (1)": {
        "pollo_entero": 1, "yuca": 0.2, "patacon": 2, "arepa": 2, "sobre_miel_salsa": 1
    },
    "COMBO 1B     (1) + gas 1,5": {
        "pollo_entero": 1, "yuca": 0.2, "patacon": 2, "arepa": 2, "sobre_miel_salsa": 1, "gaseosa_15": 1
    },
    "COMBO 2    (1/2)": {
        "pollo_cuarto": 2, "yuca": 0.3, "patacon": 3, "arepa": 2, "sobre_miel_salsa": 1
    },
    "COMBO 3    (1/4)": {
        "pollo_cuarto": 1, "yuca": 0.2, "patacon": 2, "gaseosa_personal": 1, "arepa": 1, "sobre_miel_salsa": 1
    },
    "COMBO 3 B   (1/4) FRANCESA": {
        "pollo_cuarto": 1, "papa_francesa": 0.17, "gaseosa_personal": 1, "arepa": 1, "sobre_miel_salsa": 1
    },
    "COMBO 4   (1)": {
        "pollo_entero": 1, "papa_francesa": 0.17, "yuca": 0.2, "patacon": 2, "arepa": 2, "sobre_miel_salsa": 1
    },
    "COMBO 5   (1/2)": {
        "pollo_cuarto": 2, "papa_francesa": 0.17, "yuca": 0.3, "patacon": 3, "arepa": 2, "sobre_miel_salsa": 1
    },
    "COMBO 5B   (1/2) + gas 1,5": {
        "pollo_cuarto": 2, "papa_francesa": 0.17, "yuca": 0.3, "patacon": 3, "arepa": 2, "sobre_miel_salsa": 1, "gaseosa_15": 1
    },
    "COMBO 6   (1) + gas 1,5": {
        "pollo_entero": 1, "papa_francesa": 0.17, "yuca": 0.2, "patacon": 2, "arepa": 2, "gaseosa_15": 1, "sobre_miel_salsa": 1
    },
    "COMBO 7    (1,5)": {
        "pollo_entero": 1, "pollo_cuarto": 2, "papa_francesa": 0.34, "yuca": 0.2, "patacon": 2, "arepa": 2, "sobre_miel_salsa": 2
    },
    "COMBO 8    (1,5) +GAS 2,5": {
        "pollo_entero": 1, "pollo_cuarto": 2, "papa_francesa": 0.34, "yuca": 0.2, "patacon": 2, "arepa": 2, "gaseosa_25": 1, "sobre_miel_salsa": 2
    },
    "COMBO ALAS*5": {
        "pollo_cuarto": 5, "papa_francesa": 0.17, "sobre_miel_salsa": 2
    },
    "COMBO ALAS*3": {
        "pollo_cuarto": 3, "sobre_miel_salsa": 1
    },
    "COMBO ALITAS BBQ": {
        "pollo_cuarto": 4, "papa_francesa": 0.17, "gaseosa_personal": 1
    },
    # Asados
    "POLLO ASADO": {
        "pollo_entero": 1, "papa_salada": 4, "arepa": 3, "sobre_miel_salsa": 2
    },
    "POLLO ASADO+ GAS 1,5": {
        "pollo_entero": 1, "papa_salada": 4, "arepa": 3, "sobre_miel_salsa": 2, "gaseosa_15": 1
    },
    "MEDIO POLLO ASADO": {
        "pollo_cuarto": 2, "papa_salada": 2, "arepa": 2, "sobre_miel_salsa": 1
    },
    "CUARTO POLLO ASADO AP": {
        "pollo_cuarto": 1, "papa_salada": 1, "arepa": 1, "sobre_miel_salsa": 1
    },
    "CUARTO POLLO ASADO PP": {
        "pollo_cuarto": 1, "papa_salada": 1, "arepa": 1, "sobre_miel_salsa": 1
    },
    "BANDEJA  ASADO ": {
        "pollo_cuarto": 2, "papa_salada": 1, "ensalada": 1, "yuca": 0.2, "patacon": 2, "arroz_blanco": 0.25, "sobre_miel_salsa": 1
    },
    # Arroces
    "ARROZ ESPECIAL + 1POLLO  ASADO O FRITO": {
        "arroz_oriental": 1, "pollo_cuarto": 2
    },
    "ARROZ ESPECIAL + 1POLLO  ASADO O FRITO+ GAS 2,5": {
        "arroz_oriental": 1, "pollo_cuarto": 2, "gaseosa_25": 1
    },
    "ARROZ ESPECIAL + 1POLLO  BROASTER": {
        "arroz_oriental": 1, "pollo_cuarto": 2
    },
    "ARROZ ESPECIAL + 1POLLO  BROASTER + GAS 2,5": {
        "arroz_oriental": 1, "pollo_cuarto": 2, "gaseosa_25": 1
    },
    "ARROZ ESPECIAL + MEDIO ASADO/FRITO": {
        "arroz_oriental": 1, "pollo_cuarto": 1
    },
    "ARROZ ESPECIAL + MEDIO ASADO/FRITO + GAS 1,5": {
        "arroz_oriental": 1, "pollo_cuarto": 1, "gaseosa_15": 1
    },
    "ARROZ ESPECIAL + MEDIO BROASTER": {
        "arroz_oriental": 1, "pollo_cuarto": 1
    },
    "ARROZ ESPECIAL + MEDIO BROASTER+ GAS 1,5": {
        "arroz_oriental": 1, "pollo_cuarto": 1, "gaseosa_15": 1
    },
    "ARROZ ESPECIAL +6 ALAS BROASTER": {
        "arroz_oriental": 1, "pollo_cuarto": 3
    },
    "ARROZ ESPECIAL +6 ALAS BROASTER +GAS 1,5": {
        "arroz_oriental": 1, "pollo_cuarto": 3, "gaseosa_15": 1
    },
    "ARROZ ORIENTAL ESPECIAL": {
        "arroz_oriental": 1
    },
    "MEDIO ARROZ ESPECIAL": {
        "arroz_oriental": 0.5
    },
    "MEDIO ARROZ ESPECIAL +3 ALAS BROASTER": {
        "arroz_oriental": 0.5, "pollo_cuarto": 1.5
    },
    "MEDIO ARROZ ESPECIAL +CUARTO POLLO BROASTER": {
        "arroz_oriental": 0.5, "pollo_cuarto": 1
    },
    "MEDIO ARROZ ESPECIAL+ CUARTO ASADO/FRITO": {
        "arroz_oriental": 0.5, "pollo_cuarto": 1
    },
    "ARROZ ORIENTAL +2 ROLLOS": {
        "arroz_oriental": 1, "rollo_chino": 2
    },
    "ARROZ PAISA": {
        "arroz_paisa": 1, "chorizo": 1, "chicharron": 0.1
    },
    "ARROZ PAISA MEDIO": {
        "arroz_paisa": 0.5, "chorizo": 0.5, "chicharron": 0.05
    },
    "ARROZ PAISA+1 BRO+2 FRANC+GAS 1,5": {
        "arroz_paisa": 1, "pollo_entero": 1, "papa_francesa": 0.34, "gaseosa_15": 1
    },
    # Hamburguesas
    "COMBO HAMBURGUESA": {
        "carne_hamburguesa": 1, "pan_hamburguesa": 1, "papa_francesa": 0.17, "gaseosa_personal": 1, "queso": 0.05, "ensalada": 1
    },
    "COMBO HAMBURGUESA DOBLE CARNE": {
        "carne_hamburguesa": 2, "pan_hamburguesa": 1, "papa_francesa": 0.17, "gaseosa_personal": 1, "queso": 0.05, "ensalada": 1
    },
    "COMBO HAMBUR X2": {
        "carne_hamburguesa": 2, "pan_hamburguesa": 2, "papa_francesa": 0.34, "gaseosa_personal": 2, "queso": 0.1, "ensalada": 2
    },
    "HAMBURGUESA SOLA": {
        "carne_hamburguesa": 1, "pan_hamburguesa": 1, "queso": 0.05, "ensalada": 1
    },
    "HAMBURGUESA SOLA DOBLE CARNE": {
        "carne_hamburguesa": 2, "pan_hamburguesa": 1, "queso": 0.05, "ensalada": 1
    },
    # Platos a la carta
    "CHULETA DE CERDO": {
        "chuleta_cerdo": 1, "papa_francesa": 0.17, "yuca": 0.2, "patacon": 2, "ensalada": 1
    },
    "MOJARRA": {
        "mojarra": 1, "papa_francesa": 0.17, "yuca": 0.2, "patacon": 2, "arroz_blanco": 0.25, "ensalada": 1
    },
    "MOJARRA +LIMNDA": {
        "mojarra": 1, "papa_francesa": 0.17, "yuca": 0.2, "patacon": 2, "arroz_blanco": 0.25, "ensalada": 1
    },
    "BAGRE": {
        "bagre": 1, "papa_francesa": 0.34, "yuca": 0.2, "patacon": 2, "arroz_blanco": 0.25, "ensalada": 1
    },
    "CHURRASCO": {
        "papa_francesa": 0.17, "yuca": 0.2, "patacon": 2, "ensalada": 1
    },
    "PECHUGA A LA PLANCHA": {
        "pechuga": 1, "papa_francesa": 0.17, "yuca": 0.2, "patacon": 2, "ensalada": 1
    },
    "PECHUGA A LA PLANCHA GRATINADA": {
        "pechuga": 1, "papa_francesa": 0.17, "yuca": 0.2, "patacon": 2, "ensalada": 1, "queso": 0.08
    },
    "COSTILLITAS DE CERDO": {
        "cerdo_costilla": 0.5, "papa_criolla": 0.2, "yuca": 0.2, "patacon": 2, "ensalada": 1
    },
    "MAZORCADA": {
        "mazorca": 1, "pollo_cuarto": 1, "queso": 0.1, "papa_criolla": 0.1
    },
    "ARROZ CON POLLO": {
        "arroz_blanco": 0.25, "pollo_cuarto": 1, "papa_francesa": 0.17, "yuca": 0.1, "patacon": 1
    },
    # Acompañamientos y extras
    "PAPA FRANCESA": {
        "papa_francesa": 0.17
    },
    "PAPA SALADA": {
        "papa_salada": 4
    },
    "PAPA CRIOLLA": {
        "papa_criolla": 0.15
    },
    "PATACONES": {
        "patacon": 5
    },
    "ENSALADA": {
        "ensalada": 1
    },
    "MADURITO": {
        "platano_maduro": 1
    },
    "MADURITO CON QUESO Y BOCADILLO": {
        "platano_maduro": 1, "queso": 0.05
    },
    "AREPAS FRITAS": {
        "arepa": 6
    },
    "SOPA DE MENUDENCIAS": {
        "arroz_blanco": 0.1
    },
    "LUMPIAS ": {
        "lumpia": 1
    },
    "LUMPIAS *2": {
        "lumpia": 2
    },
    # Bebidas
    "GASEOSA 1.5 LTS": {
        "gaseosa_15": 1
    },
    "GASEOSA 2.5 LTS": {
        "gaseosa_25": 1
    },
    "GASEOSA PERSONAL": {
        "gaseosa_personal": 1
    },
    "CERVEZA lata": {
        "cerveza": 1
    },
    "CERVEZA LATA": {
        "cerveza": 1
    },
    "AGUA BOTELLA": {
        "agua": 1
    },
    "JUGO BOTELLA 350 ML (MANGO/MORA/FRUTAS TROPICALES)": {
        "jugo_botella": 1
    },
}


def calcular_consumo(ventas_df):
    """
    Recibe un DataFrame con columnas: plato, cantidad
    Devuelve dict con el consumo total por insumo.
    """
    consumo = {}
    platos_no_encontrados = []

    for _, row in ventas_df.iterrows():
        plato = str(row["plato"]).strip()
        cantidad = float(row["cantidad"])

        if plato in RECETAS:
            receta = RECETAS[plato]
            for insumo, cant_por_unidad in receta.items():
                consumo[insumo] = consumo.get(insumo, 0) + (cant_por_unidad * cantidad)
        else:
            platos_no_encontrados.append(plato)

    return consumo, platos_no_encontrados


def actualizar_inventario(inventario, consumo):
    """
    Aplica el consumo al inventario y retorna el inventario actualizado
    y una lista de alertas.
    """
    inv = {k: dict(v) for k, v in inventario.items()}  # deep copy
    alertas = []

    for insumo, consumido in consumo.items():
        if insumo in inv:
            inv[insumo]["consumido"] = consumido
            inv[insumo]["cantidad"] = max(0, inv[insumo]["cantidad"] - consumido)
            if inv[insumo]["cantidad"] <= inv[insumo]["minimo"]:
                alertas.append({
                    "insumo": inv[insumo]["nombre"],
                    "restante": inv[insumo]["cantidad"],
                    "minimo": inv[insumo]["minimo"],
                    "unidad": inv[insumo]["unidad"],
                })

    return inv, alertas
