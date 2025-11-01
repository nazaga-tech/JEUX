import socket

def client():
    # Configuration du serveur
    host = 'localhost'
    port = 5500
    
    # Création du socket client
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        # Connection au serveur
        client_socket.connect((host, port))
        print("Connecté au serveur")
        
        # c- Réception du message initial
        message_initial = client_socket.recv(1024).decode()
        print(f"Serveur: {message_initial}")
        
        while True:
            # Saisie du nombre par l'utilisateur
            try:
                S = int(input("Votre nombre (0-100): "))
            except ValueError:
                print("Veuillez entrer un nombre valide")
                continue
            
            # d- Envoie du nombre au serveur
            client_socket.send(str(S).encode())
            
            # Réception de la réponse du serveur
            response = client_socket.recv(1024).decode()
            print(f"Serveur: {response}")
            
            # Si le nombre est trouvé, fin de la communication
            if response == "Bravo":
                print("Félicitations! Vous avez trouvé le nombre!")
                break
                
    except Exception as e:
        print(f"Erreur: {e}")
    finally:
        client_socket.close()
        print("Déconnecté du serveur")

if __name__ == "__main__":
    client()