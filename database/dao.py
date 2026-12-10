from database.DB_connect import DBConnect
from model.Magazzino import Magazzino

class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    # TODO
    @staticmethod
    def get_magazzini():
        """
        funzione che restituisce una lista contentente tutti i magazzini
        """
        cnx = DBConnect.get_connection()
        magazzini = []
        if cnx is None:
            return None
        cursor = cnx.cursor(dictionary=True)
        query = "SELECT * FROM magazzino"
        cursor.execute(query)
        for row in cursor:
            m = Magazzino(**row)
            magazzini.append(m)
        cursor.close()
        cnx.close()
        return magazzini
    @staticmethod
    def get_rotte_prima_di_anno(anno):
        """funzione che restituisce tutte le rotte filtrate per l'anno selezionato dall utente
        """
        cnx = DBConnect.get_connection()
        if cnx is None:
            return None
        cursor = cnx.cursor(dictionary=True)
        query = """SELECT DISTINCT id_magazzino1, id_magazzino2, distanza, tipo_strada
        FROM rotta
        where anno<=%s
        """
        cursor.execute(query, (anno,))

        rotte_prima_di_anno = []
        for row in cursor:
            rotte_prima_di_anno.append(row)
        cursor.close()
        cnx.close()
        return rotte_prima_di_anno
