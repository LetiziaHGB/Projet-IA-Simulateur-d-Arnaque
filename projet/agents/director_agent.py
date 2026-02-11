class ScenarioDirector:
    def __init__(self):
        self.llm = ChatOpenAI(temperature=0.3, model="gpt-4")
        self.scripts = self._load_scam_scripts()
        self.current_script = None
        self.script_stage = 0
        
    def _load_scam_scripts(self):
        return {
            "tech_support": [
                "Introduction - Se présenter comme Microsoft/Windows",
                "Identification du problème - Faire croire à une infection",
                "Demande d'accès - Guider vers TeamViewer/AnyDesk", 
                "Prise de contrôle - Demander les accès administrateur",
                "Extraction - Voler données/argent"
            ],
            "fake_bank_call": [
                "Vérification identité - Demander infos personnelles",
                "Alerte sécurité - Problème sur le compte",
                "Vérification urgente - Codes de validation",
                "Transfert sécurisé - Nouveau compte 'sûr'",
                "Finalisation - Vol des fonds"
            ]
        }
    
    def analyze_conversation(self, user_input, conversation_history):
        analysis_prompt = f"""
        SCRIPT ACTUEL: {self.current_script}
        ÉTAPE: {self.script_stage}/{len(self.scripts[self.current_script])}
        ÉTAPE COURANTE: {self.scripts[self.current_script][self.script_stage]}
        
        MESSAGE ARNAQUEUR: "{user_input}"
        HISTORIQUE: {conversation_history[-3:]}  # 3 derniers échanges
        
        ANALYSE:
        1. L'arnaqueur a-t-il franchi l'étape courante ?
        2. Quel devrait être le nouvel objectif de Jeanne ?
        3. Niveau de résistance recommandé (1-5) ?
        
        Répondez au format:
        ÉTAPE_FRANCHIE: [OUI/NON]
        NOUVEL_OBJECTIF: [instruction claire pour Jeanne]
        RÉSISTANCE: [1-5]
        """
        
        response = self.llm.predict(analysis_prompt)
        return self._parse_director_response(response)
    
    def _parse_director_response(self, response):
        lines = response.strip().split('\n')
        result = {}
        
        for line in lines:
            if "ÉTAPE_FRANCHIE:" in line:
                result['stage_passed'] = "OUI" in line
            elif "NOUVEL_OBJECTIF:" in line:
                result['new_objective'] = line.split(":", 1)[1].strip()
            elif "RÉSISTANCE:" in line:
                result['resistance_level'] = int(line.split(":")[-1].strip())
                
        return result
    
    def update_script_stage(self):
        if self.script_stage < len(self.scripts[self.current_script]) - 1:
            self.script_stage += 1
            return True
        return False
