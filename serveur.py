import socket
import random

def serveur():
    # Configuration du serveur
    host = 'localhost'
    port = 5500
    
    # Création du socket serveur
    serveur_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    serveur_socket.bind((host, port))
    serveur_socket.listen(1)
    
    print(f"Serveur en attente de connexion sur {host}:{port}")
    
    # Acceptation de la connexion client
    client_socket, adresse = serveur_socket.accept()
    print(f"Connexion établie avec {adresse}")
    
    # a- Choisir un nombre aléatoire R entre 0 et 100
    R = random.randint(0, 100)
    print(f"Nombre à deviner: {R}")
    
    # b- Envoie du message initial au client
    message_initial = "Choisis un nombre aléatoire compris entre 0 et 100"
    client_socket.send(message_initial.encode())
    
    while True:
        try:
            # e- Réception du nombre du client
            data = client_socket.recv(1024).decode()
            
            if not data:
                break
                
            # Conversion en entier avec gestion d'erreur
            try:
                S = int(data)
            except ValueError:
                client_socket.send("Erreur: Veuillez envoyer un nombre entier".encode())
                continue
            
            # Vérification que le nombre est entre 0 et 100
            if S < 0 or S > 100:
                client_socket.send("Erreur: Le nombre doit être entre 0 et 100".encode())
                continue
            
            print(f"Client a proposé: {S}")
            
            # f- Comparaison avec R
            if S > R:
                response = "Grand"
            elif S < R:
                response = "Petit"
            else:
                response = "Bravo"
                client_socket.send(response.encode())
                print("Le client a trouvé le nombre!")
                break
            
            # Envoi de la réponse
            client_socket.send(response.encode())
            
        except Exception as e:
            print(f"Erreur: {e}")
            break
    
    # Fermeture des connexions
    client_socket.close()
    serveur_socket.close()
    print("Connexion fermée")

if __name__ == "__main__":
    serveur()