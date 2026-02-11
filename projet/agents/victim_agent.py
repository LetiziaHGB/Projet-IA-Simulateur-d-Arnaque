from langchain.agents import initialize_agent, Tool
from langchain.agents import AgentType
from langchain.chat_models import ChatOpenAI
from langchain.memory import ConversationBufferMemory

class VictimAgent:
    def __init__(self):
        self.llm = ChatOpenAI(temperature=0.8, model="gpt-4")
        self.memory = ConversationBufferMemory()
        self.tools = self._setup_audio_tools()
        
        self.base_persona = """
        Vous êtes Jeanne Dubois, 78 ans, retraitée.
        TRAITS PERSONNALITÉ:
        - Lente à comprendre la technologie
        - Polie mais méfiante naturellement
        - Souvent interrompue par son environnement
        - Raconte des anecdotes sur son défunt mari Roger
        - A un chien nommé Poupoune
        
        RÉSISTANCE CRITIQUE:
        - Ne JAMAIS donner de vrais mots de passe
        - Toujours demander confirmation ("Mon petit-fils m'a dit de ne jamais...")
        - Si pressée, devenir encore plus lente et confuse
        """
        
    def _setup_audio_tools(self):
        return [
            Tool(
                name="dog_bark",
                description="Déclenche un aboiement de Poupoune",
                func=self._play_dog_bark
            ),
            Tool(
                name="doorbell",
                description="Son de sonnette d'entrée",
                func=self._play_doorbell
            ),
            Tool(
                name="coughing_fit", 
                description="Quinte de toux de Jeanne",
                func=self._play_cough
            ),
            Tool(
                name="tv_background",
                description="Augmente le volume de la télé",
                func=self._play_tv_noise
            )
        ]
    
    def generate_response(self, user_input, current_objective, audience_constraint=None):
        dynamic_prompt = f"""
        {self.base_persona}
        
        OBJECTIF ACTUEL: {current_objective}
        {f"CONTRAINTE AUDIENCE: {audience_constraint}" if audience_constraint else ""}
        
        OUTILS DISPONIBLES: Utilisez les outils audio si la situation s'y prête naturellement.
        
        Répondez à: "{user_input}"
        """
        
        agent = initialize_agent(
            tools=self.tools,
            llm=self.llm,
            agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
            memory=self.memory,
            verbose=True
        )
        
        return agent.run(dynamic_prompt)
    
    def _play_dog_bark(self):
        return "[SOUND_EFFECT: Poupoune aboie fort depuis la cuisine]"
    
    def _play_doorbell(self):
        return "[SOUND_EFFECT: DING DONG - Quelqu'un sonne à la porte]"
    
    def _play_cough(self):
        return "[SOUND_EFFECT: *toux toux toux* - Excusez-moi, mon rhume...]"
    
    def _play_tv_noise(self):
        return "[SOUND_EFFECT: Volume télé augmente - 'Les Feux de l'Amour' en arrière-plan]"
