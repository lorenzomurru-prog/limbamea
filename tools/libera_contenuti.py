# -*- coding: utf-8 -*-
"""
Contenuti ORIGINALI della versione libera di Limba Mea.

TEMI: selezione e ordine delle unità del Percorso, scritti per Limba Mea.
Sono solo liste di parole italiane d'uso comune: la parola sarda viene
cercata nel dizionario libero della varietà (tools/build_libera.py).

DIALOGHI: bozze scritte per Limba Mea in sardo standard (LSC), controllate
automaticamente con Apertium (nessuna parola sconosciuta, traduzione di
ritorno coerente). Restano BOZZE finché un madrelingua non le approva con lo
strumento di revisione dell'app: nella versione da pubblicare entrano solo
quelle approvate (vedi tools/export_libera.py).

DICCI: proverbi tradizionali (patrimonio popolare) nella forma e con la
traduzione di Giovanni Spano, Vocabolario sardo-italiano, 1851 (pubblico
dominio), con la grafia modernizzata solo dove l'OCR era guasto.
"""

# (titolo italiano, {varietà: titolo sardo}, [parole italiane])
TEMI = [
    ("La famiglia", {"logudorese-nuorese": "Sa famillia", "campidanese": "Sa famìlia"},
     ["padre", "madre", "figlio", "figlia", "fratello", "sorella", "nonno", "nonna", "zio", "zia",
      "cugino", "marito", "moglie", "sposo", "sposa", "bambino", "nipote", "suocero", "famiglia", "parente"]),
    ("Il corpo", {"logudorese-nuorese": "Su corpus", "campidanese": "Su corpus"},
     ["testa", "faccia", "occhio", "orecchio", "naso", "bocca", "dente", "lingua", "collo", "spalla",
      "braccio", "mano", "dito", "gamba", "piede", "cuore", "pelle", "capello", "schiena", "ginocchio", "pancia", "unghia"]),
    ("La casa", {"logudorese-nuorese": "Sa dommo", "campidanese": "Sa domu"},
     ["casa", "porta", "finestra", "tetto", "muro", "cucina", "letto", "tavola", "sedia", "scala",
      "chiave", "fuoco", "camino", "stanza", "cortile", "pozzo", "forno", "pavimento", "candela", "lume"]),
    ("A tavola", {"logudorese-nuorese": "A mesa", "campidanese": "A mesa"},
     ["pane", "formaggio", "carne", "latte", "uovo", "vino", "acqua", "olio", "sale", "miele",
      "minestra", "farina", "zucchero", "pesce", "brodo", "piatto", "bicchiere", "coltello", "cucchiaio", "forchetta"]),
    ("Frutta e orto", {"logudorese-nuorese": "Fruta e ortu", "campidanese": "Fruta e ortu"},
     ["mela", "pera", "fico", "uva", "arancia", "limone", "ciliegia", "mandorla", "noce", "castagna",
      "pomodoro", "cipolla", "aglio", "fava", "cece", "lattuga", "cavolo", "carciofo", "oliva", "zucca"]),
    ("Gli animali di casa", {"logudorese-nuorese": "Sos animales de dommo", "campidanese": "Is animalis de domu"},
     ["cane", "gatto", "cavallo", "asino", "pecora", "capra", "maiale", "bue", "vacca", "gallina",
      "gallo", "agnello", "capretto", "coniglio", "topo", "vitello", "mulo", "montone"]),
    ("Gli animali selvatici", {"logudorese-nuorese": "Sos animales areste", "campidanese": "Is animalis aresti"},
     ["volpe", "cinghiale", "cervo", "lepre", "aquila", "corvo", "passero", "colomba", "serpente", "lucertola",
      "ape", "formica", "mosca", "farfalla", "lumaca", "rana", "pernice", "falco", "civetta", "riccio"]),
    ("La natura", {"logudorese-nuorese": "Sa natura", "campidanese": "Sa natura"},
     ["sole", "luna", "stella", "cielo", "nuvola", "pioggia", "vento", "neve", "mare", "fiume",
      "monte", "valle", "bosco", "pietra", "terra", "albero", "fiore", "erba", "fonte", "grotta"]),
    ("Il tempo", {"logudorese-nuorese": "Su tempus", "campidanese": "Su tempus"},
     ["giorno", "notte", "mattina", "sera", "settimana", "mese", "anno", "oggi", "domani", "ieri",
      "inverno", "estate", "primavera", "autunno", "ora", "tempo", "mezzogiorno", "festa"]),
    ("I mesi", {"logudorese-nuorese": "Sos meses", "campidanese": "Is mesis"},
     ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto",
      "settembre", "ottobre", "novembre", "dicembre"]),
    ("I numeri", {"logudorese-nuorese": "Sos nùmeros", "campidanese": "Is nùmerus"},
     ["uno", "due", "tre", "quattro", "cinque", "sei", "sette", "otto", "nove", "dieci",
      "venti", "cento", "mille", "primo", "mezzo"]),
    ("I colori", {"logudorese-nuorese": "Sos colores", "campidanese": "Is coloris"},
     ["bianco", "nero", "rosso", "verde", "giallo", "azzurro", "grigio", "biondo", "scuro", "chiaro", "colore"]),
    ("Com'è?", {"logudorese-nuorese": "Comente est?", "campidanese": "Comenti est?"},
     ["grande", "piccolo", "bello", "brutto", "buono", "cattivo", "vecchio", "nuovo", "giovane", "lungo",
      "corto", "alto", "basso", "caldo", "freddo", "pieno", "vuoto", "ricco", "povero", "forte", "stanco", "contento"]),
    ("Verbi di ogni giorno", {"logudorese-nuorese": "Sos verbos de cada die", "campidanese": "Is verbus de dònnia dì"},
     ["essere", "avere", "fare", "andare", "venire", "dire", "vedere", "sapere", "volere", "potere",
      "mangiare", "bere", "dormire", "parlare", "lavorare", "dare", "prendere", "mettere", "aprire", "chiudere",
      "uscire", "entrare", "ridere", "piangere", "cantare", "ballare"]),
    ("I mestieri", {"logudorese-nuorese": "Sos mestieres", "campidanese": "Is mestieris"},
     ["pastore", "contadino", "pescatore", "fabbro", "falegname", "muratore", "maestro", "medico", "prete", "sarto",
      "mugnaio", "cuoco", "mercante", "soldato", "barbiere", "fornaio", "calzolaio", "servo"]),
    ("Il paese", {"logudorese-nuorese": "Sa bidda", "campidanese": "Sa bidda"},
     ["paese", "chiesa", "piazza", "strada", "fontana", "scuola", "campanile", "mercato", "città", "ponte",
      "bottega", "cimitero", "vicino", "gente", "sindaco", "orologio"]),
    ("I vestiti", {"logudorese-nuorese": "Sa bestimenta", "campidanese": "Sa bestimenta"},
     ["camicia", "giacca", "gonna", "scarpa", "cappello", "calza", "calzoni", "abito", "fazzoletto", "berretto",
      "cintura", "lana", "filo", "bottone", "tasca", "velo", "anello", "collana"]),
    ("Campagna e lavoro", {"logudorese-nuorese": "Campu e trabàllu", "campidanese": "Campu e traballu"},
     ["campo", "grano", "orzo", "vigna", "ovile", "aratro", "falce", "zappa", "carro", "recinto",
      "sughero", "legna", "seme", "raccolto", "fieno", "sacco", "lavoro", "terreno"]),
    ("Sentimenti", {"logudorese-nuorese": "Sentimentos", "campidanese": "Sentimentus"},
     ["amore", "gioia", "dolore", "paura", "rabbia", "speranza", "vergogna", "amico", "nemico", "pace",
      "tristezza", "allegria", "invidia", "pazienza", "coraggio", "fiducia"]),
    ("Feste e tradizioni", {"logudorese-nuorese": "Festas e traditziones", "campidanese": "Festas e traditzionis"},
     ["ballo", "canto", "maschera", "carnevale", "natale", "pasqua", "processione", "santo", "musica", "fuoco",
      "dolce", "regalo", "nozze", "battesimo", "preghiera", "campana"]),
    ("Scuola e parole", {"logudorese-nuorese": "Iscola e faveddos", "campidanese": "Scola e fueddus"},
     ["libro", "penna", "lezione", "quaderno", "lettera", "parola", "lingua", "storia", "nome", "domanda",
      "risposta", "scrivere", "leggere", "imparare", "insegnare", "studiare"]),
    ("Il mare", {"logudorese-nuorese": "Su mare", "campidanese": "Su mari"},
     ["onda", "spiaggia", "barca", "porto", "scoglio", "sabbia", "vela", "rete", "isola", "nave",
      "marinaio", "conchiglia", "tonno", "polpo", "riva", "remo"]),
    ("La salute", {"logudorese-nuorese": "Sa salude", "campidanese": "Sa saludi"},
     ["malattia", "febbre", "medicina", "ospedale", "sangue", "ferita", "tosse", "salute", "malato", "guarire",
      "sudore", "sonno", "fame", "sete", "osso", "respiro"]),
    ("In viaggio", {"logudorese-nuorese": "In biazu", "campidanese": "In biàxi"},
     ["viaggio", "cammino", "treno", "valigia", "biglietto", "partenza", "arrivo", "lontano", "vicino", "sentiero",
      "confine", "straniero", "mappa", "ritorno", "nord", "sud"]),
]

