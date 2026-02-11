# main.py
def main():
    print("🎭 SIMULATEUR D'ARNAQUE INTERACTIF")
    print("===================================")
    
    simulator = ScamSimulator()
    
    # Choix du scénario
    print("Scénarios disponibles:")
    for i, script in enumerate(Config.SCAM_SCRIPTS, 1):
        print(f"  {i}. {script.replace('_', ' ').title()}")
    
    choice = input("\nChoisissez un scénario (1-4): ")
    script_type = Config.SCAM_SCRIPTS[int(choice)-1]
    
    current_objective = simulator.initialize_scenario(script_type)
    
    # Boucle principale
    try:
        while simulator.simulation_active:
            scammer_input = input("\n🔥 Message de l'arnaqueur: ")
            
            if scammer_input.lower() in ['quit', 'exit', 'stop']:
                break
                
            current_objective = simulator.run_turn(scammer_input, current_objective)
            
            # Condition d'arrêt (si Jeanne résiste complètement)
            if simulator.turn_counter > 20:
                print("\n🏆 JEANNE A RÉSISTÉ! L'arnaqueur abandonne...")
                break
                
    except KeyboardInterrupt:
        print("\n\n🛑 Simulation interrompue")
    
    # Rapport final
    print(f"\n📈 RAPPORT FINAL:")
    print(f"Tours joués: {simulator.turn_counter}")
    print(f"Script complété: {simulator.director.script_stage+1}/{len(simulator.director.scripts[script_type])}")
    print("🎭 Merci d'avoir testé le simulateur!")

if __name__ == "__main__":
    main()
