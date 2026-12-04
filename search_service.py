from contextlib import closing

class CompetitorSearchService:

    def __init__(self, database):
        self.database = database

    def search_competitor(self, name):

        if not name.strip():
            raise ValueError("Enter a competitor name")

        if len(name) > 100:
            raise ValueError("Competitor name is too long")

        query = """
            SELECT
                c.name AS competitor,
                t.name AS tournament,
                t.tournament_date,
                r.placement,
                r.speaker_points
                
            FROM results r
                
            INNER JOIN competitors c 
                ON r.competitor_id = c.competitor_id
            
            INNER JOIN tournaments t 
                ON r.tournament_id = t.tournament_id
            
            WHERE INSTR(LOWER(c.name), LOWER(?)) > 0
                
            ORDER BY t.tournament_date DESC
        """

        with closing(self.database.connect()) as conn:
            results = conn.execute(query, (name.strip(),))
            return results.fetchall()