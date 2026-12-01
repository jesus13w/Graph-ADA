

import asyncio
import math
import random
import threading
import time

import flet as ft
import flet.canvas as cv

_Canvas, _Circle, _Line, _Text, _Rect = cv.Canvas, cv.Circle, cv.Line, cv.Text, cv.Rect


ANCHO_LOGICO, ALTO_LOGICO = 900, 520
ALTO_HEADER = 52
ANCHO_SIDEBAR = 212
ANCHO_DERECHO = 292
ALTO_BARRA_MAPA = 40
ALTO_INFERIOR = 220
ALTO_BARRA = 32
H_CTRL = 38                     
UMBRAL_GRAFO_GRANDE = 150
MAX_OPCIONES_DROPDOWN = 400
MAX_LINEAS_ADYACENCIA = 120
MAX_FILAS_HISTORIAL = 5
MAX_FILAS_HEURISTICA = 60


BG = "#0A0F1A"
PANEL = "#0B1322"
CARD = "#0F172A"
CARD2 = "#111A2E"
BORDE = "#1E293B"
BORDE2 = "#243049"
TEXTO = "#E2E8F0"
SUBTEXTO = "#94A3B8"
GRIS = "#64748B"
TITULO = "#FFFFFF"
NARANJA_SUAVE = "#2A1A0E"
NARANJA_CLARO = "#FDBA74"
NARANJA_HALO = "#7C2D12"
ROSA_CLARO = "#FDA4AF"
ROSA_HALO = "#881337"
VERDE = "#22C55E"
VERDE_GLOW = "#14532D"
CIAN = "#22D3EE"
CIAN_GLOW = "#083344"
VIOLETA = "#A855F7"
VIOLETA_GLOW = "#2E1065"
VIOLETA_CLARO = "#C4B5FD"
AMARILLO_BORDE = "#FEF08A"
C_CANVAS = "#0B1220"
C_GRID_MAYOR = "#1B2538"
C_GRID_MENOR = "#131B2B"
C_ARISTA = "#3B4A63"
C_ARISTA_GRANDE = "#263247"
C_BADGE_BG = "#151E2E"
C_BADGE_BORDE = "#2A3850"
C_BADGE_TXT = "#CBD5E1"
C_NODO = "#1E293B"
C_NODO_BORDE = "#94A3B8"
C_NODO_TXT = "#F8FAFC"
C_HALO_ACTUAL = "#334155"
C_VER_GLOW = "#334155"
C_VER_CORE = "#F8FAFC"
C_TXT_FIN = "#BBF7D0"
C_TXT_ACT = "#CFFAFE"
C_TXT_PREV = "#F3E8FF"
C_H_TXT = "#A5F3FC"
C_HUD_BORDE = "#1AFFFFFF"
C_SEG_BG = "#E2E8F0"
C_SEG_TXT = "#0F172A"
C_PUNTO_GRANDE = "#64748B"

BLANCO = "#FFFFFF"
OSCURO = "#0F172A"
NARANJA = "#F97316"
ROSA = "#F43F5E"
AMARILLO = "#FACC15"
ROJO = "#EF4444"
AMBAR = "#F59E0B"

NOMBRES_TEMA = [
    "BG", "PANEL", "CARD", "CARD2", "BORDE", "BORDE2", "TEXTO", "SUBTEXTO", "GRIS", "TITULO",
    "NARANJA_SUAVE", "NARANJA_CLARO", "NARANJA_HALO", "ROSA_CLARO", "ROSA_HALO", "VERDE", "VERDE_GLOW",
    "CIAN", "CIAN_GLOW", "VIOLETA", "VIOLETA_GLOW", "VIOLETA_CLARO", "AMARILLO_BORDE",
    "C_CANVAS", "C_GRID_MAYOR", "C_GRID_MENOR", "C_ARISTA", "C_ARISTA_GRANDE", "C_BADGE_BG", "C_BADGE_BORDE",
    "C_BADGE_TXT", "C_NODO", "C_NODO_BORDE", "C_NODO_TXT", "C_HALO_ACTUAL", "C_VER_GLOW", "C_VER_CORE",
    "C_TXT_FIN", "C_TXT_ACT", "C_TXT_PREV", "C_H_TXT", "C_HUD_BORDE", "C_SEG_BG", "C_SEG_TXT", "C_PUNTO_GRANDE",
]
PALETAS = {
    "oscuro": {k: globals()[k] for k in NOMBRES_TEMA},
    "claro": {
        "BG": "#E2E8F0", "PANEL": "#FFFFFF", "CARD": "#F8FAFC", "CARD2": "#F1F5F9",
        "BORDE": "#E2E8F0", "BORDE2": "#CBD5E1", "TEXTO": "#0F172A", "SUBTEXTO": "#475569", "GRIS": "#64748B",
        "TITULO": "#0F172A", "NARANJA_SUAVE": "#FFEDD5", "NARANJA_CLARO": "#C2410C", "NARANJA_HALO": "#FED7AA",
        "ROSA_CLARO": "#BE123C", "ROSA_HALO": "#FECDD3", "VERDE": "#16A34A", "VERDE_GLOW": "#BBF7D0",
        "CIAN": "#0891B2", "CIAN_GLOW": "#CFFAFE", "VIOLETA": "#7C3AED", "VIOLETA_GLOW": "#EDE9FE",
        "VIOLETA_CLARO": "#6D28D9", "AMARILLO_BORDE": "#CA8A04",
        "C_CANVAS": "#F8FAFC", "C_GRID_MAYOR": "#E2E8F0", "C_GRID_MENOR": "#EEF2F7", "C_ARISTA": "#94A3B8",
        "C_ARISTA_GRANDE": "#CBD5E1", "C_BADGE_BG": "#FFFFFF", "C_BADGE_BORDE": "#CBD5E1", "C_BADGE_TXT": "#334155",
        "C_NODO": "#FFFFFF", "C_NODO_BORDE": "#64748B", "C_NODO_TXT": "#0F172A", "C_HALO_ACTUAL": "#CBD5E1",
        "C_VER_GLOW": "#CBD5E1", "C_VER_CORE": "#0F172A", "C_TXT_FIN": "#14532D", "C_TXT_ACT": "#164E63",
        "C_TXT_PREV": "#4C1D95", "C_H_TXT": "#155E75", "C_HUD_BORDE": "#1A000000", "C_SEG_BG": "#0F172A",
        "C_SEG_TXT": "#FFFFFF", "C_PUNTO_GRANDE": "#94A3B8",
    },
}


def aplicar_tema(nombre):
    
    globals().update(PALETAS[nombre])


def _alpha(hex6, aa):
    
    return f"#{aa}{hex6[1:]}"



class FIFOQueue:
    """Cola FIFO propia para BFS."""
    def __init__(self):
        self._data, self._head = [], 0
    def enqueue(self, item):
        self._data.append(item)
    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue de cola vacía")
        item = self._data[self._head]
        self._head += 1
        if self._head > 64 and self._head * 2 > len(self._data):
            self._data = self._data[self._head:]
            self._head = 0
        return item
    def is_empty(self):
        return self._head >= len(self._data)
    def __len__(self):
        return len(self._data) - self._head


class LIFOStack:
   
    def __init__(self):
        self._data = []
    def push(self, item):
        self._data.append(item)
    def pop(self):
        if self.is_empty():
            raise IndexError("pop de pila vacía")
        return self._data.pop()
    def peek(self):
        return self._data[-1]
    def is_empty(self):
        return len(self._data) == 0
    def __len__(self):
        return len(self._data)


class MinHeap:
    
    def __init__(self):
        self._h, self._counter = [], 0
    def push(self, priority, item):
        self._h.append((priority, self._counter, item))
        self._counter += 1
        self._sift_up(len(self._h) - 1)
    def pop(self):
        if self.is_empty():
            raise IndexError("pop de heap vacío")
        top = self._h[0]
        last = self._h.pop()
        if self._h:
            self._h[0] = last
            self._sift_down(0)
        return top[0], top[2]
    def is_empty(self):
        return len(self._h) == 0
    def __len__(self):
        return len(self._h)
    def _sift_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self._h[parent][0] <= self._h[i][0]:
                break
            self._h[parent], self._h[i] = self._h[i], self._h[parent]
            i = parent
    def _sift_down(self, i):
        n = len(self._h)
        while True:
            left, right, smallest = 2 * i + 1, 2 * i + 2, i
            if left < n and self._h[left][0] < self._h[smallest][0]:
                smallest = left
            if right < n and self._h[right][0] < self._h[smallest][0]:
                smallest = right
            if smallest == i:
                break
            self._h[smallest], self._h[i] = self._h[i], self._h[smallest]
            i = smallest


class HashTable:
    
    _EMPTY = object()
    def __init__(self, capacity=64):
        self._cap, self._size = capacity, 0
        self._buckets = [self._EMPTY] * capacity
    def _hash(self, key):
        return hash(key) % self._cap
    def _grow(self):
        old = [kv for kv in self._buckets if kv is not self._EMPTY]
        self._cap *= 2
        self._buckets = [self._EMPTY] * self._cap
        self._size = 0
        for k, v in old:
            self[k] = v
    def __setitem__(self, key, value):
        idx = self._hash(key)
        while self._buckets[idx] is not self._EMPTY:
            if self._buckets[idx][0] == key:
                self._buckets[idx] = (key, value)
                return
            idx = (idx + 1) % self._cap
        self._buckets[idx] = (key, value)
        self._size += 1
        if self._size > self._cap * 0.7:
            self._grow()
    def __getitem__(self, key):
        idx = self._hash(key)
        while self._buckets[idx] is not self._EMPTY:
            if self._buckets[idx][0] == key:
                return self._buckets[idx][1]
            idx = (idx + 1) % self._cap
        raise KeyError(key)
    def __contains__(self, key):
        idx = self._hash(key)
        while self._buckets[idx] is not self._EMPTY:
            if self._buckets[idx][0] == key:
                return True
            idx = (idx + 1) % self._cap
        return False
    def __len__(self):
        return self._size



