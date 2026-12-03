<h1>Le cycle de vie de mon serveur est comme ça:</h1>
Si le modèle est pas sauvegardé dans le projet, exit.
Sinon, start le serveur.
Aussi, les tools vont pas run si is_ready est à false car parfois, le modèle
est invalide ou bien un training est en train de se faire.
Lors du training, on met is_ready à false pour s'assurer de ne pas run de tools pendant qu'il sentraine
et aussi pour faire en sorte qu'il sentraine pas 2+ fois en meme temps (exécution en parallèle = pas prédictable).
De base, is_ready est à vrai si le modèle existe, seulement train_sign peut le mutate.

Les impactes sur la performance sont que si le modèle existe pas, ça run pas pour rien
Donc c'est plus performant. Par contre, je save le modèle à chaque training pour que les
modifications soient permanentes. Sinon elles sont seulement temporaires à la session.
Donc puisque ça save, ça peut faire que l'exécution soit plus longue un peu pour les performances.

<h1>Sécurité et fiabilité:</h1>
<h3>Note:</h3> Je les ai pas implémentés, puisque c'étais pas marqué.<br>
<h3>Mes points:</h3>
Techniquement, le serveur peut ouvrir n'importe quel path que le client décide.
Genre carrément un truc comme /Super_secret.txt
Je crois que pour fix, on pourrait mettre une constante qui définit le nom du folder qu'on veut fouiller. Si le nom est pas égal à la constante, ignore.
Aussi rajouter un truc pour pas qu'il sorte de la "sandbox" avec .. par exemple. Genre un guard qui vérifie qu'il y'a pas .. dans le path.

Aussi, le client peut techniquement "fake train" une image. Genre imagine que c'est un stop mais il dit que c'est pour la catégorie de limite de vitesse.
Techniquement, rien ne l'empêche de faire ça. Puisque le modèle save, ça pourrait potentiellement le rendre moins bon si du mauvais training est fait.
Je crois que pour fix, je donnerai un genre de guard au début de la fonction pour vérifier que le train est bien valide. Genre parse le nom du parent de l'image avec la
catégorie et si ils matchent pas, retourne.

Personnellement, j'ai pas testé avec un LLM, juste manuellement.