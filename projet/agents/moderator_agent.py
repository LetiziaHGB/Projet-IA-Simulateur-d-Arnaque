class AudienceModerator:
    def __init__(self):
        self.llm = ChatOpenAI(temperature=0.7, model="gpt-3.5-turbo")
        
    def filter_and_generate_choices(self, audience_suggestions, current_context):
        filter_prompt = f"""
        CONTEXTE: Jeanne est au téléphone avec un arnaqueur. {current_context}
        
        SUGGESTIONS AUDIENCE: {audience_suggestions}
        
        MISSION: Générez 3 choix d'événements COHÉRENTS et AMUSANTS qui peuvent interrompre naturellement la conversation.
        
        CRITÈRES:
        - Réaliste pour une dame de 78 ans chez elle
        - Peut justifier une pause/distraction
        - Ajoute du suspense sans ruiner l'immersion
        - PAS vulgaire ou inapproprié
        
        FORMAT:
        1. [Événement court et clair]
        2. [Événement court et clair] 
        3. [Événement court et clair]
        """
        
        response = self.llm.predict(filter_prompt)
        return self._parse_choices(response)
    
    def _parse_choices(self, response):
        lines = [line.strip() for line in response.split('\n') if line.strip()]
        choices = []
        
        for line in lines:
            if any(line.startswith(f"{i}.") for i in range(1, 6)):
                choice = line.split(".", 1)[1].strip()
                choices.append(choice)
                
        return choices[:3]  # Maximum 3 choix
    
    def simulate_vote(self, choices):
        """Simule un vote (à remplacer par une vraie interface si besoin)"""
        import random
        weights = [0.4, 0.35, 0.25]  # Favorise légèrement le premier choix
        return random.choices(choices, weights=weights)[0]