# Dialoghi: bozze originali in LSC. Ogni dialogo: (titolo sardo, titolo italiano,
# icona, [(sardo, italiano), ...] con domanda e risposta alternate).
# Tutte le righe sono riconosciute da Apertium (nessuna parola sconosciuta) e
# la traduzione di ritorno coincide con l'italiano qui sotto. Restano BOZZE.
DIALOGHI = [
    ("Sa presentada", "Presentarsi", "chat", [
        ("Salude! Comente ti naras?", "Ciao! Come ti chiami?"),
        ("Mi naro Maria. E tue?", "Mi chiamo Maria. E tu?"),
        ("Deo so Giuanne. De ue ses?", "Io sono Giovanni. Di dove sei?"),
        ("So de Nùgoro, ma bivo in Casteddu.", "Sono di Nuoro, ma vivo a Cagliari.")]),
    ("In su zilleri", "Al bar", "plate", [
        ("Bonas dies! Itte piccas?", "Buongiorno! Cosa prendi?"),
        ("Unu cafè, pro piachere.", "Un caffè, per favore."),
        ("Cun late o chene late?", "Con latte o senza latte?"),
        ("Chene late, grassias.", "Senza latte, grazie.")]),
    ("In su mercadu", "Al mercato", "basket", [
        ("Cantu costat su casu?", "Quanto costa il formaggio?"),
        ("Deche euros su chilu.", "Dieci euro al chilo."),
        ("Mi nde das mesu chilu?", "Me ne dai mezzo chilo?"),
        ("Eja, luègo. Atteru?", "Sì, subito. Altro?")]),
    ("Sa famillia", "La famiglia", "family", [
        ("As frades?", "Hai fratelli?"),
        ("Eja, appo una sorre e unu frade.", "Sì, ho una sorella e un fratello."),
        ("Babbu tuu itte traballu fachet?", "Tuo padre che lavoro fa?"),
        ("Est pastore e at berbèches in su sartu.", "Fa il pastore e ha delle pecore in campagna.")]),
    ("Su tempus", "Il tempo", "sun", [
        ("Itte tempus fachet oje?", "Che tempo fa oggi?"),
        ("Oje fachet bellu, ma cras at a pròghere.", "Oggi fa bello, ma domani pioverà."),
        ("Tando andamus a su mare oje?", "Allora andiamo al mare oggi?"),
        ("Eja, est una bona idea!", "Sì, è una buona idea!")]),
    ("Dae su dotore", "Dal medico", "cross", [
        ("Itte ti dolet?", "Cosa ti fa male?"),
        ("Mi dolet sa conca e appo calentura.", "Mi fa male la testa e ho la febbre."),
        ("Dae cando ses gai?", "Da quando stai così?"),
        ("Dae eris a sero.", "Da ieri sera.")]),
    ("Sa limba", "La lingua", "book", [
        ("Faveddas su sardu?", "Parli il sardo?"),
        ("Unu pacu. Lu so imparande.", "Un po'. Lo sto imparando."),
        ("Proitte lu ses imparande?", "Perché lo stai imparando?"),
        ("Ca est sa limba de sos jajos meos.", "Perché è la lingua dei miei nonni.")]),
    ("In bidda", "In paese", "church", [
        ("Mi naras ue est sa cresia?", "Mi dici dov'è la chiesa?"),
        ("Est in sa pratta, a manu deretta.", "È in piazza, sulla destra."),
        ("Est a tesu?", "È lontano?"),
        ("Nono, est a curzu. Duos minutos a pede.", "No, è vicino. Due minuti a piedi.")]),
    ("Sa festa", "La festa", "mask", [
        ("Benis a sa festa de su santu?", "Vieni alla festa del santo?"),
        ("Eja, cherjo biere sos ballos.", "Sì, voglio vedere i balli."),
        ("Ballas tue puru?", "Balli anche tu?"),
        ("Nono, deo canto in sa cresia.", "No, io canto in chiesa.")]),
    ("A mesa", "A tavola", "bread", [
        ("Itte b'at de manicare?", "Cosa c'è da mangiare?"),
        ("B'at minestra e petta arrustia.", "C'è minestra e carne arrosto."),
        ("E de buffare?", "E da bere?"),
        ("Abba e unu tassu de binu.", "Acqua e un bicchiere di vino.")]),
]

