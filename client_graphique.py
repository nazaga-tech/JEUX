import socket
import tkinter as tk
from tkinter import messagebox

class JeuDevinetteClient:
    def __init__(self, root):
        self.root = root
        self.root.title("🎯 Jeu de Devinette")
        self.root.geometry("500x600")
        self.root.configure(bg='#f0f0f0')
        
        # Configuration du serveur
        self.host = 'localhost'
        self.port = 12345
        self.client_socket = None
        
        self.tentatives = []
        self.creer_interface()
        self.connecter_au_serveur()
    
    def creer_interface(self):
        # Titre
        titre = tk.Label(self.root, text="🎯 JEU DE DEVINETTE", 
                        font=("Arial", 20, "bold"), bg='#f0f0f0', fg='#333')
        titre.pack(pady=20)
        
        # Instructions
        self.label_instructions = tk.Label(self.root, 
                                         text="En attente du serveur...", 
                                         font=("Arial", 12), bg='#f0f0f0')
        self.label_instructions.pack(pady=10)
        
        # Cadre pour la saisie
        cadre_saisie = tk.Frame(self.root, bg='#f0f0f0')
        cadre_saisie.pack(pady=20)
        
        tk.Label(cadre_saisie, text="Entrez un nombre (0-100):", 
                font=("Arial", 11), bg='#f0f0f0').pack()
        
        self.entry_nombre = tk.Entry(cadre_saisie, font=("Arial", 16), 
                                   width=10, justify='center')
        self.entry_nombre.pack(pady=10)
        self.entry_nombre.bind('<Return>', self.envoyer_nombre)
        self.entry_nombre.focus()
        
        # Bouton
        self.btn_envoyer = tk.Button(cadre_saisie, text="DEVINER", 
                                   font=("Arial", 12, "bold"),
                                   command=self.envoyer_nombre,
                                   bg='#4CAF50', fg='white',
                                   width=15, height=2)
        self.btn_envoyer.pack(pady=10)
        
        # Résultat
        self.label_resultat = tk.Label(self.root, text="", 
                                     font=("Arial", 18, "bold"), 
                                     bg='#f0f0f0')
        self.label_resultat.pack(pady=20)
        
        # Historique
        tk.Label(self.root, text="Historique des tentatives:", 
                font=("Arial", 11, "bold"), bg='#f0f0f0').pack(pady=(30, 5))
        
        cadre_historique = tk.Frame(self.root)
        cadre_historique.pack(pady=10, fill='both', expand=True, padx=20)
        
        # Scrollbar pour l'historique
        scrollbar = tk.Scrollbar(cadre_historique)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.historique_text = tk.Text(cadre_historique, height=10, 
                                     yscrollcommand=scrollbar.set,
                                     font=("Arial", 10))
        self.historique_text.pack(side=tk.LEFT, fill='both', expand=True)
        scrollbar.config(command=self.historique_text.yview)
        
        # Statut de connexion
        self.label_statut = tk.Label(self.root, text="⏳ Connexion...", 
                                   font=("Arial", 10), bg='#f0f0f0', fg='orange')
        self.label_statut.pack(side=tk.BOTTOM, pady=10)
    
    def connecter_au_serveur(self):
        try:
            self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.client_socket.connect((self.host, self.port))
            
            # Recevoir le message initial
            message_initial = self.client_socket.recv(1024).decode()
            self.label_instructions.config(text=message_initial)
            self.label_statut.config(text="✅ Connecté au serveur", fg='green')
            
        except Exception as e:
            messagebox.showerror("Erreur de connexion", 
                               f"Impossible de se connecter au serveur:\n{e}")
            self.label_statut.config(text="❌ Déconnecté", fg='red')
    
    def envoyer_nombre(self, event=None):
        try:
            nombre_text = self.entry_nombre.get().strip()
            
            if not nombre_text:
                messagebox.showwarning("Attention", "Veuillez entrer un nombre")
                return
            
            S = int(nombre_text)
            
            if S < 0 or S > 100:
                messagebox.showwarning("Attention", "Le nombre doit être entre 0 et 100")
                return
            
            # Envoyer au serveur
            self.client_socket.send(str(S).encode())
            
            # Recevoir la réponse
            response = self.client_socket.recv(1024).decode()
            
            # Afficher le résultat
            self.afficher_resultat(S, response)
            
            # Vider le champ de saisie
            self.entry_nombre.delete(0, tk.END)
            
            # Si bravo, désactiver le jeu
            if response == "Bravo":
                self.btn_envoyer.config(state=tk.DISABLED, bg='gray')
                self.entry_nombre.config(state=tk.DISABLED)
                messagebox.showinfo("🎉 Félicitations !", 
                                  f"Vous avez trouvé le nombre en {len(self.tentatives)} tentatives !")
                
        except ValueError:
            messagebox.showerror("Erreur", "Veuillez entrer un nombre valide")
        except Exception as e:
            messagebox.showerror("Erreur", f"Problème de communication:\n{e}")
            self.label_statut.config(text="❌ Déconnecté", fg='red')
    
    def afficher_resultat(self, nombre, reponse):
        # Couleur selon la réponse
        if reponse == "Grand":
            couleur, emoji = "red", "📈"
        elif reponse == "Petit":
            couleur, emoji = "orange", "📉"
        elif reponse == "Bravo":
            couleur, emoji = "green", "🎉"
        else:
            couleur, emoji = "black", "❓"
        
        # Afficher le résultat principal
        self.label_resultat.config(text=f"{emoji} {reponse} !", fg=couleur)
        
        # Ajouter à l'historique
        self.tentatives.append((nombre, reponse))
        
        self.historique_text.config(state=tk.NORMAL)
        if reponse == "Bravo":
            self.historique_text.insert(tk.END, 
                                      f"🎉 TROUVÉ ! → {nombre} = {reponse}\n", 
                                      "bravo")
        else:
            self.historique_text.insert(tk.END, 
                                      f"Tentative {len(self.tentatives)}: {nombre} → {reponse}\n")
        
        self.historique_text.see(tk.END)
        self.historique_text.config(state=tk.DISABLED)
        
        # Configurer les tags pour le style
        self.historique_text.tag_configure("bravo", foreground="green", font=("Arial", 10, "bold"))
    
    def fermer_application(self):
        if self.client_socket:
            self.client_socket.close()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = JeuDevinetteClient(root)
    root.protocol("WM_DELETE_WINDOW", app.fermer_application)
    root.mainloop()