# -*- coding: utf-8 -*-
"""
Created on Mon Nov 14 15:27:17 2016

@author: S. Bertrand
"""

import numpy as np
import matplotlib.pyplot as plt
import donnees

# import des mesures réalisées avec le robot immobile
mesuresAuRepos = donnees.MesuresAuRepos()

moyenne_pos = np.mean(mesuresAuRepos.position)
ecart_type_pos = np.std(mesuresAuRepos.position)
variance_pos = ecart_type_pos**2

moyenne_vit = np.mean(mesuresAuRepos.vitesse)
ecart_type_vit = np.std(mesuresAuRepos.vitesse)
variance_vit = ecart_type_vit**2

# Affichage des résultats
print("Capteur de position :")
print(f"  Moyenne = {moyenne_pos:.4f}")
print(f"  Ecart-type = {ecart_type_pos:.4f}")
print(f"  Variance = {variance_pos:.4f}")

print("\nCapteur de vitesse :")
print(f"  Moyenne = {moyenne_vit:.4f}")
print(f"  Ecart-type = {ecart_type_vit:.4f}")
print(f"  Variance = {variance_vit:.4f}")

mesuresAuRepos.plotPosition()
mesuresAuRepos.plotVitesse()
plt.show()



# pour accéder aux données de temps, de mesures de position ou de vitesse : 
# mesuresAuRepos.temps
# mesuresAuRepos.position
# mesuresAuRepos.vitesse

# pour un affichage des mesures de position ou de vitesse :
# mesuresAuRepos.plotVitesse()
# mesuresAuRepos.plotPosition()



# calcul des moyennes et écarts type des bruits sur les mesures de vitesse et de position
# ********** 
#   A COMPLETER EN TD 
# **********