# Parole del corso logudorese-nuorese nella forma che riporta Luigi Farina
# (Bocabolariu sardu nugoresu-italianu), al posto di quella standard o
# logudorese scelta in automatico dal dizionario. Solo i casi in cui Farina
# dà una forma chiara; italiano → sardo nuorese.
FARINA_CORSO = {
    # famiglia e corpo
    "zio": "ziu", "nipote": "nepòde", "occhio": "ocru", "orecchio": "oricra", "bocca": "bucca",
    "braccio": "brazzu", "dito": "poddiche", "piede": "pede", "ginocchio": "brinucu",
    # casa e tavola
    "casa": "dommo", "porta": "janna", "cucina": "cuchina", "sedia": "cadìra", "camino": "fochile",
    "stanza": "apposentu", "pozzo": "puzzu", "uovo": "obu", "farina": "poddine", "zucchero": "tuccaru",
    "forchetta": "furchetta", "piatto": "prattu",
    # frutta, orto, animali, natura
    "fico": "ficu", "noce": "nuche", "pomodoro": "tamata", "cipolla": "chipudda", "lattuga": "lattuca",
    "carciofo": "iscarzofa", "oliva": "uliba", "gatto": "gattu", "cavallo": "cabaddu", "capra": "crapa",
    "vacca": "bacca", "coniglio": "cunillu", "aquila": "àbile", "pernice": "prediche", "riccio": "erittu",
    "neve": "nibe", "fiume": "ribu", "albero": "arbore", "grotta": "grutta",
    # tempo, mesi, numeri
    "oggi": "oje", "notte": "notte", "inverno": "iberru", "autunno": "attonzu", "aprile": "aprile",
    "settembre": "capidanne", "ottobre": "Santu Gabinu", "novembre": "Sant’Andria",
    "quattro": "battor", "sette": "sette", "dieci": "deche", "mille": "mille",
    # aggettivi e verbi
    "freddo": "frittu", "ricco": "riccu", "stanco": "istraccu", "fare": "fachere", "vedere": "biere",
    "essere": "èssere", "avere": "àere",
    "mangiare": "manicare", "bere": "buffare", "parlare": "faveddare", "aprire": "apperrere",
    # mestieri, paese, vestiti, campagna
    "prete": "pride", "servo": "teraccu", "piazza": "pratta", "bottega": "butteca", "sindaco": "sindicu",
    "città": "zittade", "giacca": "zanchetta", "cappello": "bonette", "berretto": "berritta",
    "fazzoletto": "muccadore", "abito": "abbidu", "orzo": "orju", "sughero": "vorticu",
    "raccolto": "incunza", "sacco": "saccu",
    # sentimenti, feste, scuola, salute, viaggio
    "amore": "amore", "paura": "pore", "rabbia": "rajolu", "pace": "pache", "invidia": "imbidia", "canto": "cantu",
    "carnevale": "carrasecare", "processione": "prozzessione", "nozze": "cojubiu", "battesimo": "battizu",
    "lezione": "lessione", "lettera": "littera", "parola": "faveddu", "medicina": "medichina",
    "sete": "sìdiu", "fame": "gana", "valigia": "balliza", "lontano": "tesu", "sentiero": "andatta",
    "cuoco": "cuchineri", "fornaio": "iffurradore", "fiducia": "fidussia", "biglietto": "billètte",
    "viaggio": "biazu",          # grafia di Farina (si pronuncia anche «viazu»)
}

