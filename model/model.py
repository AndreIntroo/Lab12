import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        self.G = nx.Graph()
        self._miglior_percorso = []
        self._miglior_costo = float("inf")

        # TODO

    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        # TODO
        self.G.clear()
        magazzini = DAO.get_magazzini()
        dizionario_id = {}
        for m in magazzini:
            dizionario_id[m.id] = m
        rotte = DAO.get_rotte_prima_di_anno(year)
        fattore_strada={"autostrada": 1.0, "statale": 1.5, "sterrata": 2.0}
        for r in rotte:
            id1 = dizionario_id.get(r["id_magazzino1"])
            id2 = dizionario_id.get(r["id_magazzino2"])
            if id1 is not None and id2 is not None:
                fattore = fattore_strada.get(r["tipo_strada"])
                peso = float(r["distanza"]) * fattore
                self.G.add_edge(id1, id2, weight=peso )



    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # TODO
        if self.G.number_of_edges() ==0:
            return None
        peso_max = float("-inf")
        peso_min = float("+inf")
        for id1, id2, data in self.G.edges(data=True):
            peso_ora = data["weight"]
            if peso_ora >peso_max:
                peso_max = peso_ora
            if peso_ora < peso_min:
                peso_min = peso_ora
        return peso_min, peso_max





    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        # TODO
        numero_archi_peso_minore = 0
        numero_archi_peso_maggiore = 0
        for id1, id2, data in self.G.edges(data=True):
            peso = data["weight"]
            if peso> soglia:
                numero_archi_peso_maggiore +=1
            else:
                numero_archi_peso_minore +=1

        return numero_archi_peso_minore, numero_archi_peso_maggiore

    """Implementare la parte di ricerca del cammino minimo"""
    # TODO

    def ricerca_cammino_minimo_documentazione_nx(self, soglia: float):
        G_filtrato_peso = nx.Graph()
        for id1, id2, data in self.G.edges(data=True):
            if data["weight"]> soglia:
                G_filtrato_peso.add_edge(id1, id2, weight=data["weight"])
            if G_filtrato_peso.number_of_edges()< 2:
                return None
            miglior_percorso = []
            miglior_costo = float("inf")

            percorsi = nx.shortest_path(G_filtrato_peso, weight = "weight")

            for sorgente, arrivi in percorsi:
                for destinazione, path in arrivi.items():
                    if len(path) > 2:
                        costo = nx.path_weight(G_filtrato_peso, path, weight = "weight")
                        if costo< miglior_costo:
                            miglior_costo = costo
                            miglior_percorso = path
            return miglior_percorso
        return None

    def ricerca_cammino_minimo_ricorsione(self, soglia:float):
        self._miglior_percorso = []
        self._miglior_costo = float("inf")

        for nodo_partenza in self.G.nodes():
            self._ricorsione(parziale = [nodo_partenza], costo_corrente=0.0, soglia = soglia)

        return self._miglior_percorso

    def _ricorsione(self, parziale:list, costo_corrente:float, soglia:float):
        if len(parziale)>=3 and costo_corrente <self._miglior_costo:
            self._miglior_percorso  = list(parziale)
            self._miglior_costo = costo_corrente

        ultimo_nodo = parziale[-1]
        vicini_validi = []
        for vicino in self.G.neighbors(ultimo_nodo):
            if vicino not in parziale and self.G[ultimo_nodo][vicino]["weight"] > soglia:
                vicini_validi.append(vicino)
        if costo_corrente>= self._miglior_costo or len(vicini_validi)==0 or len(parziale)==self.G.number_of_nodes():
            return
        for vicino in vicini_validi:
            peso_arco = self.G[ultimo_nodo][vicino]["weight"]
            parziale.append(vicino)
            self._ricorsione(parziale, costo_corrente+ peso_arco, soglia)
            parziale.pop()


    def cammino_minimo(self, soglia):
        a = self.ricerca_cammino_minimo_documentazione_nx(soglia)
        b = self.ricerca_cammino_minimo_ricorsione(soglia)
        return a



