# Biomes

Découvrons l'outil Biomes du point de vue de l'équipe de R&amp;D.

# Présentation générale

<div id="bkmrk-biomes-est-un-outil-">Biomes est un outil développé entièrement à Supamonks.</div><div id="bkmrk-"></div><div id="bkmrk--1"></div><div id="bkmrk-c%27est-une-interface-">C'est un outil basé sur [Bifrost](https://www.autodesk.com/fr/products/maya/bifrost) qui permet de faire du scattering avec une interface plus simplifié que le graph editor de Bifrost. </div><div id="bkmrk--2"></div><div id="bkmrk-pour-simplifier%2C-on-">Pour simplifier, on pourrait dire que tout ce que fait Biomes, c'est créer des nodes dans le graph editor de Bifrost et donner une interface agréable pour les éditer.</div><div id="bkmrk--3"></div><div id="bkmrk--4"></div><div id="bkmrk--5"></div><div id="bkmrk--6"></div><div id="bkmrk--7"></div><p class="callout info">Pour plus de détail sur l'utilisation de Biomes par les graphistes, se référer au [livre qui leur est dédié](https://supadocs.supamonks.com/books/tools-internes/page/biomes).</p>

<div id="bkmrk--8"></div>

# Architecture et Conception

<div id="bkmrk-l%27interface-utilisat">L'interface utilisateur a été créé avec [QtPy](https://github.com/spyder-ide/qtpy).</div><div id="bkmrk-l%27architecture-suit-">L'architecture suit le modèle [MVC](https://fr.wikipedia.org/wiki/Mod%C3%A8le-vue-contr%C3%B4leur).</div><div id="bkmrk-chaque-onglet-est-un">Chaque onglet est un fichier python. (fichier xxx_settings.py)</div><div id="bkmrk-">  
</div><div id="bkmrk-----1"></div><div id="bkmrk-quand-on-lance-biome">Quand on lance biomes, il va chercher les nodes de type biomes dans l'outliner et va lire les informations dedans pour les charger dans l'UI Biomes.</div><div id="bkmrk--3">  
</div><p class="callout warning">Il ne faut pas modifier directement les infos dans l'outliner, il faut toujours passer uniquement par l'UI Biomes.</p>

<div id="bkmrk--1"></div><div id="bkmrk-s%C3%A9parer-le-model-pou"><div id="bkmrk--2"></div></div>

# Déploiement et Version

<div id="bkmrk-"></div><div id="bkmrk-s%C3%A9parer-le-model-pou"><div id="bkmrk-biomes-est-versionn%C3%A9">Biomes est déployé par l'IT (via puppet) dans `C:\software\biomes\{version}`</div><div>Chaque version de l'outil possède un dossier propre.</div></div><div id="bkmrk--1"></div><div id="bkmrk-lorsqu%27il-a-besoin-d">Lorsqu'il a besoin de l'utiliser, le CG Sups du projet va l'ajouter dans l'environnement correspondant dans son projet sur Kabaret.</div>[![biomes_doc_1.png](https://supadocs.supamonks.com/uploads/images/gallery/2024-08/scaled-1680-/biomes-doc-1.png)](https://supadocs.supamonks.com/uploads/images/gallery/2024-08/biomes-doc-1.png)

<p class="callout warning">Penser à ajouter aussi le plugin Bifrost...</p>

<div id="bkmrk-il-d%C3%A9fini-ensuite-la"><div><div>Il défini ensuite la version du plugin qu'il souhaite.</div><div>  
</div></div></div>[![image.png](https://supadocs.supamonks.com/uploads/images/gallery/2024-08/scaled-1680-/qc8image.png)](https://supadocs.supamonks.com/uploads/images/gallery/2024-08/qc8image.png)

<div id="bkmrk-le-champ-biomes-root">  
</div><div id="bkmrk--4"></div><p class="callout info">Tips :  
Le champ *Biomes Root* permet de définir le chemin vers Biomes. Ce qui peut nous permettre, à nous les développeur.euse.s d'indiquer un autre chemin afin de débugger une scène ou lors du développement de nouvelles features.   
  
Cependant, il faut faire attention car ce réglage affecte tout le projet. Il est donc nécessaire de le faire **uniquement** sur des projets de test tel que BurrowTest.</p>

<div id="bkmrk-----lancer-biomes-de"></div>

# Chargement

<div id="bkmrk-----lancer-biomes-de"><div>Biomes est chargé dans maya grâce au fichier userSetup.py. L'implémentation de Biomes incluent dans Kabaret s'occupe de définir les bonnes variables d'environnement pour indiquer à Maya où aller chercher Biomes.</div><div></div></div><div id="bkmrk--5"></div>> Maya will execute every single `userSetup.py` files that it finds on `sys.path` during startup, into the `__main__ `namespace, the GUI won't exist yet, so any modification you want to make to the interface need to be wrapped in a function that is passed to `maya.utils.executeDeferred` which will trigger during the next idle tick, at which point the GUI will exist.
> 
> At the end of startup, maya will run the first `userSetup.mel` that it finds on the MAYA\_SCRIPT\_PATH.   
> So you can have multiple `userSetup.py` files, but only one `userSetup.mel`
> 
> *Robert White, Autodesk Maya*