# In quale unità del Percorso compare ogni dialogo (titolo del dialogo → titolo del tema)
DIALOGO_UNITA = {
    "Presentarsi": "La famiglia", "La famiglia": "La famiglia",
    "Al bar": "A tavola", "A tavola": "A tavola",
    "Al mercato": "Frutta e orto", "Il tempo": "Il tempo",
    "Dal medico": "La salute", "La lingua": "Scuola e parole",
    "In paese": "Il paese", "La festa": "Feste e tradizioni",
}

# Proverbi tradizionali nella grafia di Giovanni Spano (Vocabolario
# sardo-italiano, 1851, pubblico dominio), con la sua traduzione dove
# l'OCR la conserva intera; corretti solo gli errori di lettura evidenti
# (fagliel→faghet, cbelu→chelu, lussire→tussire…). Varietà: logudorese.
DICCI = [
    ("Sa domo est minore, su coro est mannu.", "La casa è piccola, il cuore è grande."),
    ("Ad s'istranzu non l'abbaides sa bertula.", "All'ospite non guardar mai la bisaccia."),
    ("Deus tancat unu balcone, et aberit una janna.", "Dio chiude una finestra e apre una porta."),
    ("Sa ruta de s'ainu est pejus de sa de su caddu.", "La caduta dall'asino è peggiore di quella del cavallo."),
    ("Ad sas ricchesas accudint sos amigos.", "Alle ricchezze accorrono gli amici."),
    ("De s'arrabbiu de su sero, arribbadinde ad su manzanu.", "Della rabbia della sera, serbatene per la mattina."),
    ("Iscuru a quie naschet in mal'astru.", "Misero colui che nasce sotto cattiva stella."),
    ("Bentre piena cantat et non camija bianca.", "Pancia piena canta, e non la camicia bianca."),
    ("Cane mudu appizzigat.", "Cane muto morde."),
    ("Qui vivit in citade, su qui bidet faghet.", "Chi vive in città, quello che vede fa."),
    ("Contra a Deus non andat niunu.", "Contro Dio non va nessuno."),
    ("Qui non devet nudda si narat felice.", "Chi nulla deve può dirsi felice."),
    ("Sa die mala est pro quie morit.", "Il giorno cattivo è per chi muore."),
    ("Sa fa bettala in infustu, et su trigu in asciutu.", "La fava seminatela col bagnato, e il grano con l'asciutto."),
    ("Sas faulas non imbezzant mai.", "Le bugie non invecchiano mai."),
    ("Cum s'humilidade si balanzat su chelu.", "Con l'umiltà si guadagna il cielo."),
    ("Biadu s'homine qui isperat in Deus.", "Felice l'uomo che spera in Dio."),
    ("De macchine et poesia ognune hat sa parte sua.", "Di pazzia e di poesia ognuno ha la sua parte."),
    ("Sa musca la faghet ad su leone.", "La mosca vince il leone."),
    ("Nocte isteddada, die imbruttada.", "Notte stellata, giorno guasto."),
    ("Innantis de mandigare s'ou a friscu, ammentadi de ti affittare su pane.", "Prima di mangiare l'uovo alla coque, ricordati di affettare il pane."),
    ("Su pane pro esser bonu bi queret s'ozu de pala.", "Perché il pane sia buono ci vuole l'olio di gomito."),
    ("Qui faghet innantis piscat innantis.", "Chi arriva prima pesca prima."),
    ("Poveresa non est vilesa.", "La povertà non è viltà."),
    ("Qui est justu non mirat regalos.", "Chi è giusto non guarda ai regali."),
    ("Trabagliende si acquistant sas ricchesas.", "Lavorando si acquistano le ricchezze."),
    ("Non sapadu senza sole, nen femina senza amore.", "Né sabato senza sole, né donna senza amore."),
    ("Su tempus consumat sas pedras.", "Il tempo consuma le pietre."),
    ("Su trabagliu de sa Dominiga est iscomunigadu.", "Il lavoro della domenica è scomunicato."),
    ("Mezus suerare qui non tussire.", "Meglio sudare che tossire."),
    ("Qui dat a poveros non benit mai poveru.", "Chi dà ai poveri non diventa mai povero."),
    ("Qui hat dinari, pastinat binza in sa codina.", "Chi ha denari pianta la vigna sulla roccia."),
    ("Su troppu istorpiat.", "Il troppo storpia."),
    ("Plus balet unu bonu bighinadu, qui non unu malu parentadu.", "Vale più un buon vicinato che una cattiva parentela."),
]