class GrafoTransporte:
    
    def __init__(self):
        self.nodos, self.adyacencia, self.contador_nodo = {}, {}, 0
        self.h_manual = {}
        self.h_predefinida = {}     
        self.h_ref = None           
        self.modo_h = "auto"

    def agregar_nodo(self, nombre, x, y):
        if nombre in self.nodos:
            return False
        self.nodos[nombre] = (x, y)
        self.adyacencia[nombre] = []
        return True

    def agregar_arista(self, u, v, peso):
        if u not in self.nodos or v not in self.nodos or u == v or self.tiene_arista(u, v):
            return False
        self.adyacencia[u].append((v, peso))
        self.adyacencia[v].append((u, peso))
        return True

    def eliminar_nodo(self, nombre):
        if nombre not in self.nodos:
            return False
        del self.nodos[nombre]
        del self.adyacencia[nombre]
        self.h_manual.pop(nombre, None)
        for vecinos in self.adyacencia.values():
            vecinos[:] = [(w, p) for (w, p) in vecinos if w != nombre]
        return True

    def eliminar_arista(self, u, v):
        if not self.tiene_arista(u, v):
            return False
        self.adyacencia[u][:] = [(w, p) for (w, p) in self.adyacencia[u] if w != v]
        self.adyacencia[v][:] = [(w, p) for (w, p) in self.adyacencia[v] if w != u]
        return True

    def tiene_arista(self, u, v):
        return any(w == v for (w, _) in self.adyacencia.get(u, []))

    def n_vertices(self):
        return len(self.nodos)

    def n_aristas(self):
        return sum(len(v) for v in self.adyacencia.values()) // 2

    def siguiente_nombre(self):
        n = self.contador_nodo
        self.contador_nodo += 1
        nombre = chr(ord("A") + n % 26) + ("" if n < 26 else str(n // 26))
        while nombre in self.nodos:
            n += 26
            nombre = chr(ord("A") + n % 26) + str(n // 26)
        return nombre

    def lista_adyacencia_texto(self, limite=None):
        lineas, total = [], len(self.nodos)
        for nombre in self.nodos:
            if limite is not None and len(lineas) >= limite:
                lineas.append(f"... (+{total - limite} nodos más)")
                break
            vec = ", ".join(f"{w}({p:g} km)" for w, p in sorted(self.adyacencia[nombre]))
            lineas.append(f"{nombre:<4} → [{vec}]")
        return "\n".join(lineas) if lineas else "(grafo vacío)"

    def distancia_euclidiana(self, u, v):
        (x1, y1), (x2, y2) = self.nodos[u], self.nodos[v]
        return math.hypot(x2 - x1, y2 - y1)

    def _escala_heuristica(self):
        
        r_max = 1.0
        for u in self.nodos:
            for (v, p) in self.adyacencia[u]:
                if u < v and p > 0:
                    r_max = max(r_max, self.distancia_euclidiana(u, v) / p)
        return r_max

    def definir_heuristica(self, nodo, valor):
       
        if nodo not in self.nodos:
            return False
        self.h_manual[nodo] = max(0, int(valor))
        self.modo_h = "manual"
        return True

    def heuristica(self, n, destino, r=None):
       
        if self.modo_h == "manual":
            return int(self.h_manual.get(n, 0))
        if r is None:
            r = self._escala_heuristica()
        return int(math.floor(self.distancia_euclidiana(n, destino) / r + 1e-9))

    def nombre_heuristica(self):
        if self.modo_h != "manual":
            return "Euclidiana entera"
        return "Predefinida (tabla h(n))" if self.h_predefinida else "Manual (editor)"

    def cargar_heuristica_predefinida(self, destino, tabla=None):
       
        if tabla is None:
            if destino not in self.nodos:
                return
            reales = self.costos_reales_hasta(destino)
            tabla = {}
            for n in self.nodos:
                real = reales.get(n)
                if n == destino or real is None or real < 1:
                    tabla[n] = 0
                else:
                    tabla[n] = max(1, int(math.floor(0.85 * real)))
        self.h_predefinida = dict(tabla)
        self.h_manual = dict(tabla)
        self.h_ref = destino
        self.modo_h = "manual"

    def restaurar_heuristica(self):
        
        if self.h_predefinida:
            self.h_manual = dict(self.h_predefinida)
            self.modo_h = "manual"
        else:
            self.h_manual.clear()
            self.modo_h = "auto"

    def tabla_heuristica(self, destino):
        
        r = self._escala_heuristica()
        return r, [(n, self.heuristica(n, destino, r), self.modo_h != "manual" or n in self.h_manual)
                   for n in self.nodos]

    def costos_reales_hasta(self, destino):
       
        if destino not in self.nodos:
            return {}
        dist, heap, cerrados = {destino: 0.0}, MinHeap(), set()
        heap.push(0.0, destino)
        while not heap.is_empty():
            d, u = heap.pop()
            if u in cerrados:
                continue
            cerrados.add(u)
            for (v, p) in self.adyacencia[u]:
                nd = d + p
                if v not in dist or nd < dist[v]:
                    dist[v] = nd
                    heap.push(nd, v)
        return dist

   
    @staticmethod
    def _reconstruir(padre, origen, destino):
        ruta = [destino]
        while ruta[-1] != origen:
            ruta.append(padre[ruta[-1]])
        return list(reversed(ruta))

    def _ruta_hasta(self, padre, origen, actual):
        if actual == origen:
            return [origen]
        try:
            return self._reconstruir(padre, origen, actual)
        except Exception:
            return [origen, actual]

    def _cada_paso(self):
        return max(1, self.n_vertices() // 700)

    @staticmethod
    def _ev_visitado(actual, ruta_actual, costo, n_visitados):
        return {"tipo": "visitado", "actual": actual, "ruta_actual": list(ruta_actual),
                "costo": costo, "visitados": n_visitados}

    @staticmethod
    def _ev_verificando(desde, hacia, ruta_actual=None):
        return {"tipo": "verificando", "desde": desde, "hacia": hacia, "actual": desde,
                "ruta_actual": list(ruta_actual) if ruta_actual else []}

    def _trivial(self, origen, t0, registrar):
        pasos = [self._ev_visitado(origen, [origen], 0, 1)] if registrar else None
        return self._resultado([origen], 0, 1, t0, pasos, [origen])

    def bfs(self, origen, destino, registrar_pasos=False):
        t0 = time.perf_counter()
        if origen == destino:
            return self._trivial(origen, t0, registrar_pasos)
        pasos = [] if registrar_pasos else None
        cada, orden = self._cada_paso(), []
        cola, visitados, padre = FIFOQueue(), HashTable(), HashTable()
        cola.enqueue(origen)
        visitados[origen] = True
        explorados = 0
        while not cola.is_empty():
            u = cola.dequeue()
            explorados += 1
            orden.append(u)
            ruta_u = self._ruta_hasta(padre, origen, u) if registrar_pasos else None
            if registrar_pasos and (explorados == 1 or explorados % cada == 0 or u == destino):
                pasos.append(self._ev_visitado(u, ruta_u, self._peso_ruta(ruta_u), explorados))
            if u == destino:
                ruta = self._reconstruir(padre, origen, destino)
                return self._resultado(ruta, self._peso_ruta(ruta), explorados, t0, pasos, orden)
            for (v, _) in self.adyacencia[u]:
                if registrar_pasos and cada == 1:
                    pasos.append(self._ev_verificando(u, v, ruta_u))
                if v not in visitados:
                    visitados[v] = True
                    padre[v] = u
                    cola.enqueue(v)
        return self._resultado(None, 0, explorados, t0, pasos, orden)

    def dfs(self, origen, destino, registrar_pasos=False):
        t0 = time.perf_counter()
        if origen == destino:
            return self._trivial(origen, t0, registrar_pasos)
        pasos = [] if registrar_pasos else None
        cada, orden = self._cada_paso(), []
        pila, visitados, padre = LIFOStack(), HashTable(), HashTable()
        pila.push(origen)
        explorados, encontrado = 0, False
        while not pila.is_empty():
            u = pila.pop()
            if u in visitados:
                continue
            visitados[u] = True
            explorados += 1
            orden.append(u)
            ruta_u = self._ruta_hasta(padre, origen, u) if registrar_pasos else None
            if registrar_pasos and (explorados == 1 or explorados % cada == 0 or u == destino):
                pasos.append(self._ev_visitado(u, ruta_u, self._peso_ruta(ruta_u), explorados))
            if u == destino:
                encontrado = True
                break
            for (v, _) in reversed(self.adyacencia[u]):
                if registrar_pasos and cada == 1:
                    pasos.append(self._ev_verificando(u, v, ruta_u))
                if v not in visitados:
                    if v not in padre:
                        padre[v] = u
                    pila.push(v)
        if encontrado:
            ruta = self._reconstruir(padre, origen, destino)
            return self._resultado(ruta, self._peso_ruta(ruta), explorados, t0, pasos, orden)
        return self._resultado(None, 0, explorados, t0, pasos, orden)

    def dijkstra(self, origen, destino, registrar_pasos=False):
        t0 = time.perf_counter()
        if origen == destino:
            return self._trivial(origen, t0, registrar_pasos)
        pasos = [] if registrar_pasos else None
        cada, orden = self._cada_paso(), []
        heap, dist, padre, visitados = MinHeap(), HashTable(), HashTable(), HashTable()
        dist[origen] = 0.0
        heap.push(0.0, origen)
        explorados = 0
        while not heap.is_empty():
            d, u = heap.pop()
            if u in visitados:
                continue
            visitados[u] = True
            explorados += 1
            orden.append(u)
            ruta_u = self._ruta_hasta(padre, origen, u) if registrar_pasos else None
            if registrar_pasos and (explorados == 1 or explorados % cada == 0 or u == destino):
                pasos.append(self._ev_visitado(u, ruta_u, d, explorados))
            if u == destino:
                ruta = self._reconstruir(padre, origen, destino)
                return self._resultado(ruta, d, explorados, t0, pasos, orden)
            for (v, p) in self.adyacencia[u]:
                if registrar_pasos and cada == 1:
                    pasos.append(self._ev_verificando(u, v, ruta_u))
                nd = d + p
                if v not in dist or nd < dist[v]:
                    dist[v] = nd
                    padre[v] = u
                    heap.push(nd, v)
                    if registrar_pasos and cada == 1:
                        pasos.append(self._ev_verificando(u, v, self._ruta_hasta(padre, origen, v)))
        return self._resultado(None, 0, explorados, t0, pasos, orden)

    def astar(self, origen, destino, registrar_pasos=False):
        t0 = time.perf_counter()
        r = self._escala_heuristica()
        h = lambda n: self.heuristica(n, destino, r)
        info_h = {"nombre": self.nombre_heuristica(), "manual": self.modo_h == "manual",
                  "r": r, "h_origen": h(origen)}
        if origen == destino:
            res = self._trivial(origen, t0, registrar_pasos)
            res["heuristica"], res["g_expandidos"] = info_h, {origen: 0.0}
            return res
        pasos = [] if registrar_pasos else None
        cada, orden = self._cada_paso(), []
        heap, g, padre, cerrados = MinHeap(), HashTable(), HashTable(), HashTable()
        g_exp = {}
        g[origen] = 0.0
        heap.push(h(origen), origen)
        explorados = 0
        while not heap.is_empty():
            _, u = heap.pop()
            
            if u in cerrados and cerrados[u] <= g[u]:
                continue
            cerrados[u] = g[u]
            explorados += 1
            orden.append(u)
            g_exp[u] = g[u]
            ruta_u = self._ruta_hasta(padre, origen, u) if registrar_pasos else None
            if registrar_pasos and (explorados == 1 or explorados % cada == 0 or u == destino):
                ev = self._ev_visitado(u, ruta_u, g[u], explorados)
                ev["g"], ev["h"], ev["f"] = g[u], h(u), g[u] + h(u)
                pasos.append(ev)
            if u == destino:
                ruta = self._reconstruir(padre, origen, destino)
                res = self._resultado(ruta, g[u], explorados, t0, pasos, orden)
                res["heuristica"], res["g_expandidos"] = info_h, g_exp
                return res
            for (v, p) in self.adyacencia[u]:
                if registrar_pasos and cada == 1:
                    pasos.append(self._ev_verificando(u, v, ruta_u))
                ng = g[u] + p
                if v not in g or ng < g[v]:
                    g[v] = ng
                    padre[v] = u
                    heap.push(ng + h(v), v)
                    if registrar_pasos and cada == 1:
                        pasos.append(self._ev_verificando(u, v, self._ruta_hasta(padre, origen, v)))
        res = self._resultado(None, 0, explorados, t0, pasos, orden)
        res["heuristica"], res["g_expandidos"] = info_h, g_exp
        return res

    def _peso_ruta(self, ruta):
        total = 0.0
        for u, v in zip(ruta, ruta[1:]):
            for (w, p) in self.adyacencia[u]:
                if w == v:
                    total += p
                    break
        return total

    @staticmethod
    def _resultado(ruta, costo, explorados, t0, pasos=None, orden=None):
        return {"ruta": ruta, "costo": costo, "explorados": explorados,
                "tiempo_ms": (time.perf_counter() - t0) * 1000.0,
                "pasos": pasos or [], "orden_exploracion": orden or []}



class RedesPredefinidas:
    LISTAS_ADYACENCIA = {
        "mini": {
            "titulo": "Mini de prueba · 6 nodos",
            
            "heuristica": {"A": 9, "B": 7, "C": 5, "D": 4, "E": 1, "F": 0},
            "coords": {"A": (80, 260), "B": (260, 120), "C": (260, 390),
                       "D": (450, 260), "E": (640, 120), "F": (790, 260)},
            "adyacencia": {
                "A": [("B", 3), ("C", 4)], "B": [("A", 3), ("D", 4), ("E", 7)],
                "C": [("A", 4), ("D", 2)], "D": [("B", 4), ("C", 2), ("E", 3), ("F", 6)],
                "E": [("B", 7), ("D", 3), ("F", 2)], "F": [("D", 6), ("E", 2)],
            },
        },
        "prueba": {
            "titulo": "Prueba estándar · 8 nodos",
           
            "heuristica": {"A": 13, "B": 11, "C": 11, "D": 6, "E": 5, "F": 2, "G": 1, "H": 0},
            "coords": {"A": (70, 240), "B": (200, 110), "C": (200, 370), "D": (340, 110),
                       "E": (340, 370), "F": (470, 240), "G": (600, 370), "H": (720, 240)},
            "adyacencia": {
                "A": [("B", 4), ("C", 2)], "B": [("A", 4), ("C", 1), ("D", 5)],
                "C": [("A", 2), ("B", 1), ("D", 8), ("E", 10)],
                "D": [("B", 5), ("C", 8), ("E", 2), ("F", 6)],
                "E": [("C", 10), ("D", 2), ("F", 3)], "F": [("D", 6), ("E", 3), ("G", 1)],
                "G": [("F", 1), ("H", 2)], "H": [("G", 2)],
            },
        },
        "vida_real": {
            "titulo": "Red urbana · Personalizado",
            "origen": "Casa", "destino": "Oficina",
            
            "heuristica": {"Casa": 22, "Parque": 17, "Super": 18, "Metro": 15,
                           "Universidad": 9, "Hospital": 8, "Oficina": 0, "Gimnasio": 11},
            "coords": {"Casa": (60, 260), "Parque": (210, 390), "Super": (210, 130),
                       "Metro": (370, 260), "Universidad": (540, 390), "Hospital": (540, 130),
                       "Oficina": (710, 260), "Gimnasio": (830, 390)},
            "adyacencia": {
                "Casa": [("Parque", 6), ("Super", 8), ("Metro", 15)],
                "Parque": [("Casa", 6), ("Metro", 7), ("Universidad", 10)],
                "Super": [("Casa", 8), ("Metro", 6), ("Hospital", 12)],
                "Metro": [("Casa", 15), ("Parque", 7), ("Super", 6), ("Universidad", 9), ("Hospital", 9), ("Oficina", 18)],
                "Universidad": [("Parque", 10), ("Metro", 9), ("Oficina", 11), ("Gimnasio", 7)],
                "Hospital": [("Super", 12), ("Metro", 9), ("Oficina", 10)],
                "Oficina": [("Metro", 18), ("Universidad", 11), ("Hospital", 10), ("Gimnasio", 13)],
                "Gimnasio": [("Universidad", 7), ("Oficina", 13)],
            },
        },
        "personalizado": {"titulo": "Panel vacío", "adyacencia": {}},
    }

    @classmethod
    def construir(cls, clave):
        cfg = cls.LISTAS_ADYACENCIA[clave]
        ady, coords_def = cfg.get("adyacencia", {}), cfg.get("coords", {})
        nodos, total = list(ady.keys()), len(ady)
        g = GrafoTransporte()
        cols = max(1, math.ceil(math.sqrt(total)))
        filas = max(1, math.ceil(total / cols))
        for idx, nombre in enumerate(nodos):
            if nombre in coords_def:
                x, y = coords_def[nombre]
            else:
                r, c = divmod(idx, cols)
                dx = (ANCHO_LOGICO - 140) / max(1, cols - 1)
                dy = (ALTO_LOGICO - 140) / max(1, filas - 1)
                x = ANCHO_LOGICO / 2 if cols == 1 else 70 + c * dx
                y = ALTO_LOGICO / 2 if filas == 1 else 70 + r * dy
            g.agregar_nodo(nombre, x, y)
        for u, vecinos in ady.items():
            for v, peso in vecinos:
                if v in g.nodos and not g.tiene_arista(u, v):
                    g.agregar_arista(u, v, peso)
        g.contador_nodo = total
        if cfg.get("heuristica") and nodos:
            destino_ref = cfg.get("destino") if cfg.get("destino") in g.nodos else nodos[-1]
            g.cargar_heuristica_predefinida(destino_ref, dict(cfg["heuristica"]))
        return g


def grafo_radial(n_nodos=36, semilla=5):
   
    g = GrafoTransporte()
    rnd = random.Random(semilla)
    cx, cy = ANCHO_LOGICO / 2, ALTO_LOGICO / 2
    n_anillos = 3 if n_nodos >= 24 else (2 if n_nodos >= 8 else 1)
    g.agregar_nodo("N0", cx, cy)
    
    pesos = [i + 1 for i in range(n_anillos)]
    total_peso = sum(pesos)
    restantes = n_nodos - 1
    cuentas = [max(3, int(restantes * p / total_peso)) for p in pesos]
    while sum(cuentas) < restantes:
        cuentas[-1] += 1
    while sum(cuentas) > restantes and max(cuentas) > 3:
        cuentas[cuentas.index(max(cuentas))] -= 1
    anillos = []
    idx = 1
    for i, cuenta in enumerate(cuentas):
        fr = (i + 1) / n_anillos
        rx, ry = 375 * fr, 205 * fr
        fase = rnd.uniform(0, math.tau)
        anillo = []
        for j in range(cuenta):
            ang = fase + math.tau * j / cuenta + rnd.uniform(-0.05, 0.05)
            x = min(max(cx + rx * math.cos(ang) + rnd.uniform(-7, 7), 25), ANCHO_LOGICO - 25)
            y = min(max(cy + ry * math.sin(ang) + rnd.uniform(-7, 7), 25), ALTO_LOGICO - 25)
            nombre = f"N{idx}"
            idx += 1
            g.agregar_nodo(nombre, x, y)
            anillo.append(nombre)
        anillos.append(anillo)

    def peso(u, v):
        return max(1, round(g.distancia_euclidiana(u, v) / 40))

    def unir(u, v):
        if u != v and not g.tiene_arista(u, v):
            g.agregar_arista(u, v, peso(u, v))

    for i, anillo in enumerate(anillos):
        for j, u in enumerate(anillo):
            unir(u, anillo[(j + 1) % len(anillo)])         
            if i == 0:
                unir("N0", u)                               
            else:
                interior = anillos[i - 1]
                v = min(interior, key=lambda w: g.distancia_euclidiana(u, w))
                unir(u, v)                                   
    for _ in range(max(2, n_nodos // 6)):                    
        u = f"N{rnd.randrange(1, n_nodos)}"
        v = f"N{rnd.randrange(1, n_nodos)}"
        unir(u, v)
    g.contador_nodo = n_nodos
    g.cargar_heuristica_predefinida(f"N{n_nodos - 1}")
    return g


def grafo_organico(n_nodos=225, semilla=21, vecinos=3):
    
    g = GrafoTransporte()
    rnd = random.Random(semilla)
    cx, cy = ANCHO_LOGICO / 2, ALTO_LOGICO / 2
    aureo = math.pi * (3 - math.sqrt(5))
    for i in range(n_nodos):
        radio = math.sqrt((i + 0.5) / n_nodos)
        ang = i * aureo + rnd.uniform(-0.06, 0.06)
        x = min(max(cx + 390 * radio * math.cos(ang) + rnd.uniform(-9, 9), 25), ANCHO_LOGICO - 25)
        y = min(max(cy + 212 * radio * math.sin(ang) + rnd.uniform(-9, 9), 25), ALTO_LOGICO - 25)
        g.agregar_nodo(f"N{i}", x, y)
    nombres = list(g.nodos)

    def peso(u, v):
        return max(1, round(g.distancia_euclidiana(u, v) / 35))

    for i, u in enumerate(nombres):
        if i:  
            v = nombres[i - 1]
            g.agregar_arista(u, v, peso(u, v))
        cercanos = sorted((w for w in nombres if w != u), key=lambda w: g.distancia_euclidiana(u, w))
        for v in cercanos[:vecinos]:
            if not g.tiene_arista(u, v):
                g.agregar_arista(u, v, peso(u, v))
    for _ in range(max(2, n_nodos // 15)):  
        u, v = rnd.choice(nombres), rnd.choice(nombres)
        if u != v and not g.tiene_arista(u, v):
            g.agregar_arista(u, v, peso(u, v))
    g.contador_nodo = n_nodos
    g.cargar_heuristica_predefinida(f"N{n_nodos - 1}")
    return g


def grafo_aleatorio(n_nodos, semilla=42, extra_por_nodo=3):
    g = GrafoTransporte()
    rnd = random.Random(semilla)
    for i in range(n_nodos):
        g.agregar_nodo(f"N{i}", rnd.randint(25, ANCHO_LOGICO - 25), rnd.randint(25, ALTO_LOGICO - 25))
    usadas = set()

    def conectar(a, b):
        if a == b:
            return False
        clave = (a, b) if a < b else (b, a)
        if clave in usadas:
            return False
        usadas.add(clave)
        return g.agregar_arista(f"N{a}", f"N{b}", rnd.randint(1, 10))

    for i in range(1, n_nodos):
        conectar(i, rnd.randrange(i))
    objetivo, intentos = (n_nodos - 1) + n_nodos * extra_por_nodo, 0
    while len(usadas) < objetivo and intentos < objetivo * 12:
        intentos += 1
        conectar(rnd.randrange(n_nodos), rnd.randrange(n_nodos))
    g.contador_nodo = n_nodos
    if n_nodos:
        g.cargar_heuristica_predefinida(f"N{n_nodos - 1}")
    return g


CATALOGO_GRAFOS = {
    **{k: (v["titulo"], lambda key=k: RedesPredefinidas.construir(key))
       for k, v in RedesPredefinidas.LISTAS_ADYACENCIA.items()},
    "radial_36": ("36 nodos", lambda: grafo_radial(36)),
    "organica_225": ("225 nodos", lambda: grafo_organico(225)),
    "aleatorio_500": ("A. 500 nodos", lambda: grafo_aleatorio(500, 7)),
    "aleatorio_2000": ("A. 2.000 nodos", lambda: grafo_aleatorio(2000, 11)),
    "gigante_10000": ("A. 10.000 nodos", lambda: grafo_aleatorio(10000, 99)),
}

# (temporal, espacial, estructura, óptimo, descripción)
ANALISIS = {
    "BFS": ("O(|V| + |E|)", "O(|V|)", "Cola FIFO", False,
            "Explora por niveles: ruta con menor número de estaciones, ignora pesos."),
    "DFS": ("O(|V| + |E|)", "O(|V|)", "Pila LIFO", False,
            "Explora en profundidad: verifica conectividad y caminos alternativos."),
    "Dijkstra": ("O((|V|+|E|) · log|V|)", "O(|V|)", "Min-Heap", True,
                 "Expande siempre el nodo de menor costo acumulado. Óptimo con pesos ≥ 0."),
    "A*": ("O((|V|+|E|) · log|V|)", "O(|V|)", "Min-Heap + h(n)", True,
           "Expande por costo acumulado más heurística hacia el destino. Óptimo si h no sobreestima."),
}

NAV_ITEMS = [
    ("dashboard", "Dashboard", ft.Icons.DASHBOARD_ROUNDED, "Dashboard operativo"),
    ("planificacion", "Planificación de Rutas", ft.Icons.ROUTE_ROUNDED, "Historial de Rutas"),
    ("editor", "Editor de Red", ft.Icons.EDIT_ROAD_ROUNDED, "Editor de red"),
    ("algoritmos", "Algoritmos", ft.Icons.ACCOUNT_TREE_ROUNDED, "Catálogo de algoritmos"),
    ("heuristica", "Heurística A*", ft.Icons.EXPLORE_ROUNDED, "Heurística de A* · h(n) de cada estación hacia el destino"),
    ("reportes", "Reportes", ft.Icons.DESCRIPTION_ROUNDED, "Reporte · lista de adyacencia"),
]

W5, W6, BOLD = ft.FontWeight.W_500, ft.FontWeight.W_600, ft.FontWeight.BOLD
CENTRO = ft.CrossAxisAlignment.CENTER
STRETCH = ft.CrossAxisAlignment.STRETCH
MONO = "monospace"


def T(valor="", size=12, color=None, weight=None, **kw):
    """Atajo para ft.Text; el color por defecto se resuelve con el tema activo."""
    return ft.Text(valor, size=size, color=TEXTO if color is None else color, weight=weight, **kw)



class GraphADAApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.tema = "oscuro"
        self.grafo_clave = "prueba"
        self.grafo = RedesPredefinidas.construir(self.grafo_clave)
        self.origen, self.destino = "A", "H"
        self.algoritmo = "BFS"
        self.velocidad_anim = "rapido"
        self.vista = "planificacion"
        self.historial = []
        self.ultimo_res, self.ctx_res, self.res_en_curso = None, None, None
        self.gen_ms = 0.0
        self.zoom, self.pan_x, self.pan_y = 1.0, 0.0, 0.0
        self.ruta_resaltada = set()
        self.ctrl_nodos = {}
        self.cw, self.ch = 880, 480
        # Estado de animación
        self._anim_generacion = 0
        self.animacion_activa = False
        self.visitados_anim, self.ruta_anim_aristas, self.caminos_previos_anim = set(), set(), set()
        self.arista_verificando, self.nodo_actual_anim = None, None

        self._configurar_pagina()
        self._construir_ui()
        self._ajustar_tamano()
        self._actualizar_dropdowns()
        self._refrescar_todo()
        self.renderizar()
        self.page.update()

    
    def _configurar_pagina(self):
        p = self.page
        p.title = "Graph ADA · Gestor de Rutas"
        p.theme_mode = ft.ThemeMode.DARK
        p.padding, p.spacing = 0, 0
        p.bgcolor = BG
        try:
            p.theme = ft.Theme(color_scheme_seed=NARANJA)
        except Exception:
            pass
        p.scroll = None
        try:
            p.window.width, p.window.height = 1400, 860
            p.window.min_width, p.window.min_height = 1200, 740
            
            p.window.maximized = True
        except Exception:
            pass
        p.on_resize = self._on_resize
        p.on_keyboard_event = self._al_pulsar_tecla

  
    def _construir_ui(self):
        header = self._construir_header()
        sidebar = self._construir_sidebar()
        centro = self._construir_centro()
        derecha = self._construir_panel_derecho()
        self.page.add(ft.Column([
            header,
            ft.Row([sidebar, centro, derecha], expand=True, spacing=0, vertical_alignment=STRETCH),
        ], expand=True, spacing=0))


    def _alternar_tema(self, e=None):
        self.tema = "claro" if self.tema == "oscuro" else "oscuro"
        self._reconstruir_ui()

    def _reconstruir_ui(self):
     
        if self.animacion_activa and self.res_en_curso is not None:
            res = self.res_en_curso
            self._detener_animacion(limpiar=False)
            self._aplicar_resultado_final(res)
        self._detener_animacion(limpiar=False)
        aplicar_tema(self.tema)
        self.page.theme_mode = ft.ThemeMode.LIGHT if self.tema == "claro" else ft.ThemeMode.DARK
        self.page.bgcolor = BG
        self.page.controls.clear()
        self.ctrl_nodos = {}
        self._construir_ui()
        self._ajustar_tamano()
        self._actualizar_dropdowns()
        self._refrescar_todo()
        if self.ultimo_res and self.ctx_res and self.ultimo_res.get("_registrado"):
            self._mostrar_resultado(self.ultimo_res, self.ctx_res[0])
        else:
            self._mostrar_idle()
        self.renderizar()
        self.page.update()


    def _dropdown(self, value, on_select, width=None, expand=False, height=None):
        return ft.Dropdown(
            value=value, dense=True, text_size=12, width=width, height=height, expand=expand, options=[],
            on_select=on_select, border_color=BORDE2, border_radius=8, filled=True, fill_color=CARD2,
            content_padding=ft.Padding(left=10, top=6, right=4, bottom=6))

    def _textfield(self, **kw):
        return ft.TextField(dense=True, text_size=12, border_color=BORDE2, border_radius=8,
                            filled=True, fill_color=CARD2,
                            content_padding=ft.Padding(left=10, top=6, right=8, bottom=6), **kw)

    @staticmethod
    def _btn_style(color, relleno, alto_extra=False, size=None):
        pad_v = 12 if alto_extra else 8
        style = ft.ButtonStyle(
            color=BLANCO if relleno else color,
            padding=ft.Padding(left=10, top=pad_v, right=10, bottom=pad_v),
            text_style=ft.TextStyle(size=size or (13 if alto_extra else 12), weight=W6),
            shape=ft.RoundedRectangleBorder(radius=8),
            side=ft.BorderSide(1, color if relleno else _alpha(color, "99")))
        style.bgcolor = color if relleno else _alpha(color, "1A")
        return style

    def _boton(self, texto, color, relleno, icono=None, on_click=None, expand=False, width=None, height=H_CTRL):
        return ft.Button(content=texto, icon=icono, on_click=on_click, expand=expand, width=width, height=height,
                         style=self._btn_style(color, relleno))

    def _boton_icono(self, icono, on_click, tooltip, color=None, size=18, **kw):
        return ft.Container(content=ft.Icon(icono, size=size, color=SUBTEXTO if color is None else color),
                            on_click=on_click, tooltip=tooltip, padding=6, border_radius=7, ink=True, **kw)

    def _chip(self, texto, color):
        punto = ft.Container(width=6, height=6, border_radius=3, bgcolor=color)
        txt = T(texto, 11, color, W6)
        cont = ft.Container(
            content=ft.Row([punto, txt], spacing=6, vertical_alignment=CENTRO),
            bgcolor=_alpha(color, "1F"), border=ft.Border.all(1, _alpha(color, "66")),
            border_radius=6, padding=ft.Padding(left=8, top=4, right=8, bottom=4))
        return cont, punto, txt

    @staticmethod
    def _set_chip(chip, texto, color):
        cont, punto, txt = chip
        punto.bgcolor = color
        txt.value, txt.color = texto, color
        cont.bgcolor, cont.border = _alpha(color, "1F"), ft.Border.all(1, _alpha(color, "66"))

    def _chip_boton(self, texto, icono, color, on_click):
        return ft.Container(
            content=ft.Row([ft.Icon(icono, size=13, color=color), T(texto, 10.5, color, W6)], spacing=4,
                           vertical_alignment=CENTRO),
            bgcolor=_alpha(color, "1A"), border=ft.Border.all(1, _alpha(color, "80")), border_radius=6,
            padding=ft.Padding(left=8, top=3, right=8, bottom=3), on_click=on_click, ink=True)

    @staticmethod
    def _chip_leyenda(texto, color):
        return ft.Row([ft.Container(width=8, height=8, border_radius=4, bgcolor=color),
                       T(texto, 10, SUBTEXTO, W5)], spacing=4, vertical_alignment=CENTRO)

    def _construir_header(self):
        self.dd_grafo = ft.Dropdown(
            value=self.grafo_clave, dense=True, text_size=12, width=236,
            options=[ft.DropdownOption(key=k, text=v[0]) for k, v in CATALOGO_GRAFOS.items()],
            on_select=self._cambiar_grafo, border_color=BORDE2, border_radius=8, filled=True,
            fill_color=CARD2, content_padding=ft.Padding(left=10, top=4, right=4, bottom=4))
        logo = ft.Container(width=32, height=32, border_radius=8, bgcolor=NARANJA_SUAVE,
                            border=ft.Border.all(1, _alpha(NARANJA, "66")), alignment=ft.Alignment.CENTER,
                            content=ft.Icon(ft.Icons.ALT_ROUTE_ROUNDED, color=NARANJA, size=20))
        marca = ft.Text(spans=[ft.TextSpan("Graph ", ft.TextStyle(size=17, weight=BOLD, color=TITULO)),
                               ft.TextSpan("ADA", ft.TextStyle(size=17, weight=BOLD, color=NARANJA))])
        migas = ft.Row([ft.Container(width=1, height=16, bgcolor=BORDE2),
                        T("Control Center", 12, SUBTEXTO), T("|", 12, GRIS),
                        T("Logística", 12, SUBTEXTO), T("|", 12, GRIS),
                        T("Gestor de Rutas", 12, TEXTO, W5)], spacing=8, vertical_alignment=CENTRO)
        btn_full = self._boton_icono(ft.Icons.FULLSCREEN_ROUNDED, self._alternar_pantalla_completa,
                                     "Pantalla completa (F11 · Esc para salir)")
        claro = self.tema == "claro"
        btn_tema = self._boton_icono(
            ft.Icons.DARK_MODE_ROUNDED if claro else ft.Icons.LIGHT_MODE_ROUNDED, self._alternar_tema,
            "Cambiar a tema oscuro" if claro else "Cambiar a tema claro")
        ajustes = self._boton_icono(ft.Icons.SETTINGS_ROUNDED, lambda e: None, "Ajustes")
        return ft.Container(
            height=ALTO_HEADER, bgcolor=PANEL, border=ft.Border(bottom=ft.BorderSide(1, BORDE)),
            padding=ft.Padding(left=14, top=0, right=10, bottom=0),
            content=ft.Row([
                logo, marca, migas, ft.Container(expand=True),
                T("RED", 10, GRIS, W6), self.dd_grafo,
                ft.Button(content="Cargar red", icon=ft.Icons.REFRESH_ROUNDED, on_click=self._recargar_grafo,
                          style=self._btn_style(SUBTEXTO, False)),
                ft.Container(width=1, height=20, bgcolor=BORDE2), btn_full, btn_tema, ajustes,
            ], spacing=10, vertical_alignment=CENTRO))


    def _construir_sidebar(self):
        self.nav = {}
        col_nav = ft.Column(spacing=4)
        for k, label, icono, _ in NAV_ITEMS:
            ic = ft.Icon(icono, size=18, color=SUBTEXTO)
            tx = T(label, 12.5, TEXTO, W6, max_lines=1, overflow=ft.TextOverflow.ELLIPSIS, expand=True)
            cont = ft.Container(content=ft.Row([ic, tx], spacing=10, vertical_alignment=CENTRO),
                                padding=ft.Padding(left=12, top=10, right=10, bottom=10), border_radius=9,
                                ink=True, on_click=lambda e, k=k: self._cambiar_vista(k))
            self.nav[k] = (cont, ic, tx)
            col_nav.controls.append(cont)
        pie = ft.Column([T("Graph ADA", 10.5, SUBTEXTO, W6),
                         T("Planificación de trayectos en redes de transporte", 9.5, GRIS, max_lines=2)], spacing=1)
        return ft.Container(
            width=ANCHO_SIDEBAR, bgcolor=PANEL, border=ft.Border(right=ft.BorderSide(1, BORDE)), padding=10,
            content=ft.Column([col_nav, ft.Container(expand=True), pie], spacing=8, horizontal_alignment=STRETCH))


    def _construir_centro(self):
        self.txt_titulo_mapa = ft.Text(spans=[], max_lines=1, overflow=ft.TextOverflow.ELLIPSIS)
        self.txt_info_grafo = T("", 11, GRIS, max_lines=1, overflow=ft.TextOverflow.ELLIPSIS)
        self.chip_online = self._chip("Online", VERDE)
        self.chip_estado = self._chip("Listo", VERDE)
        barra = ft.Container(
            height=ALTO_BARRA_MAPA, bgcolor=PANEL, border=ft.Border(bottom=ft.BorderSide(1, BORDE)),
            padding=ft.Padding(left=14, top=0, right=12, bottom=0),
            content=ft.Row([self.txt_titulo_mapa, ft.Container(self.txt_info_grafo, expand=True),
                            self.chip_online[0], self.chip_estado[0]], spacing=10, vertical_alignment=CENTRO))

        # --- mapa ---
        self.canvas = _Canvas(shapes=[], width=self.cw, height=self.ch)
        self.fondo_pan = ft.GestureDetector(
            content=ft.Container(width=self.cw, height=self.ch, bgcolor="#00000000"),
            on_pan_update=self._pan_fondo)
        self.overlay = ft.Stack([], width=self.cw, height=self.ch)

        def marca(letra, color):
            return ft.Container(width=20, height=20, border_radius=10, bgcolor=color,
                                alignment=ft.Alignment.CENTER, content=T(letra, 10, BLANCO, BOLD))

        self.txt_hud_o = T("—", 12, TITULO, W6)
        self.txt_hud_d = T("—", 12, TITULO, W6)
        hud_od = ft.Container(
            left=10, top=10, bgcolor=_alpha(PANEL, "D9"), border=ft.Border.all(1, C_HUD_BORDE), border_radius=9,
            padding=ft.Padding(left=10, top=8, right=12, bottom=8),
            content=ft.Column([
                ft.Row([marca("A", NARANJA), self.txt_hud_o, T("· origen", 11, GRIS)], spacing=8, vertical_alignment=CENTRO),
                ft.Row([marca("B", ROSA), self.txt_hud_d, T("· destino", 11, GRIS)], spacing=8, vertical_alignment=CENTRO),
            ], spacing=6))
        hud_leyenda = ft.Container(
            left=10, bottom=10, bgcolor=_alpha(PANEL, "D9"), border=ft.Border.all(1, C_HUD_BORDE), border_radius=8,
            padding=ft.Padding(left=10, top=5, right=10, bottom=5),
            content=ft.Row([self._chip_leyenda("Visitado", AMARILLO), self._chip_leyenda("Actual", CIAN),
                            self._chip_leyenda("Opción previa", VIOLETA), self._chip_leyenda("Ruta final", VERDE)],
                           spacing=10))
        btn_centrar = ft.Container(
            right=10, top=10, bgcolor=_alpha(PANEL, "D9"), border=ft.Border.all(1, C_HUD_BORDE), border_radius=8,
            content=self._boton_icono(ft.Icons.CENTER_FOCUS_STRONG_ROUNDED, self._centrar_vista, "Centrar vista", TEXTO, 16))
        zoom_ctrl = ft.Container(
            right=10, bottom=10, bgcolor=_alpha(PANEL, "D9"), border=ft.Border.all(1, C_HUD_BORDE), border_radius=8,
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            content=ft.Column([
                self._boton_icono(ft.Icons.ADD_ROUNDED, lambda e: self._zoom(1.25), "Acercar", TEXTO, 16),
                ft.Container(height=1, bgcolor=C_HUD_BORDE),
                self._boton_icono(ft.Icons.REMOVE_ROUNDED, lambda e: self._zoom(0.8), "Alejar", TEXTO, 16),
            ], spacing=0))
        self.stack_mapa = ft.Stack([self.canvas, self.fondo_pan, self.overlay, hud_od, hud_leyenda,
                                    btn_centrar, zoom_ctrl], width=self.cw, height=self.ch)
        self.lienzo = ft.Container(self.stack_mapa, width=self.cw, height=self.ch, bgcolor=C_CANVAS,
                                   clip_behavior=ft.ClipBehavior.HARD_EDGE)
        mapa = ft.Container(self.lienzo, expand=True, bgcolor=C_CANVAS, alignment=ft.Alignment.TOP_LEFT)
        return ft.Column([barra, mapa, self._construir_inferior()], expand=True, spacing=0,
                         horizontal_alignment=STRETCH)


    def _construir_inferior(self):
        self.iconos_inferior = {}
        fila = []
        for k, _, _, _ in NAV_ITEMS:
            icono = {"dashboard": ft.Icons.INSIGHTS_ROUNDED, "planificacion": ft.Icons.HISTORY_ROUNDED,
                     "editor": ft.Icons.MAP_ROUNDED, "algoritmos": ft.Icons.FUNCTIONS_ROUNDED,
                     "heuristica": ft.Icons.EXPLORE_ROUNDED, "reportes": ft.Icons.LIST_ALT_ROUNDED}[k]
            ic = ft.Icon(icono, size=16, color=NARANJA, visible=(k == self.vista))
            self.iconos_inferior[k] = ic
            fila.append(ic)
        self.txt_titulo_inferior = T("Historial de Rutas", 13, TITULO, BOLD)
        self.txt_aviso = T("", 11, ROJO, W6, max_lines=1, overflow=ft.TextOverflow.ELLIPSIS, expand=True)
        self.acciones_editor = ft.Row([
            self._chip_boton("Red urbana", ft.Icons.LOCATION_CITY_ROUNDED, CIAN, lambda e: self._cargar_grafo("vida_real")),
            self._chip_boton("Limpiar red", ft.Icons.DELETE_SWEEP_ROUNDED, ROJO, lambda e: self._cargar_grafo("personalizado")),
        ], spacing=6, visible=(self.vista == "editor"))
        self.txt_info_inferior = T("", 11, GRIS)
        barra = ft.Container(
            height=ALTO_BARRA, border=ft.Border(bottom=ft.BorderSide(1, BORDE)),
            padding=ft.Padding(left=14, top=0, right=14, bottom=0),
            content=ft.Row(fila + [self.txt_titulo_inferior, self.txt_aviso, self.acciones_editor, self.txt_info_inferior],
                           spacing=8, vertical_alignment=CENTRO))
        self.vistas = {
            "dashboard": self._vista_dashboard(),
            "planificacion": self._vista_historial(),
            "editor": self._vista_editor(),
            "algoritmos": self._vista_algoritmos(),
            "heuristica": self._vista_heuristica(),
            "reportes": self._vista_reportes(),
        }
        self.cuerpo_inferior = ft.Container(expand=True, content=self.vistas[self.vista])
        return ft.Container(
            height=ALTO_INFERIOR, bgcolor=PANEL, border=ft.Border(top=ft.BorderSide(1, BORDE)),
            content=ft.Column([barra, self.cuerpo_inferior], spacing=0, horizontal_alignment=STRETCH))

    def _vista_historial(self):
        self.col_historial = ft.Column(spacing=0, expand=True)
        return ft.Container(self.col_historial, padding=ft.Padding(left=14, top=4, right=14, bottom=4), expand=True)

    
    def _tarjeta_editor(self, titulo, icono, filas):
        cab = ft.Row([ft.Icon(icono, size=14, color=NARANJA), T(titulo, 10.5, SUBTEXTO, W6)],
                     spacing=6, vertical_alignment=CENTRO)
        return ft.Container(
            expand=True, bgcolor=CARD, border=ft.Border.all(1, BORDE2), border_radius=9,
            padding=ft.Padding(left=10, top=8, right=10, bottom=8),
            content=ft.Column([cab] + filas, spacing=6))

    def _vista_editor(self):
        H = H_CTRL
        
        self.tf_lugar = self._textfield(hint_text="Nombre de la nueva estación", expand=True, height=H,
                                        on_submit=self._agregar_lugar)
        self.dd_del_nodo = self._dropdown(None, None, expand=True, height=H)
        card_est = self._tarjeta_editor("ESTACIONES", ft.Icons.PLACE_ROUNDED, [
            ft.Row([self.tf_lugar], spacing=6),
            ft.Row([self._boton("Crear", NARANJA, True, ft.Icons.ADD_ROUNDED, self._agregar_lugar, expand=True),
                    self._boton("Nodo auto", SUBTEXTO, False, ft.Icons.AUTO_AWESOME_ROUNDED, self._agregar_nodo, expand=True)],
                   spacing=6),
            ft.Row([self.dd_del_nodo,
                    self._boton("Quitar", ROJO, False, ft.Icons.REMOVE_ROUNDED, self._eliminar_nodo, width=100)], spacing=6),
        ])
       
        self.dd_u = self._dropdown(None, None, expand=True, height=H)
        self.dd_v = self._dropdown(None, None, expand=True, height=H)
        self.tf_peso = self._textfield(value="1", width=88, height=H, on_submit=self._agregar_arista,
                                       suffix=ft.Text("km", size=11, color=SUBTEXTO))
        self.dd_del_arista = self._dropdown(None, None, expand=True, height=H)
        card_con = self._tarjeta_editor("CONEXIONES", ft.Icons.LINK_ROUNDED, [
            ft.Row([self.dd_u, T("—", 12, GRIS), self.dd_v], spacing=6, vertical_alignment=CENTRO),
            ft.Row([self.tf_peso,
                    self._boton("Conectar", VERDE, True, ft.Icons.LINK_ROUNDED, self._agregar_arista, expand=True)], spacing=6),
            ft.Row([self.dd_del_arista,
                    self._boton("Quitar", ROJO, False, ft.Icons.LINK_OFF_ROUNDED, self._eliminar_arista, width=100)], spacing=6),
        ])
       
        self.dd_h_nodo = self._dropdown(None, None, expand=True, height=H)
        self.tf_h_valor = self._textfield(hint_text="h", width=70, height=H, on_submit=self._asignar_heuristica)
        self.btn_modo_h = {}
        seg = ft.Container(border=ft.Border.all(1, BORDE2), border_radius=8, bgcolor=CARD2, expand=True, height=H,
                           clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                           content=ft.Row([self._seg_modo_h("auto", "Automática"), self._seg_modo_h("manual", "Manual")],
                                          spacing=0))
        self.txt_h_estado = T("", 10, GRIS, max_lines=1, overflow=ft.TextOverflow.ELLIPSIS)
        card_h = self._tarjeta_editor("HEURÍSTICA h(n) PARA A*", ft.Icons.EXPLORE_ROUNDED, [
            ft.Row([self.dd_h_nodo, self.tf_h_valor,
                    self._boton("Asignar", CIAN, False, ft.Icons.CHECK_ROUNDED, self._asignar_heuristica, width=104)], spacing=6),
            ft.Row([seg, self._boton_icono(ft.Icons.RESTART_ALT_ROUNDED, self._restablecer_heuristica,
                                           "Restaurar la tabla predefinida de la red (o la heurística automática)")],
                   spacing=6, vertical_alignment=CENTRO),
            self.txt_h_estado,
        ])
        return ft.Container(ft.Row([card_est, card_con, card_h], spacing=8, expand=True, vertical_alignment=STRETCH),
                            padding=8, expand=True)

    def _seg_modo_h(self, k, label):
        tx = T(label, 11, SUBTEXTO, W6)
        cont = ft.Container(expand=True, height=H_CTRL, alignment=ft.Alignment.CENTER, content=tx, ink=True,
                            on_click=lambda e, k=k: self._cambiar_modo_h(k))
        self.btn_modo_h[k] = (cont, tx)
        return cont

    def _vista_algoritmos(self):
        self.cards_alg = {}
        cards = []
        for k, (t, e, estructura, optimo, desc) in ANALISIS.items():
            titulo = T(k, 14, TITULO, BOLD)
            chip = ft.Container(content=T("Óptimo" if optimo else "No óptimo", 9.5, VERDE if optimo else SUBTEXTO, W6),
                                bgcolor=_alpha(VERDE, "26") if optimo else _alpha(GRIS, "33"), border_radius=4,
                                padding=ft.Padding(left=6, top=2, right=6, bottom=2))
            cont = ft.Container(
                expand=True, bgcolor=CARD, border=ft.Border.all(1, BORDE2), border_radius=9, padding=10, ink=True,
                on_click=lambda e, k=k: self._seleccionar_algoritmo(k),
                content=ft.Column([
                    ft.Row([titulo, chip], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    T(f"T = {t}", 10.5, NARANJA_CLARO, font_family=MONO),
                    T(f"S = {e}  ·  {estructura}", 10.5, VIOLETA_CLARO, font_family=MONO),
                    T(desc, 10.5, SUBTEXTO, max_lines=2, overflow=ft.TextOverflow.ELLIPSIS),
                ], spacing=3))
            self.cards_alg[k] = (cont, titulo)
            cards.append(cont)
        return ft.Container(ft.Row(cards, spacing=8, expand=True, vertical_alignment=STRETCH), padding=8, expand=True)

    def _vista_heuristica(self):
        self.txt_heur_nombre = T("", 13, CIAN, BOLD, max_lines=1, overflow=ft.TextOverflow.ELLIPSIS)
        self.txt_heur_formula = T("", 12, None, BOLD, font_family=MONO, max_lines=2)
        self.txt_heur_detalle = T("", 10.5, TEXTO, max_lines=2)
        self.txt_heur_adm = T("", 10.5, VERDE, W6, max_lines=2)
        self.txt_heur_desc = T("", 10.5, SUBTEXTO, max_lines=3, overflow=ft.TextOverflow.ELLIPSIS)
        tarjeta = ft.Container(
            width=300, bgcolor=CARD, border=ft.Border.all(1, BORDE2), border_radius=9,
            padding=ft.Padding(left=10, top=8, right=10, bottom=8),
            content=ft.Column([
                ft.Row([ft.Icon(ft.Icons.EXPLORE_ROUNDED, size=15, color=CIAN), self.txt_heur_nombre],
                       spacing=6, vertical_alignment=CENTRO),
                self.txt_heur_formula, self.txt_heur_detalle, self.txt_heur_adm, self.txt_heur_desc,
            ], spacing=3))
        self.fila_tablas_heur = ft.Row([], spacing=8, expand=True, vertical_alignment=STRETCH)
        return ft.Container(ft.Row([tarjeta, self.fila_tablas_heur], spacing=8, expand=True, vertical_alignment=STRETCH),
                            padding=8, expand=True)

    def _refrescar_heuristica(self):
    
        g = self.grafo
        manual = g.modo_h == "manual"
        predef = manual and bool(g.h_predefinida)
        self.txt_heur_nombre.value = ("Heurística predefinida de la red" if predef else
                                      "Heurística manual (editor)" if manual else "Heurística automática · entera")
        self.txt_heur_formula.value = ("h(n) = tabla de enteros incluida en la red" if predef else
                                       "h(n) = valor entero asignado en el editor" if manual
                                       else "h(n) = ⌊ √(Δx² + Δy²) / r ⌋")
        if not self.destino or self.destino not in g.nodos:
            self.txt_heur_detalle.value = "Selecciona un destino para evaluar h(n)."
            self.txt_heur_adm.value = ""
            self.txt_heur_desc.value = ""
            self.fila_tablas_heur.controls = []
            return
        r, filas = g.tabla_heuristica(self.destino)
        reales = g.costos_reales_hasta(self.destino)
        no_adm = [n for n, h, _ in filas if n in reales and h > reales[n] + 1e-9]
        total = len(filas)
        filas = filas[:MAX_FILAS_HEURISTICA]
        nota = f"  ·  mostrando {len(filas)} de {total}" if total > len(filas) else ""
        if manual:
            ref = f"  ·  tabla pensada para D = {g.h_ref}" if g.h_ref and g.h_ref != self.destino else ""
            self.txt_heur_detalle.value = (f"{len(g.h_manual)}/{total} estaciones con valor (sin valor → h = 0)"
                                           f"  ·  destino D = {self.destino}{ref}{nota}")
            self.txt_heur_desc.value = ("Todos los valores son enteros > 0 salvo en el destino (h = 0). "
                                        "Puedes cambiarlos en Editor de Red → tarjeta Heurística, o volver a la "
                                        "automática con el botón ↺ del editor." if predef else
                                        "Define o cambia los valores en Editor de Red → tarjeta Heurística.")
        else:
            self.txt_heur_detalle.value = f"r = máx d(u,v)/peso(u,v) = {r:.2f} u/km  ·  destino D = {self.destino}{nota}"
            self.txt_heur_desc.value = ("Distancia en línea recta al destino convertida a km y truncada a entero. "
                                        "Puedes definir tu propia h(n) en Editor de Red.")
        if no_adm:
            self.txt_heur_adm.value = (f"⚠ No admisible en {len(no_adm)} estación(es): h(n) > h*(n) "
                                       f"→ A* puede no hallar la ruta óptima")
            self.txt_heur_adm.color = AMBAR
        else:
            self.txt_heur_adm.value = "✓ Admisible: h(n) ≤ h*(n) (costo real mínimo hasta D) en todas las estaciones"
            self.txt_heur_adm.color = VERDE
        g_exp = {}
        res, ctx = self.ultimo_res, self.ctx_res
        if res and ctx and ctx[0] == "A*" and ctx[2] == self.destino:
            g_exp = res.get("g_expandidos") or {}
        anchos = (None, 56, 66, 62, 68)
        cabeceras = ("Nodo", "h(n)", "h*(n) real", "g(n)", "f = g+h")

        def celda(txt, ancho, color=None, weight=None, mono=True):
            t = T(txt, 10.5, color, weight, font_family=MONO if mono else None, max_lines=1,
                  overflow=ft.TextOverflow.ELLIPSIS)
            return ft.Container(t, width=ancho, expand=ancho is None, padding=ft.Padding(left=3, top=0, right=3, bottom=0))

        columnas = max(1, min(3, int((self.cw - 300 - 32) // 330)))
        por_col = max(1, math.ceil(len(filas) / columnas))
        tablas = []
        for c in range(columnas):
            trozo = filas[c * por_col:(c + 1) * por_col]
            if not trozo:
                break
            cab = ft.Container(height=18, border=ft.Border(bottom=ft.BorderSide(1, BORDE)),
                               content=ft.Row([celda(h, a, SUBTEXTO, BOLD, mono=False) for h, a in zip(cabeceras, anchos)],
                                              spacing=0, vertical_alignment=CENTRO))
            cuerpo = []
            for n, hval, definida in trozo:
                color_n = ROSA if n == self.destino else (NARANJA if n == self.origen else TEXTO)
                real = reales.get(n)
                gval = g_exp.get(n)
                expandido = gval is not None
                mala = real is not None and hval > real + 1e-9
                cuerpo.append(ft.Container(
                    height=18, border=ft.Border(bottom=ft.BorderSide(1, BORDE)),
                    bgcolor=_alpha(CIAN, "14") if expandido else None,
                    content=ft.Row([
                        celda(n, None, color_n, BOLD),
                        celda(f"{hval}" + ("" if definida else "*"), 56, ROJO if mala else (CIAN if definida else GRIS), BOLD),
                        celda(f"{real:g}" if real is not None else "∞", 66, SUBTEXTO),
                        celda(f"{gval:g}" if expandido else "—", 62, TEXTO if expandido else GRIS),
                        celda(f"{gval + hval:g}" if expandido else "—", 68, VERDE if expandido else GRIS,
                              BOLD if expandido else None),
                    ], spacing=0, vertical_alignment=CENTRO)))
            tablas.append(ft.Container(
                expand=True, bgcolor=CARD, border=ft.Border.all(1, BORDE2), border_radius=9,
                padding=ft.Padding(left=6, top=4, right=6, bottom=4),
                content=ft.Column([cab, ft.Column(cuerpo, spacing=0, scroll=ft.ScrollMode.AUTO, expand=True)],
                                  spacing=0, expand=True)))
        self.fila_tablas_heur.controls = tablas

    def _refrescar_heuristica_si_visible(self):
        if self.vista == "heuristica":
            self._refrescar_heuristica()

    def _vista_reportes(self):
        self.txt_ady_rep = T("", 10.5, TEXTO, font_family=MONO)
        self.txt_rep_ultimo = T("", 11.5, TEXTO)
        izquierda = ft.Container(
            expand=True, padding=ft.Padding(left=14, top=6, right=10, bottom=6),
            content=ft.Column([self.txt_ady_rep], scroll=ft.ScrollMode.AUTO, expand=True))
        derecha = ft.Container(
            width=340, border=ft.Border(left=ft.BorderSide(1, BORDE)),
            padding=ft.Padding(left=12, top=6, right=12, bottom=6),
            content=ft.Column([T("ÚLTIMO CÁLCULO", 10, GRIS, W6), self.txt_rep_ultimo], spacing=4))
        return ft.Row([izquierda, derecha], spacing=0, expand=True, vertical_alignment=STRETCH)

    def _vista_dashboard(self):
        self.kpis = {}
        tiles = []
        for key, titulo, color in [("v", "Estaciones |V|", TITULO), ("e", "Conexiones |E|", TITULO),
                                   ("rutas", "Rutas calculadas", NARANJA), ("exito", "Tasa de éxito", VERDE),
                                   ("prom_t", "Prom. tiempo", VIOLETA_CLARO)]:
            val = T("—", 20, color, BOLD, font_family=MONO)
            self.kpis[key] = val
            tiles.append(ft.Container(
                expand=True, bgcolor=CARD, border=ft.Border.all(1, BORDE2), border_radius=9,
                padding=ft.Padding(left=12, top=8, right=12, bottom=8),
                content=ft.Column([T(titulo, 10, GRIS, W6, max_lines=1, overflow=ft.TextOverflow.ELLIPSIS), val], spacing=2)))
        self.txt_dash_estado = T("● Sistema en línea", 11, VERDE, W6)
        leyenda = ft.Row([T("LEYENDA", 10, GRIS, W6)] + [
            self._chip_leyenda(t, c) for t, c in [("Origen", NARANJA), ("Destino", ROSA), ("Visitado", AMARILLO),
                                                   ("Nodo actual", CIAN), ("Opción previa", VIOLETA),
                                                   ("Ruta actual", CIAN), ("Ruta final", VERDE)]
        ] + [ft.Container(expand=True), self.txt_dash_estado], spacing=12, vertical_alignment=CENTRO)
        return ft.Container(ft.Column([ft.Row(tiles, spacing=8), leyenda], spacing=10),
                            padding=ft.Padding(left=12, top=10, right=12, bottom=6), expand=True)

   
    def _card_alg(self, k, icono):
        ic = ft.Icon(icono, size=20, color=SUBTEXTO)
        tx = T(k, 12, TEXTO, BOLD)
        cont = ft.Container(
            expand=True, height=54, bgcolor=CARD2, border=ft.Border.all(1, BORDE2), border_radius=9, ink=True,
            alignment=ft.Alignment.CENTER, on_click=lambda e, k=k: self._seleccionar_algoritmo(k),
            content=ft.Column([ic, tx], spacing=2, alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=CENTRO))
        self.btn_alg[k] = (cont, ic, tx)
        return cont

    def _seg_vel(self, k, label):
        tx = T(label, 11, SUBTEXTO, W6)
        cont = ft.Container(expand=True, height=28, alignment=ft.Alignment.CENTER, content=tx, ink=True,
                            on_click=lambda e, k=k: self._cambiar_velocidad(k))
        self.btn_vel[k] = (cont, tx)
        return cont

    def _construir_panel_derecho(self):
        barra = ft.Container(
            height=ALTO_BARRA_MAPA, border=ft.Border(bottom=ft.BorderSide(1, BORDE)),
            padding=ft.Padding(left=14, top=0, right=12, bottom=0),
            content=ft.Row([T("Algoritmo de Búsqueda", 14, TITULO, BOLD), ft.Container(expand=True),
                            ft.Icon(ft.Icons.CLOSE_ROUNDED, size=16, color=GRIS)], vertical_alignment=CENTRO))
       
        self.dd_origen = self._dropdown(self.origen, self._cambiar_origen, expand=True)
        self.dd_destino = self._dropdown(self.destino, self._cambiar_destino, expand=True)

        def fila_punto(color, etiqueta, dd, icono):
            return ft.Row([ft.Container(width=9, height=9, border_radius=5, bgcolor=color),
                           T(etiqueta, 12, TEXTO, BOLD, width=56), dd, ft.Icon(icono, size=16, color=GRIS)],
                          spacing=8, vertical_alignment=CENTRO)

        btn_swap = self._boton_icono(ft.Icons.SWAP_VERT_ROUNDED, self._intercambiar, "Intercambiar origen y destino", size=16)
        sec_od = ft.Column([
            ft.Row([T("Optimización de Rutas", 12, TEXTO, BOLD), ft.Container(expand=True), btn_swap], vertical_alignment=CENTRO),
            fila_punto(NARANJA, "Origen:", self.dd_origen, ft.Icons.WAREHOUSE_ROUNDED),
            fila_punto(ROSA, "Destino:", self.dd_destino, ft.Icons.APARTMENT_ROUNDED),
            T("Clic en una estación = origen · clic derecho / doble clic = destino", 9.5, GRIS),
        ], spacing=5)
       
        self.btn_alg = {}
        fila_alg = ft.Row([self._card_alg("DFS", ft.Icons.ACCOUNT_TREE_ROUNDED),
                           self._card_alg("BFS", ft.Icons.HUB_ROUNDED),
                           self._card_alg("Dijkstra", ft.Icons.POLYLINE_ROUNDED)], spacing=8)
        ic_astar = ft.Icon(ft.Icons.AUTO_AWESOME_ROUNDED, size=18, color=TEXTO)
        tx_astar = T("A*", 13, TEXTO, BOLD)
        astar = ft.Container(
            height=38, bgcolor=CARD2, border=ft.Border.all(1, BORDE2), border_radius=9, ink=True,
            alignment=ft.Alignment.CENTER, on_click=lambda e: self._seleccionar_algoritmo("A*"),
            content=ft.Row([ic_astar, tx_astar], spacing=8, alignment=ft.MainAxisAlignment.CENTER,
                           vertical_alignment=CENTRO))
        self.btn_alg["A*"] = (astar, ic_astar, tx_astar)
        sec_alg = ft.Column([T("Selección de Algoritmo:", 12, TEXTO, BOLD), fila_alg, astar], spacing=6)
        
        self.btn_vel = {}
        seg = ft.Container(border=ft.Border.all(1, BORDE2), border_radius=8, bgcolor=CARD2, expand=True,
                           clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                           content=ft.Row([self._seg_vel("lento", "Lenta"), self._seg_vel("normal", "Normal"),
                                           self._seg_vel("rapido", "Rápida")], spacing=0))
        fila_vel = ft.Row([ft.Icon(ft.Icons.SPEED_ROUNDED, size=16, color=SUBTEXTO), T("Velocidad", 12, TEXTO, BOLD), seg],
                          spacing=8, vertical_alignment=CENTRO)
        
        self.btn_calcular = ft.Button(content="Calcular ruta con BFS", icon=ft.Icons.PLAY_ARROW_ROUNDED, height=42,
                                      on_click=self._calcular_o_saltar, style=self._btn_style(NARANJA, True, alto_extra=True))
       
        self.iconos_res = {
            "idle": ft.Icon(ft.Icons.HOURGLASS_TOP_ROUNDED, size=18, color=GRIS),
            "running": ft.Icon(ft.Icons.SENSORS_ROUNDED, size=18, color=CIAN, visible=False),
            "done": ft.Icon(ft.Icons.CHECK_CIRCLE_ROUNDED, size=18, color=VERDE, visible=False),
            "nopath": ft.Icon(ft.Icons.CANCEL_ROUNDED, size=18, color=ROSA, visible=False),
        }
        self.txt_res_titulo = T("Sin cálculo", 13, SUBTEXTO, BOLD)
        self.barra_prog = ft.ProgressBar(value=0, color=CIAN, bgcolor=BORDE, visible=False)
        self.txt_res_prog = T("", 10.5, SUBTEXTO, visible=False)
        self.txt_res_fgh = T("", 11, CIAN, W6, font_family=MONO, max_lines=2,
                             overflow=ft.TextOverflow.ELLIPSIS, visible=False)
        self.txt_res_hint = T("Selecciona origen, destino y algoritmo; luego pulsa Calcular ruta.", 11, SUBTEXTO)
        self.lineas_res = {k: ft.Text(spans=[], size=12, visible=False)
                           for k in ("dist", "saltos", "tiempo", "nodos", "heur")}
        self.txt_res_ruta = ft.Text(spans=[], size=11, font_family=MONO, max_lines=3,
                                    overflow=ft.TextOverflow.ELLIPSIS, visible=False)
        self.txt_t = T("", 10.5, NARANJA_CLARO, font_family=MONO)
        self.txt_e = T("", 10.5, VIOLETA_CLARO, font_family=MONO)
        self.txt_desc = T("", 10.5, SUBTEXTO, max_lines=2, overflow=ft.TextOverflow.ELLIPSIS)
        self.card_res = ft.Container(
            expand=True, bgcolor=CARD, border=ft.Border.all(1, BORDE2), border_radius=9, padding=10,
            content=ft.Column([
                ft.Row([self.txt_res_titulo, ft.Container(expand=True)] + list(self.iconos_res.values()),
                       vertical_alignment=CENTRO),
                self.barra_prog, self.txt_res_prog, self.txt_res_fgh, self.txt_res_hint,
                *self.lineas_res.values(), self.txt_res_ruta,
                ft.Container(expand=True),
                ft.Divider(height=1, color=BORDE),
                ft.Row([ft.Icon(ft.Icons.FUNCTIONS_ROUNDED, size=13, color=NARANJA), T("Complejidad", 11, TEXTO, BOLD)], spacing=5),
                self.txt_t, self.txt_e, self.txt_desc,
            ], spacing=3, scroll=ft.ScrollMode.AUTO))
        cuerpo = ft.Container(expand=True, padding=12,
                              content=ft.Column([sec_od, sec_alg, fila_vel, self.btn_calcular, self.card_res],
                                                spacing=10, expand=True, horizontal_alignment=STRETCH))
        return ft.Container(width=ANCHO_DERECHO, bgcolor=PANEL, border=ft.Border(left=ft.BorderSide(1, BORDE)),
                            content=ft.Column([barra, cuerpo], spacing=0, expand=True, horizontal_alignment=STRETCH))

   
    def _alternar_pantalla_completa(self, e=None):
        """F11 / botón de la cabecera: pantalla completa real (sin barra de título)."""
        try:
            w = self.page.window
            w.full_screen = not bool(getattr(w, "full_screen", False))
            if not w.full_screen:
                w.maximized = True          
            self.page.update()
        except Exception:
            pass

    def _al_pulsar_tecla(self, e):
        tecla = getattr(e, "key", "") or ""
        if tecla == "F11":
            self._alternar_pantalla_completa()
        elif tecla == "Escape":
            try:
                if getattr(self.page.window, "full_screen", False):
                    self._alternar_pantalla_completa()
            except Exception:
                pass

    def _on_resize(self, e=None):
        self._ajustar_tamano()
        self._refrescar_heuristica_si_visible()
        self.renderizar()
        self.page.update()

    def _ajustar_tamano(self):
        pw = self.page.width or getattr(getattr(self.page, "window", None), "width", None) or 1400
        ph = self.page.height or getattr(getattr(self.page, "window", None), "height", None) or 860
        self.cw = max(320, int(pw - ANCHO_SIDEBAR - ANCHO_DERECHO - 2))
        self.ch = max(200, int(ph - ALTO_HEADER - ALTO_BARRA_MAPA - ALTO_INFERIOR - 2))
        for c in (self.canvas, self.overlay, self.stack_mapa, self.lienzo, self.fondo_pan.content):
            c.width, c.height = self.cw, self.ch
        self.ctrl_nodos = {}

  
    def _refrescar_todo(self):
        self._refrescar_nav()
        self._refrescar_botones_alg()
        self._refrescar_velocidad()
        self._refrescar_modo_h()
        self._refrescar_analisis()
        self._refrescar_info()
        self._refrescar_hud()
        self._refrescar_historial()
        self._refrescar_estadisticas()
        self._refrescar_adyacencia()
        self._refrescar_reportes()
        self._refrescar_heuristica()

    def _refrescar_nav(self):
        for k, (cont, ic, tx) in self.nav.items():
            activo = k == self.vista
            cont.bgcolor = NARANJA if activo else None
            ic.color = BLANCO if activo else SUBTEXTO
            tx.color = BLANCO if activo else TEXTO
        for k, ic in self.iconos_inferior.items():
            ic.visible = k == self.vista
        self.txt_titulo_inferior.value = next(t for kk, _, _, t in NAV_ITEMS if kk == self.vista)
        self.acciones_editor.visible = self.vista == "editor"

    def _refrescar_botones_alg(self):
        for k, (cont, ic, tx) in self.btn_alg.items():
            on = k == self.algoritmo
            if k == "A*":
                cont.bgcolor = NARANJA if on else CARD2
                cont.border = ft.Border.all(1, NARANJA if on else BORDE2)
                ic.color = tx.color = BLANCO if on else TEXTO
            else:
                cont.bgcolor = NARANJA_SUAVE if on else CARD2
                cont.border = ft.Border.all(1, NARANJA if on else BORDE2)
                ic.color = tx.color = NARANJA if on else TEXTO
        for k, (cont, titulo) in getattr(self, "cards_alg", {}).items():
            on = k == self.algoritmo
            cont.bgcolor = NARANJA_SUAVE if on else CARD
            cont.border = ft.Border.all(1, NARANJA if on else BORDE2)
            titulo.color = NARANJA if on else TITULO
        if not self.animacion_activa:
            self.btn_calcular.content = f"Calcular ruta con {self.algoritmo}"

    def _refrescar_velocidad(self):
        for k, (cont, tx) in self.btn_vel.items():
            on = k == self.velocidad_anim
            cont.bgcolor = C_SEG_BG if on else None
            tx.color = C_SEG_TXT if on else SUBTEXTO

    def _refrescar_modo_h(self):
        modo = self.grafo.modo_h
        for k, (cont, tx) in self.btn_modo_h.items():
            on = k == modo
            cont.bgcolor = C_SEG_BG if on else None
            tx.color = C_SEG_TXT if on else SUBTEXTO
        n = self.grafo.n_vertices()
        if n > MAX_OPCIONES_DROPDOWN:
            self.txt_h_estado.value = f"Edición manual desactivada en grafos grandes (> {MAX_OPCIONES_DROPDOWN} nodos)"
        elif modo == "manual":
            base = f"Predefinida para D = {self.grafo.h_ref}" if self.grafo.h_predefinida else "Manual"
            self.txt_h_estado.value = f"{base} · {len(self.grafo.h_manual)}/{n} estaciones con valor · sin valor → h = 0"
        else:
            self.txt_h_estado.value = "Automática: h(n) = ⌊ línea recta al destino / r ⌋ (entera)"

    def _refrescar_analisis(self):
        t, e, _, _, desc = ANALISIS[self.algoritmo]
        self.txt_t.value = f"Temporal: T(V,E) = {t}"
        self.txt_e.value = f"Espacial: S(V,E) = {e}"
        self.txt_desc.value = desc

    def _refrescar_info(self):
        g = self.grafo
        titulo = CATALOGO_GRAFOS.get(self.grafo_clave, (self.grafo_clave,))[0]
        self.txt_titulo_mapa.spans = [
            ft.TextSpan("Graph ADA - ", ft.TextStyle(size=13.5, weight=W6, color=TITULO)),
            ft.TextSpan(titulo, ft.TextStyle(size=13.5, weight=W5, color=SUBTEXTO))]
        grande = g.n_vertices() > UMBRAL_GRAFO_GRANDE
        extra = f" · generada en {self.gen_ms:.1f} ms" if self.gen_ms else ""
        self.txt_info_grafo.value = f"|V|={g.n_vertices()} · |E|={g.n_aristas()} · km{extra}"
        self.txt_info_inferior.value = f"|V|={g.n_vertices()} · |E|={g.n_aristas()}"
        if not self.animacion_activa:
            self._set_chip(self.chip_estado, "Alto rendimiento" if grande else "Listo", AMBAR if grande else VERDE)

    def _refrescar_hud(self):
        self.txt_hud_o.value = self.origen or "—"
        self.txt_hud_d.value = self.destino or "—"

    def _refrescar_adyacencia(self):
        self.txt_ady_rep.value = self.grafo.lista_adyacencia_texto(MAX_LINEAS_ADYACENCIA)

    def _refrescar_reportes(self):
        g = self.grafo
        n = g.n_vertices()
        res = self.ultimo_res
        if res and self.ctx_res:
            alg = self.ctx_res[0]
            if res["ruta"]:
                detalle = f"ruta de {res['costo']:g} km en {len(res['ruta']) - 1} saltos"
            else:
                detalle = "sin ruta"
            if alg == "A*" and res.get("heuristica"):
                detalle += f" · heurística {res['heuristica']['nombre']}"
            pct = (100 * res["explorados"] / n) if n else 0
            self.txt_rep_ultimo.value = (f"{alg}: {detalle}\nExplorados {res['explorados']}/{n} nodos ({pct:.1f}%) "
                                         f"· {res['tiempo_ms']:.3f} ms")
        else:
            self.txt_rep_ultimo.value = "Sin ejecuciones."

    def _refrescar_historial(self):
        anchos = {"Ruta": 68, "Algoritmo": 78, "Distancia": 84, "Saltos": 56, "Nodos exp.": 84, "Estado": 92}

        def celda(control, ancho=None):
            return ft.Container(control, width=ancho, expand=ancho is None,
                                padding=ft.Padding(left=4, top=0, right=4, bottom=0))

        cab = ft.Container(
            height=20, border=ft.Border(bottom=ft.BorderSide(1, BORDE)),
            content=ft.Row([celda(T(c, 10.5, SUBTEXTO, BOLD), anchos.get(c))
                            for c in ("Ruta", "Algoritmo", "Trayecto", "Distancia", "Saltos", "Nodos exp.", "Estado")],
                           spacing=0, vertical_alignment=CENTRO))
        filas = [cab]
        if not self.historial:
            filas.append(ft.Container(T("Aún no hay rutas calculadas. Pulsa “Calcular ruta” para registrar la primera.", 11.5, GRIS),
                                      padding=ft.Padding(left=4, top=8, right=4, bottom=0)))
        for h in reversed(self.historial[-MAX_FILAS_HISTORIAL:]):
            ok = h["ok"]
            trayecto = ft.Text(spans=[
                ft.TextSpan(h["origen"], ft.TextStyle(color=NARANJA, weight=BOLD, size=11, font_family=MONO)),
                ft.TextSpan("  →  ", ft.TextStyle(color=GRIS, size=11)),
                ft.TextSpan(h["destino"], ft.TextStyle(color=ROSA, weight=BOLD, size=11, font_family=MONO))],
                max_lines=1, overflow=ft.TextOverflow.ELLIPSIS)
            alg = ft.Container(T(h["algoritmo"], 10.5, NARANJA_CLARO, W6, font_family=MONO), bgcolor=CARD2,
                               border_radius=4, padding=ft.Padding(left=6, top=1, right=6, bottom=1))
            filas.append(ft.Container(
                height=22, border=ft.Border(bottom=ft.BorderSide(1, BORDE)),
                content=ft.Row([
                    celda(T(f"Ruta #{h['id']}", 11.5, TEXTO, W6), anchos["Ruta"]),
                    celda(ft.Row([alg]), anchos["Algoritmo"]),
                    celda(trayecto),
                    celda(T(f"{h['costo']:g} km" if ok else "—", 11.5), anchos["Distancia"]),
                    celda(T(str(h["saltos"]) if ok else "—", 11.5), anchos["Saltos"]),
                    celda(T(str(h["explorados"]), 11.5), anchos["Nodos exp."]),
                    celda(T("Completada" if ok else "Sin ruta", 11.5, VERDE if ok else ROSA, W6), anchos["Estado"]),
                ], spacing=0, vertical_alignment=CENTRO)))
        self.col_historial.controls = filas

    def _refrescar_estadisticas(self):
        h = self.historial
        g = self.grafo
        self.kpis["v"].value = str(g.n_vertices())
        self.kpis["e"].value = str(g.n_aristas())
        self.kpis["rutas"].value = str(len(h))
        if h:
            oks = sum(1 for x in h if x["ok"])
            self.kpis["exito"].value = f"{round(100 * oks / len(h))}%"
            self.kpis["prom_t"].value = f"{sum(x['tiempo_ms'] for x in h) / len(h):.3f} ms"
        else:
            self.kpis["exito"].value = self.kpis["prom_t"].value = "—"

    def _estado_res(self, modo):
        for k, ic in self.iconos_res.items():
            ic.visible = k == modo
        self.barra_prog.visible = self.txt_res_prog.visible = modo == "running"
        self.txt_res_fgh.visible = modo == "running"
        self.txt_res_hint.visible = modo == "idle"
        for t in self.lineas_res.values():
            t.visible = modo in ("done", "nopath")
        self.txt_res_ruta.visible = modo == "done"

    def _linea(self, clave, etiqueta, valor, color=None):
        self.lineas_res[clave].spans = [
            ft.TextSpan(f"{etiqueta}: ", ft.TextStyle(size=12, color=SUBTEXTO)),
            ft.TextSpan(valor, ft.TextStyle(size=12, color=TEXTO if color is None else color, weight=BOLD))]

    def _mostrar_idle(self):
        self._estado_res("idle")
        self.txt_res_titulo.value, self.txt_res_titulo.color = "Sin cálculo", SUBTEXTO
        self.btn_calcular.content = f"Calcular ruta con {self.algoritmo}"
        self.btn_calcular.icon = ft.Icons.PLAY_ARROW_ROUNDED
        self.btn_calcular.style = self._btn_style(NARANJA, True, alto_extra=True)
        self.txt_dash_estado.value, self.txt_dash_estado.color = "● Sistema en línea", VERDE
        self._refrescar_info()

    def _mostrar_ejecutando(self, res, i=0, n=1):
        self._estado_res("running")
        self.txt_res_titulo.value, self.txt_res_titulo.color = f"Ejecutando {self.algoritmo}…", CIAN
        self.barra_prog.value = i / n if n else 0
        self.txt_res_prog.value = f"Paso {i} / {n}   ·   Nodos expandidos: {res['explorados']}"
        self.btn_calcular.content = "Saltar al resultado"
        self.btn_calcular.icon = ft.Icons.STOP_ROUNDED
        self.btn_calcular.style = self._btn_style(ROSA, True, alto_extra=True)
        self._set_chip(self.chip_estado, f"Ejecutando {self.algoritmo}", CIAN)
        self.txt_dash_estado.value, self.txt_dash_estado.color = "● Animación en curso", CIAN

    def _mostrar_resultado(self, res, alg):
        if res["ruta"]:
            self._estado_res("done")
            self.txt_res_titulo.value, self.txt_res_titulo.color = "Cálculo Completado", VERDE
            self._linea("dist", "Distancia", f"{res['costo']:g} km", VERDE)
            self._linea("saltos", "Saltos", f"{len(res['ruta']) - 1}  ·  {len(res['ruta'])} estaciones")
            self.txt_res_ruta.spans = self._spans_ruta(res["ruta"])
        else:
            self._estado_res("nopath")
            self.txt_res_titulo.value, self.txt_res_titulo.color = "Sin ruta disponible", ROSA
            self._linea("dist", "Distancia", "— (no existe conexión)", ROSA)
            self._linea("saltos", "Saltos", "—")
        self._linea("tiempo", "Tiempo de ejecución", f"{res['tiempo_ms']:.3f} ms")
        self._linea("nodos", "Nodos Expandidos", str(res["explorados"]))
        info = res.get("heuristica")
        if alg == "A*" and info:
            if info.get("manual"):
                self._linea("heur", "Heurística", f"{info['nombre']} · h(origen) = {info['h_origen']} km", CIAN)
            else:
                self._linea("heur", "Heurística",
                            f"Euclidiana entera · r = {info['r']:.1f} u/km · h(origen) = {info['h_origen']} km", CIAN)
            if res["ruta"]:
                self.txt_res_fgh.value = (f"Destino {res['ruta'][-1]} cerrado con f = g + h = "
                                          f"{res['costo']:g} + {info.get('h_destino', 0)} km")
                self.txt_res_fgh.visible = True
        else:
            self._linea("heur", "Heurística", "Ninguna" if alg in ("BFS", "DFS") else "Ninguna (sólo g(n))")
        self.btn_calcular.content = f"Calcular ruta con {self.algoritmo}"
        self.btn_calcular.icon = ft.Icons.PLAY_ARROW_ROUNDED
        self.btn_calcular.style = self._btn_style(NARANJA, True, alto_extra=True)
        self.txt_dash_estado.value, self.txt_dash_estado.color = "● Sistema en línea", VERDE
        self._refrescar_info()

    @staticmethod
    def _spans_ruta(ruta):
        spans = []
        for i, n in enumerate(ruta):
            color = NARANJA if i == 0 else (ROSA if i == len(ruta) - 1 else VERDE)
            spans.append(ft.TextSpan(n, ft.TextStyle(color=color, weight=BOLD, size=11, font_family=MONO)))
            if i < len(ruta) - 1:
                spans.append(ft.TextSpan(" → ", ft.TextStyle(color=GRIS, size=11)))
        return spans

    def _aviso(self, mensaje):
        self.txt_aviso.value = mensaje
        self.page.update()


    def _cambiar_vista(self, k):
        self.vista = k
        self.cuerpo_inferior.content = self.vistas[k]
        self._refrescar_nav()
        self._refrescar_heuristica_si_visible()
        self.page.update()

    def _seleccionar_algoritmo(self, k):
        self._detener_animacion(limpiar=True)
        self.algoritmo = k
        self._refrescar_botones_alg()
        self._refrescar_analisis()
        self._mostrar_idle()
        self.renderizar()
        self.page.update()

    def _cambiar_velocidad(self, modo):
        self.velocidad_anim = modo
        self._refrescar_velocidad()
        self.page.update()

    def _cambiar_origen(self, e):
        self._fijar_extremo(e.control.value, "origen")

    def _cambiar_destino(self, e):
        self._fijar_extremo(e.control.value, "destino")

    def _tap_nodo(self, nombre, es_destino):
        self._fijar_extremo(nombre, "destino" if es_destino else "origen")

    def _fijar_extremo(self, nombre, cual):
        if not nombre or nombre not in self.grafo.nodos:
            return
        self._detener_animacion(limpiar=True)
        if cual == "origen":
            self.origen = nombre
        else:
            self.destino = nombre
        self._actualizar_dropdowns()
        self._refrescar_hud()
        self._refrescar_heuristica_si_visible()
        self._mostrar_idle()
        self.renderizar()
        self.page.update()

    def _intercambiar(self, e):
        if self.origen and self.destino:
            self._detener_animacion(limpiar=True)
            self.origen, self.destino = self.destino, self.origen
            self._actualizar_dropdowns()
            self._refrescar_hud()
            self._refrescar_heuristica_si_visible()
            self._mostrar_idle()
            self.renderizar()
            self.page.update()


    def _asignar_heuristica(self, e=None):
        nodo = self.dd_h_nodo.value
        txt = (self.tf_h_valor.value or "").strip()
        if not nodo or nodo not in self.grafo.nodos:
            self._aviso("Selecciona una estación para asignarle h(n)")
            return
        if not txt.isdigit():
            self._aviso("h(n) debe ser un número entero ≥ 0")
            return
        self.grafo.definir_heuristica(nodo, int(txt))
        nodos = list(self.grafo.nodos)
        self.dd_h_nodo.value = nodos[(nodos.index(nodo) + 1) % len(nodos)]   # siguiente estación
        self.tf_h_valor.value = ""
        self._sincronizar_heuristica()

    def _cambiar_modo_h(self, k):
        if self.grafo.modo_h == k:
            return
        self.grafo.modo_h = k
        self._sincronizar_heuristica()

    def _restablecer_heuristica(self, e=None):
        self.grafo.restaurar_heuristica()
        self._sincronizar_heuristica()

    def _sincronizar_heuristica(self):
        self._detener_animacion(limpiar=True)
        self.txt_aviso.value = ""
        self._refrescar_modo_h()
        self._refrescar_heuristica_si_visible()
        self._mostrar_idle()
        self.renderizar()
        self.page.update()

  
    def _zoom(self, factor):
        nz = max(0.5, min(4.0, self.zoom * factor))
        k = nz / self.zoom
        cx, cy = self.cw / 2, self.ch / 2
        self.pan_x = cx - (cx - self.pan_x) * k
        self.pan_y = cy - (cy - self.pan_y) * k
        self.zoom = nz
        self.renderizar()
        self.page.update()

    def _centrar_vista(self, e=None):
        self.zoom, self.pan_x, self.pan_y = 1.0, 0.0, 0.0
        self.renderizar()
        self.page.update()

    def _pan_fondo(self, e):
        if len(self.grafo.nodos) > UMBRAL_GRAFO_GRANDE:
            return  
        dx, dy = self._delta(e)
        self.pan_x += dx
        self.pan_y += dy
        self.renderizar()
        self.page.update()


    def _detener_animacion(self, limpiar=False):
        self._anim_generacion += 1
        self.animacion_activa = False
        self.res_en_curso = None
        if limpiar:
            self.visitados_anim, self.ruta_anim_aristas, self.caminos_previos_anim = set(), set(), set()
            self.arista_verificando = self.nodo_actual_anim = None
            self.ruta_resaltada = set()

    def _iniciar_animacion(self, res):
        pasos = res.get("pasos") or []
        if not pasos:
            self._aplicar_resultado_final(res)
            self.renderizar()
            self.page.update()
            return
        self._detener_animacion(limpiar=True)
        generacion = self._anim_generacion
        self.animacion_activa = True
        self.res_en_curso = res
        if hasattr(self.page, "run_task"):
            self.page.run_task(self._animar_pasos_async, generacion, res)
        else:
            threading.Thread(target=self._hilo_animacion_sync, args=(generacion, res), daemon=True).start()

    @staticmethod
    def _arista_key(u, v):
        return (u, v) if u <= v else (v, u)

    def _actualizar_camino_activo(self, ruta):
        nueva = {self._arista_key(u, v) for u, v in zip(ruta, ruta[1:])}
        for arista in self.ruta_anim_aristas:
            if arista not in nueva:
                self.caminos_previos_anim.add(arista)
        for arista in nueva:
            self.caminos_previos_anim.discard(arista)
        self.ruta_anim_aristas = nueva

    def _procesar_paso(self, ev, nodo_en_curso):
        if ev["tipo"] == "verificando":
            self.arista_verificando = (ev["desde"], ev["hacia"])
            self.nodo_actual_anim = ev["desde"]
            if ev.get("ruta_actual"):
                self._actualizar_camino_activo(ev["ruta_actual"])
            return nodo_en_curso
        if nodo_en_curso is not None and nodo_en_curso != ev["actual"]:
            self.visitados_anim.add(nodo_en_curso)
        self.arista_verificando = None
        self.nodo_actual_anim = ev["actual"]
        self._actualizar_camino_activo(ev.get("ruta_actual") or [])
        return ev["actual"]

    def _calcular_espera(self, n, ev):
        if n <= 90:
            base = 0.30 if ev["tipo"] == "visitado" else 0.18
        else:
            espera = max(0.008, min(0.07, 6.0 / n))
            base = espera * 0.7 if ev["tipo"] == "verificando" else espera
        return base * {"rapido": 1.0, "normal": 2.2, "lento": 4.2}.get(self.velocidad_anim, 1.0)

    def _paso_animacion(self, generacion, res, eventos, i, ev, nodo_en_curso, grande):
        n = len(eventos)
        nodo_en_curso = self._procesar_paso(ev, nodo_en_curso)
        if ev["tipo"] == "visitado":
            if "h" in ev:   
                self.txt_res_fgh.value = (f"Expandiendo {ev['actual']}:  g = {ev['g']:g}  ·  "
                                          f"h = {ev['h']}  ·  f = {ev['f']:g} km")
            else:
                self.txt_res_fgh.value = (f"Expandiendo {ev['actual']}:  g = {ev['costo']:g} km  ·  "
                                          f"{max(0, len(ev.get('ruta_actual') or []) - 1)} saltos")
        else:
            self.txt_res_fgh.value = f"Verificando arista {ev['desde']} → {ev['hacia']}"
        if not grande or i == n or i % 12 == 0:
            self._mostrar_ejecutando(res, i, n)
            self.renderizar()
            self.page.update()
        return nodo_en_curso

    def _terminar_animacion(self, generacion, res, nodo_en_curso):
        if generacion != self._anim_generacion:
            return
        if nodo_en_curso is not None:
            self.visitados_anim.add(nodo_en_curso)
        self._aplicar_resultado_final(res)
        self.renderizar()
        self.page.update()

    async def _animar_pasos_async(self, generacion, res):
        eventos = res.get("pasos") or []
        grande = len(self.grafo.nodos) > UMBRAL_GRAFO_GRANDE
        nodo_en_curso = None
        try:
            for i, ev in enumerate(eventos, start=1):
                if generacion != self._anim_generacion:
                    return
                nodo_en_curso = self._paso_animacion(generacion, res, eventos, i, ev, nodo_en_curso, grande)
                await asyncio.sleep(self._calcular_espera(len(eventos), ev))
            self._terminar_animacion(generacion, res, nodo_en_curso)
        except Exception:
            self.animacion_activa = False

    def _hilo_animacion_sync(self, generacion, res):
        eventos = res.get("pasos") or []
        grande = len(self.grafo.nodos) > UMBRAL_GRAFO_GRANDE
        nodo_en_curso = None
        try:
            for i, ev in enumerate(eventos, start=1):
                if generacion != self._anim_generacion:
                    return
                nodo_en_curso = self._paso_animacion(generacion, res, eventos, i, ev, nodo_en_curso, grande)
                time.sleep(self._calcular_espera(len(eventos), ev))
            self._terminar_animacion(generacion, res, nodo_en_curso)
        except Exception:
            self.animacion_activa = False

    def _aplicar_resultado_final(self, res):
        self.animacion_activa = False
        self.res_en_curso = None
        self.visitados_anim = set(res.get("orden_exploracion") or [])
        self.arista_verificando = self.nodo_actual_anim = None
        if res["ruta"]:
            self.ruta_anim_aristas = {self._arista_key(u, v) for u, v in zip(res["ruta"], res["ruta"][1:])}
            self.ruta_resaltada = set(self.ruta_anim_aristas)
            self.caminos_previos_anim.difference_update(self.ruta_resaltada)
        else:
            self.ruta_anim_aristas, self.ruta_resaltada = set(), set()
        alg, o, d, red = (self.ctx_res or (self.algoritmo, self.origen, self.destino, self.grafo_clave))[:4]
        self._mostrar_resultado(res, alg)
        if not res.get("_registrado"):
            res["_registrado"] = True
            self.historial.append({"id": len(self.historial) + 1, "algoritmo": alg, "origen": o, "destino": d,
                                   "costo": res["costo"], "saltos": len(res["ruta"]) - 1 if res["ruta"] else 0,
                                   "explorados": res["explorados"], "tiempo_ms": res["tiempo_ms"],
                                   "ok": bool(res["ruta"]), "red": red,
                                   "heuristica": (res.get("heuristica") or {}).get("nombre")})
            self._refrescar_historial()
            self._refrescar_estadisticas()
            self._refrescar_reportes()
            self._refrescar_heuristica_si_visible()

 
    def _calcular_o_saltar(self, e):
        if self.animacion_activa and self.res_en_curso is not None:
            res = self.res_en_curso
            self._detener_animacion(limpiar=False)
            self._aplicar_resultado_final(res)
            self.renderizar()
            self.page.update()
            return
        self._calcular()

    def _calcular(self):
        self.txt_aviso.value = ""
        if not self.origen or not self.destino:
            self._aviso("Agrega estaciones y selecciona origen y destino")
            return
        self._detener_animacion(limpiar=True)
        fn = {"BFS": self.grafo.bfs, "DFS": self.grafo.dfs, "Dijkstra": self.grafo.dijkstra, "A*": self.grafo.astar}[self.algoritmo]
        res = fn(self.origen, self.destino, registrar_pasos=True)
        if res.get("heuristica") is not None:
            res["heuristica"]["h_destino"] = self.grafo.heuristica(self.destino, self.destino, res["heuristica"]["r"])
        self.ultimo_res = res
        self.ctx_res = (self.algoritmo, self.origen, self.destino, self.grafo_clave)
        if res.get("pasos"):
            self._mostrar_ejecutando(res, 0, len(res["pasos"]))
            self.page.update()
            self._iniciar_animacion(res)
        else:
            self._aplicar_resultado_final(res)
            self.renderizar()
            self.page.update()


    def _cambiar_grafo(self, e):
        self._cargar_grafo(e.control.value)

    def _recargar_grafo(self, e):
        self._cargar_grafo(self.dd_grafo.value or self.grafo_clave)

    def _cargar_grafo(self, clave):
        if clave not in CATALOGO_GRAFOS:
            return
        self._detener_animacion(limpiar=True)
        t0 = time.perf_counter()
        self.grafo = CATALOGO_GRAFOS[clave][1]()
        self.gen_ms = (time.perf_counter() - t0) * 1000.0
        self.grafo_clave, self.dd_grafo.value = clave, clave
        nodos = list(self.grafo.nodos)
        cfg = RedesPredefinidas.LISTAS_ADYACENCIA.get(clave, {})
        if cfg.get("origen") in self.grafo.nodos and cfg.get("destino") in self.grafo.nodos:
            self.origen, self.destino = cfg["origen"], cfg["destino"]
        elif nodos:
            self.origen, self.destino = nodos[0], nodos[-1]
        else:
            self.origen = self.destino = None
        self.zoom, self.pan_x, self.pan_y = 1.0, 0.0, 0.0
        self.ultimo_res = self.ctx_res = None
        self.txt_aviso.value = ""
        self._sincronizar_grafo()

    def _sincronizar_grafo(self, editado=False):
        self._detener_animacion(limpiar=True)
        self._actualizar_dropdowns()
        self._refrescar_modo_h()
        self._refrescar_analisis()
        self._refrescar_info()
        self._refrescar_hud()
        self._refrescar_adyacencia()
        self._refrescar_reportes()
        self._refrescar_estadisticas()
        self._refrescar_heuristica_si_visible()
        self._mostrar_idle()
        if editado:
            self.txt_info_grafo.value += " · topología editada"
        self.ctrl_nodos = {}
        self.renderizar()
        self.page.update()

    def _actualizar_dropdowns(self):
        nodos = list(self.grafo.nodos)
        editable = 0 < len(nodos) <= MAX_OPCIONES_DROPDOWN
        editores = (self.dd_u, self.dd_v, self.dd_del_nodo, self.dd_del_arista, self.dd_h_nodo)
        if not nodos:
            self.origen = self.destino = None
            for dd in (self.dd_origen, self.dd_destino) + editores:
                dd.options, dd.value = [], None
            for dd in editores:
                dd.disabled = True
            return
        if self.origen not in self.grafo.nodos:
            self.origen = nodos[0]
        if self.destino not in self.grafo.nodos:
            self.destino = nodos[-1]
        if len(nodos) <= MAX_OPCIONES_DROPDOWN:
            visibles = nodos
        else:
            visibles = []
            for n in (nodos[0], self.origen, self.destino, nodos[-1]):
                if n not in visibles:
                    visibles.append(n)
        opciones = lambda lista: [ft.DropdownOption(key=n, text=n) for n in lista]
        self.dd_origen.options, self.dd_destino.options = opciones(visibles), opciones(visibles)
        self.dd_origen.value, self.dd_destino.value = self.origen, self.destino
        
        lista_ed = nodos if editable else []
        mantener = lambda dd, por_defecto: dd.value if dd.value in lista_ed else por_defecto
        for dd in (self.dd_u, self.dd_v, self.dd_del_nodo, self.dd_h_nodo):
            dd.options = opciones(lista_ed)
        self.dd_u.value = mantener(self.dd_u, lista_ed[0] if lista_ed else None)
        self.dd_v.value = mantener(self.dd_v, lista_ed[1] if len(lista_ed) > 1 else (lista_ed[0] if lista_ed else None))
        self.dd_del_nodo.value = mantener(self.dd_del_nodo, lista_ed[0] if lista_ed else None)
        self.dd_h_nodo.value = mantener(self.dd_h_nodo, lista_ed[0] if lista_ed else None)
        aristas = [(u, v) for u in lista_ed for (v, _) in self.grafo.adyacencia[u] if u < v]
        claves = [f"{u}|{v}" for (u, v) in aristas]
        self.dd_del_arista.options = [ft.DropdownOption(key=k, text=f"{u} — {v}") for k, (u, v) in zip(claves, aristas)]
        self.dd_del_arista.value = self.dd_del_arista.value if self.dd_del_arista.value in claves else (claves[0] if claves else None)
        for dd in editores:
            dd.disabled = not editable
        if not editable:
            self.txt_h_estado.value = f"Edición manual desactivada en grafos grandes (> {MAX_OPCIONES_DROPDOWN} nodos)"

    def _insertar_nodo(self, nombre):
        if not self.grafo.agregar_nodo(nombre, random.randint(60, ANCHO_LOGICO - 60), random.randint(60, ALTO_LOGICO - 60)):
            return False
        if len(self.grafo.nodos) == 1:
            self.origen = nombre
        elif len(self.grafo.nodos) == 2:
            self.destino = nombre
        self._sincronizar_grafo(editado=True)
        return True

    def _agregar_lugar(self, e):
        nombre = " ".join((self.tf_lugar.value or "").strip().replace("|", " ").split())[:24]
        if not nombre:
            self._agregar_nodo(e)
            return
        if nombre in self.grafo.nodos:
            self._aviso(f"Ya existe una estación llamada «{nombre}»")
            return
        if self._insertar_nodo(nombre):
            self.tf_lugar.value = ""
            self.page.update()

    def _agregar_nodo(self, e):
        self._insertar_nodo(self.grafo.siguiente_nombre())

    def _agregar_arista(self, e):
        if self.grafo.n_vertices() > MAX_OPCIONES_DROPDOWN:
            self._aviso("La edición manual está desactivada en grafos grandes.")
            return
        if len(self.grafo.nodos) < 2:
            self._aviso("Primero agrega al menos 2 estaciones")
            return
        u, v = self.dd_u.value, self.dd_v.value
        try:
            p = float(str(self.tf_peso.value or "").replace(",", "."))
        except ValueError:
            self._aviso("La distancia debe ser un número mayor que 0")
            return
        if not (p > 0):
            self._aviso("La distancia debe ser un número mayor que 0")
            return
        if not u or not v or u == v:
            self._aviso("Selecciona dos estaciones distintas")
            return
        if self.grafo.tiene_arista(u, v):
            self._aviso(f"La conexión {u} — {v} ya existe")
            return
        self.grafo.agregar_arista(u, v, p)
        self._sincronizar_grafo(editado=True)

    def _eliminar_nodo(self, e):
        n = self.dd_del_nodo.value
        if n and self.grafo.eliminar_nodo(n):
            self._sincronizar_grafo(editado=True)

    def _eliminar_arista(self, e):
        val = self.dd_del_arista.value
        if not val or "|" not in val:
            return
        u, v = val.split("|", 1)
        if self.grafo.eliminar_arista(u, v):
            self._sincronizar_grafo(editado=True)


    def _escala(self):
        return self.cw / ANCHO_LOGICO * self.zoom, self.ch / ALTO_LOGICO * self.zoom

    def _radio(self):
        sx, sy = self._escala()
        return max(13.0, min(28.0, 22.0 * min(sx, sy)))

    def _px(self, x, y):
        sx, sy = self._escala()
        return x * sx + self.pan_x, y * sy + self.pan_y

    def renderizar(self):
        g = self.grafo
        grande = len(g.nodos) > UMBRAL_GRAFO_GRANDE
        shapes = []
        sx, sy = self._escala()
        # 1. Retícula CAD sobre el área visible
        lx0 = int(math.floor(-self.pan_x / sx / 60)) * 60
        lx1 = int(math.ceil((self.cw - self.pan_x) / sx / 60)) * 60
        for lx in range(lx0, lx1 + 1, 60):
            x = lx * sx + self.pan_x
            shapes.append(_Line(x, 0, x, self.ch, paint=ft.Paint(
                stroke_width=1, color=C_GRID_MAYOR if (lx // 60) % 2 == 0 else C_GRID_MENOR)))
        ly0 = int(math.floor(-self.pan_y / sy / 60)) * 60
        ly1 = int(math.ceil((self.ch - self.pan_y) / sy / 60)) * 60
        for ly in range(ly0, ly1 + 1, 60):
            y = ly * sy + self.pan_y
            shapes.append(_Line(0, y, self.cw, y, paint=ft.Paint(
                stroke_width=1, color=C_GRID_MAYOR if (ly // 60) % 2 == 0 else C_GRID_MENOR)))
        # 2. Aristas: las únicas líneas entre nodos son las conexiones (rutas) del grafo
        ver = self.arista_verificando
        for u in g.nodos:
            x1, y1 = self._px(*g.nodos[u])
            for (v, p) in g.adyacencia[u]:
                if u > v:
                    continue
                x2, y2 = self._px(*g.nodos[v])
                k = self._arista_key(u, v)
                en_ver = ver is not None and ((u, v) == ver or (v, u) == ver)
                en_fin = k in self.ruta_resaltada
                en_act = self.animacion_activa and k in self.ruta_anim_aristas and not en_fin
                en_prev = k in self.caminos_previos_anim and not en_fin and not en_act
                if grande:
                    if en_ver:
                        color, ancho = C_VER_CORE, 3.0
                    elif en_fin:
                        color, ancho = VERDE, 4.0
                    elif en_act:
                        color, ancho = CIAN, 4.0
                    elif en_prev:
                        color, ancho = VIOLETA, 3.0
                    else:
                        color, ancho = C_ARISTA_GRANDE, 1.0
                    shapes.append(_Line(x1, y1, x2, y2, paint=ft.Paint(stroke_width=ancho, color=color)))
                    continue
                if en_ver:
                    glow, core, bg, bd, fg = C_VER_GLOW, C_VER_CORE, C_VER_GLOW, C_VER_CORE, C_VER_CORE
                    anchos = (8, 3)
                elif en_fin:
                    glow, core, bg, bd, fg = VERDE_GLOW, VERDE, VERDE_GLOW, VERDE, C_TXT_FIN
                    anchos = (11, 4.5)
                elif en_act:
                    glow, core, bg, bd, fg = CIAN_GLOW, CIAN, CIAN_GLOW, CIAN, C_TXT_ACT
                    anchos = (11, 4.5)
                elif en_prev:
                    glow, core, bg, bd, fg = VIOLETA_GLOW, VIOLETA, VIOLETA_GLOW, VIOLETA, C_TXT_PREV
                    anchos = (9, 3.5)
                else:
                    glow, core, bg, bd, fg = None, C_ARISTA, C_BADGE_BG, C_BADGE_BORDE, C_BADGE_TXT
                    anchos = (0, 2.2)
                if glow:
                    shapes.append(_Line(x1, y1, x2, y2, paint=ft.Paint(stroke_width=anchos[0], color=glow)))
                shapes.append(_Line(x1, y1, x2, y2, paint=ft.Paint(stroke_width=anchos[1], color=core)))
               
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                txt = f"{p:g} km"
                bw, bh = max(24, len(txt) * 6.4 + 12), 17
                shapes.append(_Rect(mx - bw / 2, my - bh / 2, bw, bh, border_radius=5,
                                    paint=ft.Paint(color=bg, style=ft.PaintingStyle.FILL)))
                shapes.append(_Rect(mx - bw / 2, my - bh / 2, bw, bh, border_radius=5,
                                    paint=ft.Paint(color=bd, stroke_width=1, style=ft.PaintingStyle.STROKE)))
                shapes.append(_Text(mx - len(txt) * 3.1, my - 6.5, txt,
                                    ft.TextStyle(size=10, weight=BOLD, font_family=MONO, color=fg)))

        if grande:
            for nombre, (lx, ly) in g.nodos.items():
                px, py = lx * sx + self.pan_x, ly * sy + self.pan_y
                es_actual = nombre == self.nodo_actual_anim
                visitado = nombre in self.visitados_anim
                es_o, es_d = nombre == self.origen, nombre == self.destino
                if es_actual:
                    shapes.append(_Circle(px, py, 10, paint=ft.Paint(color=C_VER_CORE, stroke_width=2, style=ft.PaintingStyle.STROKE)))
                if es_o:
                    color, radio = NARANJA, 9
                elif es_d:
                    color, radio = ROSA, 9
                elif visitado:
                    color, radio = AMARILLO, 6.0
                else:
                    color, radio = C_PUNTO_GRANDE, 3.5
                shapes.append(_Circle(px, py, radio, paint=ft.Paint(color=color, style=ft.PaintingStyle.FILL)))
                if es_o or es_d or es_actual:
                    shapes.append(_Text(px + 11, py - 10, str(nombre), ft.TextStyle(size=11, color=TEXTO, weight=BOLD)))
            self.canvas.shapes = shapes
            self.ctrl_nodos, self.overlay.controls = {}, []
            return
      
        r = self._radio()
        for nombre, (lx, ly) in g.nodos.items():
            px, py = lx * sx + self.pan_x, ly * sy + self.pan_y
            if nombre == self.nodo_actual_anim:
                shapes.append(_Circle(px, py, r + 9, paint=ft.Paint(color=C_VER_CORE, stroke_width=2.5, style=ft.PaintingStyle.STROKE)))
                shapes.append(_Circle(px, py, r + 5, paint=ft.Paint(color=C_HALO_ACTUAL, style=ft.PaintingStyle.FILL)))
            elif nombre == self.origen:
                shapes.append(_Circle(px, py, r + 6, paint=ft.Paint(color=NARANJA_HALO, style=ft.PaintingStyle.FILL)))
            elif nombre == self.destino:
                shapes.append(_Circle(px, py, r + 6, paint=ft.Paint(color=ROSA_HALO, style=ft.PaintingStyle.FILL)))
   
        if self.algoritmo == "A*" and self.destino in g.nodos:
            r_h = g._escala_heuristica()
            for nombre, (lx, ly) in g.nodos.items():
                px, py = lx * sx + self.pan_x, ly * sy + self.pan_y
                txt = f"h={g.heuristica(nombre, self.destino, r_h)}"
                bw, bh, by = len(txt) * 6.2 + 10, 14, py + r + 8
                shapes.append(_Rect(px - bw / 2, by, bw, bh, border_radius=4,
                                    paint=ft.Paint(color=CIAN_GLOW, style=ft.PaintingStyle.FILL)))
                shapes.append(_Rect(px - bw / 2, by, bw, bh, border_radius=4,
                                    paint=ft.Paint(color=_alpha(CIAN, "99"), stroke_width=1, style=ft.PaintingStyle.STROKE)))
                shapes.append(_Text(px - len(txt) * 3.0, by + 1, txt,
                                    ft.TextStyle(size=9.5, weight=BOLD, font_family=MONO, color=C_H_TXT)))
        self.canvas.shapes = shapes
      
        if set(self.ctrl_nodos) != set(g.nodos):
            self.ctrl_nodos, controles = {}, []
            for nombre in g.nodos:
                cont = self._crear_nodo(nombre, r)
                self.ctrl_nodos[nombre] = cont
                controles.append(cont)
            self.overlay.controls = controles
        for nombre, cont in self.ctrl_nodos.items():
            es_actual = nombre == self.nodo_actual_anim
            visitado = nombre in self.visitados_anim
            es_o, es_d = nombre == self.origen, nombre == self.destino
            nodo = cont.content.content
            if visitado:
                nodo.bgcolor = AMARILLO
                nodo.border = ft.Border.all(3, NARANJA) if es_o else (ft.Border.all(3, ROSA) if es_d else ft.Border.all(2.5, AMARILLO_BORDE))
                nodo.content.color = OSCURO
            elif es_actual:
                nodo.bgcolor, nodo.border, nodo.content.color = CIAN, ft.Border.all(3, BLANCO), OSCURO
            elif es_o:
                nodo.bgcolor, nodo.border, nodo.content.color = NARANJA, ft.Border.all(2.5, NARANJA_CLARO), BLANCO
            elif es_d:
                nodo.bgcolor, nodo.border, nodo.content.color = ROSA, ft.Border.all(2.5, ROSA_CLARO), BLANCO
            else:
                nodo.bgcolor, nodo.border, nodo.content.color = C_NODO, ft.Border.all(2, C_NODO_BORDE), C_NODO_TXT
            nodo.height, nodo.border_radius = r * 2, r
            px, py = self._px(*g.nodos[nombre])
            cont.left, cont.top = px - (nodo.width or r * 2) / 2, py - r

    def _crear_nodo(self, nombre, r):
        ancho = max(r * 2, min(124, 22 + len(str(nombre)) * 8))
        nodo = ft.Container(
            content=ft.Text(str(nombre), weight=BOLD, font_family=MONO,
                            size=12 if len(str(nombre)) <= 3 else (10 if len(str(nombre)) <= 8 else 9)),
            width=ancho, height=r * 2, border_radius=r, alignment=ft.Alignment.CENTER,
            shadow=ft.BoxShadow(blur_radius=8, spread_radius=1, color="#66000000"))
        return ft.Container(ft.GestureDetector(
            content=nodo,
            on_pan_update=lambda e, n=nombre: self._arrastrar(n, e),
            on_tap=lambda e, n=nombre: self._tap_nodo(n, False),
            on_secondary_tap=lambda e, n=nombre: self._tap_nodo(n, True),
            on_double_tap=lambda e, n=nombre: self._tap_nodo(n, True)))

    @staticmethod
    def _delta(e):
        dx, dy = getattr(e, "delta_x", None), getattr(e, "delta_y", None)
        if dx is None or dy is None:
            d = getattr(e, "local_delta", None) or getattr(e, "global_delta", None)
            dx, dy = (d.x, d.y) if d is not None else (0, 0)
        return dx or 0, dy or 0

    def _arrastrar(self, nombre, e):
        dx, dy = self._delta(e)
        sx, sy = self._escala()
        x, y = self.grafo.nodos[nombre]
        self.grafo.nodos[nombre] = (min(max(x + dx / sx, 10), ANCHO_LOGICO - 10),
                                    min(max(y + dy / sy, 10), ALTO_LOGICO - 10))
        self._refrescar_heuristica_si_visible() 
        self.renderizar()
        self.page.update()


def main(page: ft.Page):
    GraphADAApp(page)


if __name__ == "__main__":
    ft.run(main)
