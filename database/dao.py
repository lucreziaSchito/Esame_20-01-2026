from database.DB_connect import DBConnect
from model.artist import Artist
from model.album import Album
from model.track import Track


class DAO:

    @staticmethod
    def get_all_artists():

        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT a.id, a.name, COUNT(*) AS count
                FROM artist a, album b
                WHERE a.id = b.artist_id 
                GROUP BY a.id, a.name
                """
        cursor.execute(query)
        for row in cursor:
            artist = Artist(id=row['id'], name=row['name'], counter=row['count'])
            result.append(artist)
        cursor.close()
        conn.close()
        return result


    @staticmethod
    def get_all_archi():

        conn = DBConnect.get_connection()
        result = {}
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT distinct(a.id), t.genre_id
                FROM artist a, album b, track t
                WHERE a.id = b.artist_id AND t.album_id = b.id
                """
        cursor.execute(query)
        for row in cursor:
            if row["id"] not in result:
                result[row["id"]] = [row["genre_id"]]
            else :
                result[row["id"]].append(row["genre_id"])

        cursor.close()
        conn.close()
        return result

    '''
        @staticmethod
        def get_all_albums(dizionario_artisti):

            conn = DBConnect.get_connection()
            result = []
            cursor = conn.cursor(dictionary=True)
            query = """
                        SELECT *
                        FROM album
                        """
            cursor.execute(query)
            for row in cursor:
                artist = dizionario_artisti[row["artist_id"]]
                album = Album(row['id'], row['title'], artist)
                result.append(album)
            cursor.close()
            conn.close()
            return result



        @staticmethod
        def get_all_tracks(dizionario_album):

            conn = DBConnect.get_connection()
            result = []
            cursor = conn.cursor(dictionary=True)
            query = """
                            SELECT id, name, album_id, genre_id
                            FROM track
                            """
            cursor.execute(query)
            for row in cursor:
                album = dizionario_album[row["album_id"]]
                track = Track(row['id'], row['name'], album, row['genre_id'])
                result.append(track)
            cursor.close()
            conn.close()
            return result
    '''
