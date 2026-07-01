FOUNDATIONS_KB = {
    "capabilitati adversar": {
        "roots": ["capabilitat", "capacitat"],
        "text": [
            (
                "Capabilitățile adversarului descriu ce poate face un atacator și ce tip de acces are asupra unui "
                "sistem criptografic. Există două modele principale:\n"
                "1. CPA (Chosen Plaintext Attack) – adversarul poate cere criptarea oricărui mesaj ales de el, ca "
                "și cum ar avea acces la o cutie neagră care criptează la cerere.\n"
                "2. CCA (Chosen Ciphertext Attack) – adversarul poate cere și decriptarea unor mesaje cifrate "
                "alese de el, ceea ce îi oferă mult mai multă putere față de CPA."
            ),
            (
                "În criptografie, capabilitățile adversarului definesc ce resurse și ce tip de acces are un "
                "atacator asupra sistemului pe care încearcă să îl spargă. Pe scurt:\n"
                "1. CPA (Chosen Plaintext Attack) – atacatorul poate alege mesaje în clar și poate vedea cum "
                "arată versiunile lor criptate, fără să cunoască cheia.\n"
                "2. CCA (Chosen Ciphertext Attack) – pe lângă ce poate face în CPA, atacatorul poate trimite și "
                "mesaje cifrate la decriptat, obținând astfel informații suplimentare despre cheie sau algoritm."
            ),
            (
                "Capabilitățile adversarului descriu cât de puternic este un atacator într-un scenariu "
                "criptografic. Gândește-te la ele ca la regulile unui joc: ce i se permite să facă atacatorului?\n"
                "1. CPA (Chosen Plaintext Attack) – atacatorul poate cere criptarea oricăror mesaje dorește, "
                "observând rezultatele fără să știe cheia.\n"
                "2. CCA (Chosen Ciphertext Attack) – atacatorul poate cere și decriptarea unor mesaje cifrate la "
                "alegere, un scenariu mai realist și mai periculos decât CPA."
            )
        ]
    },

    "cpa": {
        "roots": ["cpa", "chosen plaintext adversary", "adversar cpa", "atacator cpa"],
        "text": [
            (
                "Un adversar CPA (Chosen Plaintext Attack) este un atacator care poate alege orice mesaj în clar "
                "și poate vedea cum arată versiunea lui criptată, ca și cum ar avea acces la o cutie neagră de "
                "criptare. Nu cunoaște cheia, dar poate folosi această capacitate pentru a trage concluzii despre "
                "modul în care funcționează algoritmul."
            ),
            (
                "CPA (Chosen Plaintext Attack) descrie un scenariu în care atacatorul poate trimite orice mesaj "
                "la criptat și primește rezultatul înapoi, fără să știe cheia folosită. Practic, are acces "
                "nelimitat la un serviciu de criptare și încearcă să exploateze informațiile obținute pentru a "
                "sparge sistemul."
            ),
            (
                "Un adversar de tip CPA poate alege liber mesajele pe care vrea să le vadă criptate. "
                "Imaginează-ți că ai acces la un aparat care criptează orice îi dai, dar nu îți spune niciodată "
                "cheia. Atacatorul folosește această capacitate pentru a găsi tipare sau puncte slabe în "
                "algoritmul de criptare."
            )
        ]
    },

    "cca": {
        "roots": ["cca", "chosen ciphertext adversary", "adversar cca", "atacator cca"],
        "text": [
            (
                "Un adversar CCA (Chosen Ciphertext Attack) este un atacator care poate alege mesaje cifrate și "
                "poate cere decriptarea lor, ca și cum ar avea acces la o cutie neagră de decriptare. Acest tip "
                "de adversar este mai puternic decât CPA, deoarece poate obține informații atât din criptare, cât "
                "și din decriptare."
            ),
            (
                "CCA (Chosen Ciphertext Attack) descrie un scenariu în care atacatorul poate trimite orice mesaj "
                "cifrat la decriptat și primește rezultatul înapoi, fără să știe cheia. Imaginează-ți că ai acces "
                "la un aparat care decriptează orice îi dai — atacatorul folosește această capacitate pentru a "
                "afla informații despre cheie sau algoritm."
            ),
            (
                "Un adversar de tip CCA poate alege liber mesajele cifrate pe care vrea să le vadă decriptate. "
                "Este un model mai realist decât CPA, deoarece în practică atacatorii pot interacționa adesea cu "
                "sisteme care decriptează date, nu doar care le criptează."
            )
        ]
    },

    "comparatie cpa cca": {
        "roots": ["diferen", "compar", " versus ", " vs ", " deosebi", "mai puternic", "ierarhie"],
        "text": [
            (
                "Diferența principală dintre CPA și CCA este tipul de acces pe care îl are atacatorul. În CPA, "
                "atacatorul poate alege mesaje în clar și le poate vedea criptate. În CCA, atacatorul poate face "
                "și pasul invers — poate alege mesaje cifrate și le poate vedea decriptate. Din acest motiv, CCA "
                "este considerat un model mai puternic: orice sistem sigur față de CCA este automat sigur și față "
                "de CPA."
            ),
            (
                "CPA și CCA descriu cât de mult poate face un atacator într-un scenariu criptografic. CPA îi "
                "permite să trimită mesaje la criptat și să observe rezultatele. CCA merge mai departe: pe lângă "
                "criptare, atacatorul poate cere și decriptarea unor mesaje alese. Securitatea CCA este mai greu "
                "de atins, dar oferă o protecție mai solidă în scenarii reale."
            ),
            (
                "Gândește-te la CPA ca la un atacator care poate folosi doar un aparat de criptat, iar la CCA ca "
                "la unul care are acces și la aparatul de decriptat. CCA este mai periculos pentru că oferă mai "
                "multe informații despre sistemul atacat. Un algoritm sigur față de CCA este automat sigur față "
                "de CPA, dar nu și invers."
            )
        ]
    },

    "adversar": {
        "roots": ["adversar"],
        "text": [
            (
                "Un adversar este orice persoană, grup sau organizație care încearcă să compromită securitatea "
                "unui sistem informatic sau a unor date. Adversarii diferă prin resursele de care dispun, nivelul "
                "de expertiză tehnică, poziția față de sistem (din interior sau din exterior) și motivațiile "
                "urmărite: financiare, politice, strategice sau personale."
            ),
            (
                "În criptografie și securitate informatică, un adversar este oricine încearcă să spargă sau să "
                "compromită un sistem protejat. Nu toți adversarii sunt la fel: unii sunt hackeri individuali cu "
                "resurse limitate, alții sunt organizații guvernamentale cu capacități avansate. Ceea ce îi "
                "diferențiază sunt resursele, motivația și accesul la sistem."
            ),
            (
                "Un adversar este entitatea împotriva căreia un sistem criptografic trebuie să reziste. Poate fi "
                "un individ curios, un grup criminal organizat sau chiar un stat. Înțelegerea tipului de adversar "
                "este esențială în proiectarea unui sistem sigur, deoarece un sistem care rezistă unui hacker "
                "amator poate fi vulnerabil față de un atacator bine finanțat."
            )
        ]
    },

    "categorii de adversari": {
        "roots": ["categor adversar", "tipuri adversar", "clasificare adversar"],
        "text": [
            (
                "Adversarii sunt clasificați în funcție de resurse, motivație și poziție față de sistem:\n"
                "1. Hackeri – Indivizi sau grupuri mici, resurse limitate, motivați de curiozitate sau afirmare.\n"
                "2. Clienți – Utilizatori care încearcă să obțină avantaje economice din sistem.\n"
                "3. Companii – Urmăresc spionaj industrial sau avantaje competitive.\n"
                "4. Crimă organizată – Grupări coordonate și bine finanțate, axate pe profit.\n"
                "5. Teroriști – Motivați politic sau ideologic, urmăresc destabilizarea.\n"
                "6. Guverne – Cele mai ridicate resurse, acționează pentru securitate națională.\n"
                "7. Insideri – Persoane din interiorul organizației cu acces legitim la sistem."
            ),
            (
                "Nu toți adversarii sunt la fel. În funcție de resurse și motivație, aceștia pot fi:\n"
                "1. Hackeri – Resurse reduse, motivați de curiozitate sau recunoaștere.\n"
                "2. Clienți – Caută avantaje economice directe prin exploatarea sistemului.\n"
                "3. Companii – Spionaj industrial cu resurse medii.\n"
                "4. Crimă organizată – Bine finanțați, axați pe câștig financiar.\n"
                "5. Teroriști – Obiective politice sau ideologice.\n"
                "6. Guverne – Resurse nelimitate, obiective strategice naționale.\n"
                "7. Insideri – Angajați sau colaboratori cu acces intern, motivați financiar sau personal."
            ),
            (
                "Adversarii dintr-un sistem informatic pot fi clasificați pe șapte categorii principale, de la "
                "cei mai puțin periculoși la cei mai bine echipați:\n"
                "1. Hackeri – curiozitate sau afirmare, resurse mici.\n"
                "2. Clienți – avantaje economice directe.\n"
                "3. Companii – spionaj competitiv.\n"
                "4. Crimă organizată – profit, resurse mari.\n"
                "5. Teroriști – destabilizare politică.\n"
                "6. Guverne – securitate națională, resurse maxime.\n"
                "7. Insideri – acces intern legitim, motivații personale sau financiare."
            )
        ]
    },

    "hacker": {
        "roots": ["hacker"],
        "text": [
            (
                "Hackerii sunt adversari individuali sau grupuri mici cu resurse financiare și computaționale "
                "limitate. Motivația lor este adesea curiozitatea, dorința de afirmare sau demonstrarea "
                "abilităților tehnice, mai degrabă decât câștigul financiar direct."
            ),
            (
                "Un hacker este, de regulă, un individ sau un grup restrâns care atacă sisteme informatice din "
                "curiozitate, pentru recunoaștere în comunitate sau din dorința de a-și testa limitele tehnice. "
                "Resursele lor sunt limitate, dar creativitatea și perseverența îi pot face periculoși."
            ),
            (
                "Hackerii reprezintă una dintre cele mai comune categorii de adversari. Acționează de obicei "
                "singuri sau în grupuri mici, cu mijloace tehnice accesibile. Motivele lor variază de la "
                "curiozitate și divertisment până la dorința de a demonstra că un sistem poate fi spart."
            )
        ]
    },

    "client": {
        "roots": ["client"],
        "text": [
            (
                "Clienții pot deveni adversari atunci când încearcă să exploateze un sistem în avantajul lor "
                "economic. De obicei dispun de resurse limitate și urmăresc beneficii directe, cum ar fi evitarea "
                "plăților sau accesul la servicii fără autorizare."
            ),
            (
                "Un client adversar este un utilizator legitim al unui sistem care încearcă să îl exploateze "
                "pentru a obține avantaje financiare. Deși nu are resurse tehnice avansate, cunoașterea "
                "sistemului din interior îi poate oferi un avantaj față de un atacator extern."
            ),
            (
                "Clienții devin adversari când încearcă să manipuleze servicii sau să evite plăți. Nu sunt "
                "neapărat experți tehnici, dar accesul lor legitim la sistem le permite să identifice și să "
                "exploateze vulnerabilități pe care un atacator extern nu le-ar vedea."
            )
        ]
    },

    "companie": {
        "roots": ["companie"],
        "text": [
            (
                "Companiile pot acționa ca adversari în contextul spionajului industrial sau al competiției "
                "economice. Dispun de resurse medii și urmăresc accesul la informații strategice, secrete "
                "comerciale sau avantaje competitive față de concurență."
            ),
            (
                "O companie adversară este o organizație care desfășoară atacuri cibernetice motivate economic. "
                "Resursele lor sunt mai mari decât ale unui hacker individual, iar obiectivele vizează de obicei "
                "informații confidențiale sau perturbarea concurenței."
            ),
            (
                "În rolul de adversar, o companie urmărește câștiguri economice prin mijloace neloiale, inclusiv "
                "spionaj industrial sau sabotaj. Dispun de resurse tehnice medii și pot angaja specialiști pentru "
                "a desfășura atacuri țintite împotriva competitorilor."
            )
        ]
    },

    "crima organizata": {
        "roots": ["crima organizata"],
        "text": [
            (
                "Grupările de crimă organizată sunt adversari motivați în principal de profit financiar. Operează "
                "coordonat, cu resurse variabile, și pot desfășura atacuri planificate precum fraude bancare, "
                "ransomware sau furtul de date personale."
            ),
            (
                "Crima organizată reprezintă unul dintre cei mai periculoși adversari în spațiul cibernetic. "
                "Grupările sunt bine coordonate, au acces la resurse financiare semnificative și vizează în "
                "principal câștiguri monetare prin atacuri sofisticate și planificate."
            ),
            (
                "Grupările criminale organizate atacă sisteme informatice pentru profit. Spre deosebire de "
                "hackerii individuali, acestea operează ca organizații structurate, cu roluri bine definite și "
                "resurse considerabile, ceea ce le face mult mai eficiente și greu de oprit."
            )
        ]
    },

    "terorist": {
        "roots": ["terorist"],
        "text": [
            (
                "Teroriștii pot deține resurse financiare semnificative și sunt motivați de obiective politice, "
                "ideologice sau religioase. Atacurile lor cibernetice urmăresc destabilizarea strategică a "
                "infrastructurilor critice sau crearea de panică."
            ),
            (
                "Un adversar terorist nu urmărește câștig financiar, ci destabilizarea unui sistem sau a unei "
                "societăți. Pot viza infrastructuri critice precum rețele electrice, sisteme bancare sau servicii "
                "guvernamentale, cu scopul de a provoca haos și panică la scară largă."
            ),
            (
                "Teroriștii reprezintă adversari motivați ideologic sau politic. Resursele lor pot fi "
                "considerabile, iar obiectivele vizează de obicei sisteme de importanță strategică. Atacurile lor "
                "sunt gândite să producă impact maxim asupra populației sau instituțiilor statului."
            )
        ]
    },

    "guvern": {
        "roots": ["guvern", "stat"],
        "text": [
            (
                "Guvernele reprezintă adversarii cu cele mai ridicate resurse financiare și computaționale. "
                "Acționează în baza unor interese strategice sau de securitate națională și dispun de echipe "
                "specializate și infrastructuri dedicate atacurilor cibernetice."
            ),
            (
                "Un stat adversar este cel mai puternic tip de adversar din spațiul cibernetic. Dispune de "
                "resurse practic nelimitate, expertiză de vârf și capacitatea de a desfășura atacuri sofisticate "
                "pe termen lung, greu de detectat și de contracarat."
            ),
            (
                "Guvernele acționează ca adversari atunci când urmăresc obiective de securitate națională, "
                "spionaj sau sabotaj strategic. Spre deosebire de alți adversari, au acces la cele mai avansate "
                "tehnologii și pot menține atacuri persistente pe perioade îndelungate."
            )
        ]
    },

    "insider": {
        "roots": ["insider", "angajat"],
        "text": [
            (
                "Insiderii sunt persoane din interiorul unei organizații cu acces legitim la sisteme și date. "
                "Motivația lor poate fi financiară, dar și personală, cum ar fi răzbunarea sau nemulțumirile față "
                "de angajator. Sunt periculoși tocmai pentru că au deja acces și știu cum funcționează sistemul."
            ),
            (
                "Un insider adversar este un angajat sau colaborator care folosește accesul legitim pentru a "
                "compromite securitatea organizației. Poate fi motivat de bani, frustrări personale sau presiuni "
                "externe. Detectarea lor este mai dificilă decât a atacatorilor externi."
            ),
            (
                "Insiderii sunt considerați unul dintre cele mai greu de combătut tipuri de adversari, deoarece "
                "au deja acces autorizat la resursele organizației. O persoană din interior poate provoca daune "
                "semnificative fără să ridice imediat suspiciuni, tocmai pentru că acțiunile sale par normale din "
                "exterior."
            )
        ]
    },

    "atac pasiv": {
        "roots": ["atac pasiv", "interceptare pasiv", "monitorizare pasiv"],
        "text": [
            (
                "Un atac pasiv constă în monitorizarea sau interceptarea comunicațiilor fără a modifica datele "
                "sau funcționarea sistemului. Scopul principal este obținerea de informații.\n"
                "Exemple: interceptarea comunicațiilor (eavesdropping) și analiza traficului."
            ),
            (
                "Un atacator pasiv nu intervine asupra datelor — el doar ascultă și observă. Gândește-te la "
                "cineva care interceptează o conversație telefonică fără să spună nimic: nu modifică nimic, dar "
                "obține informații valoroase. Atacurile pasive sunt greu de detectat tocmai pentru că nu lasă "
                "urme vizibile în sistem."
            ),
            (
                "Atacurile pasive vizează confidențialitatea datelor, fără a perturba funcționarea sistemului. Un "
                "atacator pasiv poate intercepta mesaje transmise printr-o rețea nesecurizată sau poate analiza "
                "tiparele de trafic pentru a deduce informații sensibile, chiar dacă mesajele sunt criptate. "
                "Exemple tipice sunt eavesdropping-ul și analiza traficului."
            )
        ]
    },

    "atac activ": {
        "roots": ["atac activ", "modificare mesaj", "perturbarea sistemului"],
        "text": [
            (
                "Un atac activ implică modificarea datelor, perturbarea funcționării sistemului sau generarea de "
                "mesaje false. Scopul este alterarea integrității sau disponibilității sistemului.\n"
                "Exemple: modificarea mesajelor, impersonarea, atacurile de tip replay și atacurile de tip "
                "denial-of-service (DoS)."
            ),
            (
                "Spre deosebire de atacurile pasive, un atac activ intervine direct asupra datelor sau "
                "sistemului. Atacatorul poate modifica mesaje în tranzit, poate impersona un utilizator legitim "
                "sau poate bloca accesul la servicii printr-un atac DoS. Atacurile active sunt mai ușor de "
                "detectat decât cele pasive, dar pot cauza daune mult mai mari."
            ),
            (
                "Un atacator activ nu se mulțumește să observe — el acționează. Poate intercepta un mesaj și îl "
                "modifică înainte să ajungă la destinatar, poate retrimite un mesaj vechi pentru a păcăli "
                "sistemul (atac replay) sau poate bloca complet accesul la un serviciu. Atacurile active vizează "
                "integritatea, disponibilitatea și autenticitatea datelor."
            )
        ]
    },

    "atac": {
        "roots": ["atac"],
        "text": [
            (
                "Un atac reprezintă orice acțiune intenționată prin care un adversar încearcă să compromită "
                "securitatea unui sistem, afectând confidențialitatea, integritatea sau disponibilitatea "
                "informațiilor ori serviciilor."
            ),
            (
                "În securitate informatică, un atac este o tentativă deliberată de a exploata vulnerabilitățile "
                "unui sistem pentru a obține acces neautorizat, a fura date sau a perturba funcționarea normală a "
                "serviciilor."
            ),
            (
                "Un atac cibernetic este orice acțiune prin care un adversar încearcă să afecteze un sistem "
                "informatic. Atacurile pot viza confidențialitatea datelor (furtul de informații), integritatea "
                "lor (modificarea neautorizată) sau disponibilitatea serviciilor (blocarea accesului)."
            )
        ]
    },

    "obiectivele securitatii": {
        "roots": ["obiectiv", "piloni securit"],
        "text": [
            (
                "În domeniul securității informației, principalele categorii recunoscute sunt:\n"
                "1. Confidențialitatea (Confidentiality) - prevenirea accesului neautorizat la date.\n"
                "2. Integritatea (Integrity) - asigurarea că datele nu au fost modificate fără autorizare.\n"
                "3. Disponibilitatea (Availability) - accesul la date atunci când este necesar.\n"
                "4. Intimitatea (Privacy) - protecția informațiilor personale.\n"
                "5. Autentificarea (Authentication) - confirmarea identității entităților și mesajelor.\n"
                "6. Non-repudierea (Non-repudiation) - prevenirea negării unor acțiuni de către entități."
            ),
            (
                "Securitatea informației se bazează pe șase obiective principale, fiecare acoperind un aspect "
                "diferit al protecției datelor:\n"
                "1. Confidențialitatea – doar persoanele autorizate pot accesa informațiile.\n"
                "2. Integritatea – datele nu pot fi modificate fără autorizare.\n"
                "3. Disponibilitatea – informațiile sunt accesibile când este nevoie de ele.\n"
                "4. Intimitatea – datele personale sunt protejate și controlate de deținător.\n"
                "5. Autentificarea – identitatea utilizatorilor și validitatea mesajelor sunt verificate.\n"
                "6. Non-repudierea – nimeni nu poate nega că a efectuat o acțiune sau a trimis un mesaj."
            ),
            (
                "Când vorbim despre securitatea unui sistem informatic, ne referim la șase proprietăți esențiale:\n"
                "1. Confidențialitate – informațiile sunt văzute doar de cei care au dreptul.\n"
                "2. Integritate – nimeni nu poate modifica datele fără să fie detectat.\n"
                "3. Disponibilitate – sistemul funcționează și datele sunt accesibile când e nevoie.\n"
                "4. Intimitate – datele personale sunt protejate împotriva utilizării neautorizate.\n"
                "5. Autentificare – poți verifica că un mesaj vine de la cine pretinde că vine.\n"
                "6. Non-repudiere – cel care a trimis un mesaj nu poate nega ulterior că l-a trimis."
            )
        ]
    },

    "confidentialitate": {
        "roots": ["confidential", "confidențial", "confidențialitat", "confidentialitat"],
        "text": [
            (
                "Confidențialitatea (Confidentiality) în criptografie înseamnă că informațiile pot fi accesate "
                "doar de părțile autorizate. Este un obiectiv clasic al securității informației, prezent în "
                "triada CIA. Aceasta previne divulgarea neautorizată și protejează datele sensibile."
            ),
            (
                "Confidențialitatea garantează că informațiile sunt vizibile doar pentru persoanele care au "
                "dreptul să le acceseze. Gândește-te la ea ca la un plic sigilat: doar destinatarul poate citi "
                "conținutul. Este unul dintre cele trei obiective ale triadei CIA și stă la baza oricărui sistem "
                "criptografic."
            ),
            (
                "Prin confidențialitate înțelegem că datele sunt protejate împotriva accesului neautorizat. "
                "Indiferent că vorbim despre un mesaj, un fișier sau o parolă, confidențialitatea asigură că "
                "nimeni din afara cercului autorizat nu poate citi informația. Este prezentă în triada CIA și "
                "reprezintă unul dintre cele mai importante obiective ale securității."
            )
        ]
    },

    "integritate": {
        "roots": ["integrit"],
        "text": [
            (
                "Integritatea (Integrity) garantează că informația nu a fost modificată sau alterată fără "
                "autorizare. Este un obiectiv clasic al securității informației, prezent în triada CIA. Astfel, "
                "destinatarul poate fi sigur că datele primite sunt autentice și complete."
            ),
            (
                "Integritatea se referă la protecția datelor împotriva modificărilor neautorizate. Dacă un mesaj "
                "este interceptat și modificat pe drum, un sistem cu integritate bună va detecta automat că ceva "
                "s-a schimbat. Este unul dintre pilonii triadei CIA."
            ),
            (
                "Când spunem că un sistem asigură integritatea datelor, înseamnă că informația ajunge la "
                "destinatar exact așa cum a fost trimisă, fără nicio modificare. Orice alterare, chiar și de un "
                "singur bit, poate fi detectată. Funcțiile hash sunt unul dintre mecanismele folosite pentru "
                "verificarea integrității."
            )
        ]
    },

    "disponibilitate": {
        "roots": ["disponibil", "availab"],
        "text": [
            (
                "Disponibilitatea (Availability) asigură că informațiile și resursele sunt accesibile atunci când "
                "sunt necesare. Este un obiectiv clasic al securității informației, prezent în triada CIA. Fără "
                "disponibilitate, chiar dacă datele sunt confidențiale și integre, ele nu pot fi utilizate la "
                "momentul potrivit."
            ),
            (
                "Disponibilitatea înseamnă că un sistem sau o informație este accesibilă atunci când utilizatorul "
                "autorizat are nevoie de ea. Un atac de tip DoS (Denial of Service), de exemplu, vizează tocmai "
                "disponibilitatea, blocând accesul la servicii. Este al treilea obiectiv al triadei CIA."
            ),
            (
                "Un sistem sigur nu înseamnă doar că datele sunt protejate, ci și că sunt accesibile când ai "
                "nevoie de ele. Disponibilitatea garantează că serviciile funcționează și că informațiile pot fi "
                "accesate de persoanele autorizate în orice moment. Fără disponibilitate, confidențialitatea și "
                "integritatea nu au nicio valoare practică."
            )
        ]
    },

    "privacy": {
        "roots": ["privacy", "intimitat", "privaci"],
        "text": [
            (
                "Intimitatea (Privacy) se referă la protecția informațiilor personale și la controlul asupra cine "
                "poate accesa sau folosi aceste date. Este un obiectiv clasic al securității informației, prezent "
                "în modelul PAIN. Este un obiectiv central în securitatea informației moderne."
            ),
            (
                "Intimitatea (Privacy) îți oferă controlul asupra datelor tale personale: cine le poate vedea, "
                "cine le poate folosi și în ce scop. Spre deosebire de confidențialitate, care protejează orice "
                "tip de date, intimitatea se concentrează specific pe informațiile personale. Este prezentă în "
                "modelul PAIN."
            ),
            (
                "Privacy sau intimitatea înseamnă că fiecare persoană are dreptul să controleze ce informații "
                "despre ea sunt colectate și cum sunt folosite. De exemplu, faptul că o aplicație nu îți poate "
                "accesa contactele fără permisiune este o formă de protejare a intimității. Este unul dintre "
                "obiectivele modelului PAIN."
            )
        ]
    },

    "autentificare": {
        "roots": ["autentific", "autenticitat"],
        "text": [
            (
                "Autentificarea (Authentication), cunoscută și sub denumirea de autenticitate (Authenticity), "
                "confirmă identitatea unei entități sau validitatea unui mesaj. Aceasta include verificarea "
                "identității entității pentru a confirma cine este principalul și autentificarea mesajului pentru "
                "a lega mesajul de entitatea care l-a creat. Este un obiectiv clasic al securității informației, "
                "prezent în modelul PAIN."
            ),
            (
                "Autentificarea răspunde la întrebarea: 'Ești cu adevărat cine pretinzi că ești?' Atunci când "
                "introduci o parolă sau folosești amprenta digitală pentru a-ți debloca telefonul, treci "
                "printr-un proces de autentificare. În criptografie, autentificarea se aplică atât identităților, "
                "cât și mesajelor, confirmând că un mesaj vine de la cine pretinde."
            ),
            (
                "Prin autentificare, un sistem verifică identitatea unui utilizator sau validitatea unui mesaj. "
                "Fără autentificare, oricine ar putea pretinde că este altcineva. Mecanisme precum parolele, "
                "certificatele digitale sau codurile MAC sunt folosite pentru a implementa autentificarea. Este "
                "prezentă în modelul PAIN alături de integritate, disponibilitate, intimitate și non-repudiere."
            )
        ]
    },

    "non-repudiere": {
        "roots": ["repudier", "nonrepudier"],
        "text": [
            (
                "Non-repudierea (Non-repudiation), cunoscută și sub denumirea de nerepudiere, previne ca o "
                "entitate să nege că a efectuat o acțiune sau a transmis un mesaj. Este un obiectiv clasic al "
                "securității informației, prezent în modelul PAIN. Aceasta oferă dovezi verificabile și protecție "
                "împotriva negării involuntare sau intenționate a acțiunilor."
            ),
            (
                "Non-repudierea garantează că, odată ce ai trimis un mesaj sau ai efectuat o acțiune, nu poți "
                "nega ulterior că ai făcut-o. Este similar cu o semnătură pe un contract: după ce ai semnat, nu "
                "poți pretinde că nu ai fost tu. În lumea digitală, semnăturile digitale asigură non-repudierea."
            ),
            (
                "Nerepudierea este proprietatea care face imposibilă negarea unei acțiuni efectuate. De exemplu, "
                "dacă ai semnat digital un document, sistemul poate dovedi oricând că semnătura îți aparține și "
                "că nu poți nega că ai autorizat acel document. Este un obiectiv esențial în tranzacțiile "
                "electronice și în securitatea juridică a comunicațiilor digitale."
            )
        ]
    },

    "triada cia": {
        "roots": ["triada cia", "triada c.i.a", "cia"],
        "text": [
            (
                "Triada CIA este un model clasic al securității informației care include trei obiective:\n"
                "1. Confidențialitate (Confidentiality) - datele pot fi accesate doar de entități autorizate.\n"
                "2. Integritate (Integrity) - informația nu a fost modificată fără autorizare.\n"
                "3. Disponibilitate (Availability) - datele sunt accesibile atunci când sunt necesare."
            ),
            (
                "Triada CIA reprezintă fundamentul securității informației, grupând trei proprietăți esențiale:\n"
                "1. Confidențialitate – protejează datele față de accesul neautorizat.\n"
                "2. Integritate – garantează că datele nu au fost modificate fără permisiune.\n"
                "3. Disponibilitate – asigură că datele pot fi accesate când este nevoie.\n"
                "Orice sistem de securitate bine proiectat urmărește să satisfacă simultan toate cele trei "
                "proprietăți."
            ),
            (
                "CIA nu este doar o agenție de informații — în securitate informatică, triada CIA descrie cele "
                "trei proprietăți pe care orice sistem sigur trebuie să le asigure:\n"
                "1. Confidențialitate – informațiile sunt văzute doar de cei autorizați.\n"
                "2. Integritate – datele nu pot fi modificate fără să fie detectat.\n"
                "3. Disponibilitate – sistemul funcționează și datele sunt accesibile când e nevoie.\n"
                "Compromiterea oricăreia dintre ele reprezintă o vulnerabilitate de securitate."
            )
        ]
    },

    "modelul pain": {
        "roots": ["pain", "modelu pain", "modelul pain"],
        "text": [
            (
                "Modelul PAIN este un alt cadru de securitate utilizat în criptografie:\n"
                "1. Privacy (Intimitate) - protecția informațiilor personale.\n"
                "2. Availability (Disponibilitate) - accesul la informații când este necesar.\n"
                "3. Authentication (Autentificare) - confirmarea identității entităților și mesajelor.\n"
                "4. Integrity (Integritate) - asigurarea că informațiile nu au fost modificate.\n"
                "5. Non-repudiation (Non-repudiere) - prevenirea negării unor acțiuni de către entități."
            ),
            (
                "Modelul PAIN extinde triada CIA cu două obiective suplimentare, oferind o imagine mai completă "
                "asupra securității informației:\n"
                "1. Privacy – protecția datelor personale.\n"
                "2. Availability – accesibilitatea informațiilor când este nevoie.\n"
                "3. Authentication – verificarea identității și validității mesajelor.\n"
                "4. Integrity – protecția împotriva modificărilor neautorizate.\n"
                "5. Non-repudiation – imposibilitatea negării acțiunilor efectuate."
            ),
            (
                "PAIN este un acronim care reunește cinci proprietăți esențiale ale securității:\n"
                "1. Privacy (Intimitate) – controlul asupra datelor personale.\n"
                "2. Availability (Disponibilitate) – accesul garantat la informații.\n"
                "3. Authentication (Autentificare) – confirmarea identității.\n"
                "4. Integrity (Integritate) – protecția împotriva alterărilor.\n"
                "5. Non-repudiation (Non-repudiere) – dovada acțiunilor efectuate.\n"
                "Față de triada CIA, modelul PAIN adaugă intimitatea și non-repudierea, acoperind astfel și "
                "aspectele legate de identitate și responsabilitate."
            )
        ]
    }
}

SYMMETRIC_KB = {
    "categorii de cifruri simetrice": {
        "roots": ["categor cifruri", "tipuri cifruri", "tipuri de cifruri", "clasificare cifruri"],
        "text": [
            (
                "Algoritmii simetrici sunt împărțiți în două categorii principale, în funcție de modul în care "
                "procesează datele:\n"
                "1. Cifruri pe blocuri (Block Ciphers) – mesajul este tăiat în bucăți de dimensiune fixă (de "
                "exemplu, 64 sau 128 de biți), iar fiecare bucată este criptată separat. Exemple: DES, AES.\n"
                "2. Cifruri pe flux (Stream Ciphers) – datele sunt criptate continuu, bit cu bit sau octet cu "
                "octet, folosind un flux de cheie generat în timp real. Exemple: RC4, ChaCha20."
            ),
            (
                "În criptografia simetrică, algoritmii se împart în două mari categorii:\n"
                "1. Block Ciphers – lucrează cu blocuri fixe de date. Mesajul este fragmentat, iar fiecare "
                "fragment trece prin același set de operații criptografice.\n"
                "2. Stream Ciphers – criptează datele pe măsură ce sosesc, câte un bit sau un octet, "
                "combinându-le cu un flux de cheie generat continuu."
            ),
            (
                "Există două moduri principale prin care algoritmii simetrici pot cripta date:\n"
                "1. Cifruri pe blocuri – împart mesajul în bucăți de mărime fixă și le criptează pe rând. Sunt "
                "folosite în majoritatea standardelor moderne, precum AES și DES.\n"
                "2. Cifruri pe flux – criptează datele în timp real, bit cu bit sau octet cu octet, fără să "
                "aștepte formarea unui bloc complet."
            )
        ]
    },

    "cifruri simetrice": {
        "roots": ["cifru simetri", "cifruri simetri", "symmetric cipher"],
        "text": [
            (
                "Cifrurile simetrice sunt algoritmi de criptare care folosesc aceeași cheie secretă atât pentru "
                "criptare, cât și pentru decriptare. Sunt rapide și eficiente, fiind folosite pe scară largă "
                "pentru protejarea datelor în tranzit sau la repaus."
            ),
            (
                "Un cifru simetric este un algoritm în care expeditorul și destinatarul folosesc aceeași cheie. "
                "Expeditorul criptează mesajul cu cheia, iar destinatarul îl decriptează cu aceeași cheie. "
                "Principala provocare este distribuirea în siguranță a cheii între cele două părți."
            ),
            (
                "Criptografia simetrică se bazează pe o singură cheie secretă, cunoscută doar de expeditor și "
                "destinatar. Aceeași cheie este folosită atât pentru a bloca informația (criptare), cât și pentru "
                "a o debloca (decriptare). Exemple cunoscute de algoritmi simetrici sunt AES, DES și 3DES."
            )
        ]
    },

    "block cipher": {
        "roots": ["block cipher", "bloc cipher", "block cypher", "cifru pe bloc", "cifru pe blocuri"],
        "text": [
            (
                "Un cifru pe blocuri (Block Cipher) este un algoritm simetric care împarte mesajul în bucăți de "
                "dimensiune fixă, numite blocuri, și le criptează pe rând folosind aceeași cheie secretă. "
                "Dimensiunea tipică a unui bloc este de 64 sau 128 de biți. Exemple: DES, AES."
            ),
            (
                "Gândește-te la un cifru pe blocuri ca la o mașinărie care procesează mesajul în bucăți egale. "
                "Fiecare bucată trece prin același set de operații matematice, folosind cheia secretă. Dacă "
                "mesajul nu se împarte exact în blocuri egale, se adaugă padding pentru a completa ultimul bloc."
            ),
            (
                "Un Block Cipher nu criptează mesajul tot odată, ci îl taie în fragmente de dimensiune fixă și le "
                "procesează pe fiecare în parte. Această abordare este folosită de cele mai populare standarde de "
                "criptare, inclusiv AES (128 biți per bloc) și DES (64 biți per bloc)."
            )
        ]
    },

    "stream cipher": {
        "roots": ["stream cipher", "stream cypher", "cifru pe flux", "cifru pe fluxuri"],
        "text": [
            (
                "Un cifru pe flux (Stream Cipher) criptează datele în mod continuu, bit cu bit sau octet cu "
                "octet. Generează un flux de cheie pseudo-aleatoriu (keystream) care este combinat cu mesajul "
                "prin operația XOR, producând textul cifrat."
            ),
            (
                "Spre deosebire de cifrurile pe blocuri, un stream cipher nu așteaptă să acumuleze un bloc întreg "
                "înainte să cripteze. Procesează datele pe măsură ce sosesc, ceea ce îl face mai rapid și mai "
                "potrivit pentru aplicații în timp real, precum comunicațiile audio sau video."
            ),
            (
                "Un cifru pe flux funcționează ca un robinet care produce continuu material de criptare. Fiecare "
                "bit sau octet din mesaj este combinat cu un bit sau octet din fluxul de cheie generat, rezultând "
                "textul cifrat. Această metodă este eficientă pentru date transmise în flux continuu."
            )
        ]
    },

    "aes": {
        "roots": ["aes", "advanced encryption standard"],
        "text": [
            (
                "AES (Advanced Encryption Standard) este cel mai utilizat algoritm de criptografie simetrică la "
                "nivel mondial. A fost ales ca standard global în urma unei competiții internaționale deschise și "
                "funcționează ca un cifru pe blocuri. Suportă chei de 128, 192 sau 256 de biți și este considerat "
                "extrem de sigur: nu există vulnerabilități cunoscute, iar un atac brute-force ar dura mai mult "
                "decât vârsta universului."
            ),
            (
                "AES, prescurtare de la Advanced Encryption Standard, este standardul mondial de criptare "
                "simetrică, adoptat după o competiție internațională în care au participat echipe de cercetători "
                "din toată lumea. Lucrează cu blocuri de 128 de biți și acceptă chei de 128, 192 sau 256 de biți. "
                "Este rapid, eficient și rezistent la toate atacurile analitice cunoscute, motiv pentru care este "
                "folosit peste tot: de la HTTPS la criptarea discurilor."
            ),
            (
                "Gândește-te la AES ca la standardul de aur al criptografiei simetrice moderne. Este folosit în "
                "aproape orice aplicație care necesită criptare: browsere web, aplicații de mesagerie, sisteme de "
                "stocare și multe altele. Suportă trei lungimi de cheie (128, 192 și 256 de biți), oferind "
                "flexibilitate între viteză și securitate, fără compromisuri semnificative la oricare dintre "
                "variante."
            )
        ]
    },

    "3des": {
        "roots": ["3des", "triple des"],
        "text": [
            (
                "3DES (Triple Data Encryption Standard) este o variantă îmbunătățită a algoritmului DES, "
                "recomandată de NIST în 1999 ca soluție de tranziție pentru sistemele care foloseau deja DES. "
                "Aplică algoritmul DES de trei ori consecutiv, ceea ce îl face mai sigur decât predecesorul său, "
                "dar și de trei ori mai lent. Din cauza blocului mic de 64 de biți, a fost înlocuit treptat de "
                "AES."
            ),
            (
                "3DES a apărut ca răspuns la vulnerabilitățile DES, aplicând același algoritm de trei ori pentru "
                "a crește securitatea. Deși rezistă atacurilor brute-force, are dezavantaje clare: este lent, mai "
                "ales în implementările software, și păstrează dimensiunea redusă a blocului de 64 de biți. "
                "Astăzi este considerat un algoritm legacy, recomandat doar pentru compatibilitate cu sisteme "
                "vechi."
            ),
            (
                "Imaginează-ți că DES era o încuietoare slabă. 3DES a fost soluția de a pune trei încuietori în "
                "loc de una. Funcționează, dar e lent și incomod. A servit ca punte între DES și AES, permițând "
                "organizațiilor să-și actualizeze treptat infrastructura. În prezent, este depășit și nu mai este "
                "recomandat pentru aplicații noi."
            )
        ]
    },

    "des": {
        "roots": ["des", "data encryption standard"],
        "text": [
            (
                "DES (Data Encryption Standard) a fost standardul federal de criptare simetrică adoptat în 1977, "
                "bazat pe cifrul Lucifer creat de IBM. Folosește o structură de tip Feistel și procesează blocuri "
                "de 64 de biți. Principala sa slăbiciune este cheia de doar 56 de biți, care îl face vulnerabil "
                "la atacuri brute-force cu tehnologia modernă. A fost înlocuit oficial de AES în 2001."
            ),
            (
                "DES a dominat criptografia simetrică timp de peste două decenii, dar cheia sa de 56 de biți s-a "
                "dovedit insuficientă pe măsură ce puterea de calcul a crescut. Un atac brute-force care ar fi "
                "durat ani întregi în 1977 poate fi realizat acum în ore. Din acest motiv, DES este considerat "
                "astăzi nesigur și nu mai este recomandat pentru nicio aplicație nouă."
            ),
            (
                "Gândește-te la DES ca la prima generație de standarde de criptare moderne. A fost revoluționar "
                "la lansare în 1977, dar cheia sa scurtă de 56 de biți a devenit o problemă serioasă odată cu "
                "avansul tehnologic. Astăzi este studiat mai ales din perspectivă istorică și educațională, "
                "deoarece structura sa Feistel a influențat profund designul algoritmilor moderni."
            )
        ]
    },

    "evolutia algoritmilor simetrici": {
        "roots": ["evolutia algoritmilor", "evolutie algoritmi", "istoria algoritmilor", "istoric algoritmi", "tranzitie des", "tranzitie aes", "de la des la aes", "la aes de la des", "s-a ajuns la aes", "cum au evoluat", "cum a evoluat", "progresul algoritmilor", "dezvoltarea algoritmilor", "ce fel de evolutie", "poveste algoritmi", "povestea algoritmilor", "istoricul algoritmilor simetrici", "s-au schimbat", "schimbarea algoritmilor", "cronologie", "cronologia", "ce s-a intamplat", "de ce s-a renuntat", "algoritmi vechi", "istoria cifrurilor simetrice", "standarde de criptare", "inlocuirea algoritmilor", "de ce a fost inlocuit", "inlocuit de", "a fost inlocuit", "de ce s-a renuntat la", "renuntat la algoritmi", "a luat locul", "de ce des", "de ce aes", "povestea criptografiei simetrice"],
        "text": [
            (
                "Evoluția algoritmilor simetrici a fost determinată de creșterea puterii computaționale. DES, "
                "adoptat în 1977, folosea o cheie de 56 de biți — suficientă atunci, dar vulnerabilă azi. 3DES a "
                "apărut în 1999 ca soluție temporară, aplicând DES de trei ori pentru mai multă securitate, dar "
                "rămânând lent și cu un bloc mic de 64 de biți. AES a rezolvat toate aceste probleme, devenind "
                "standardul global cu chei de până la 256 de biți și performanță superioară atât în hardware, cât "
                "și în software."
            ),
            (
                "Istoria criptografiei simetrice moderne este o cursă continuă între securitate și puterea de "
                "calcul. DES a dominat două decenii, dar cheia sa scurtă l-a făcut vulnerabil la atacuri "
                "brute-force. 3DES a prelungit viața infrastructurii bazate pe DES prin triplarea procesului de "
                "criptare, rămânând totuși ineficient. AES a venit cu o arhitectură complet nouă, chei mai lungi "
                "și performanță optimizată, devenind standardul de facto al criptografiei moderne."
            ),
            (
                "Tranziția DES → 3DES → AES ilustrează cum standardele criptografice trebuie să evolueze odată cu "
                "tehnologia. DES a fost compromis de cheia sa de 56 de biți, prea scurtă pentru calculatoarele "
                "moderne. 3DES a fost o soluție de avarie — funcțională, dar lentă și limitată. AES, standardizat "
                "în 2001 după o competiție internațională, a adus chei de 128, 192 și 256 de biți și o "
                "arhitectură gândită pentru deceniile următoare."
            )
        ]
    },

    "otp": {
        "roots": ["otp", "one-time pad", "one time pad", "one-time-pad", "onetimepad", "one-time padd", "one time padd", "otp-ul", "otpul", "one-timee pad", "one-tme pad"],
        "text": [
            (
                "One-Time Pad (OTP) este un cifru de flux necondiționat sigur, care criptează mesajul prin "
                "operația XOR dintre biții mesajului și o cheie secretă. Cheia trebuie să fie generată aleatoriu, "
                "să aibă aceeași lungime ca mesajul și să fie folosită o singură dată. Datorită acestor "
                "proprietăți, OTP oferă securitate perfectă — un atacator nu poate deduce nicio informație despre "
                "mesaj chiar și cu resurse infinite. Dezavantajul major este necesitatea unei chei imense, direct "
                "proporțională cu mesajul, ceea ce îl face impractical în aplicații reale."
            ),
            (
                "One-Time Pad (OTP) este un algoritm de criptare simetrică de tip stream cipher, considerat "
                "necondiționat sigur. Funcționează aplicând operația XOR între mesajul în clar (plaintext) și o "
                "cheie secretă care trebuie să fie complet aleatoare, de aceeași lungime cu mesajul și utilizată "
                "o singură dată. Aceste condiții garantează securitatea perfectă, făcând imposibilă orice "
                "deducție despre mesaj chiar și pentru un atacator cu resurse de calcul nelimitate. În practică "
                "însă, OTP este greu de utilizat deoarece necesită o cheie la fel de lungă ca mesajul criptat."
            ),
            (
                "Cifrul One-Time Pad (OTP) reprezintă singurul algoritm criptografic dovedit necondiționat sigur. "
                "Operația de bază este XOR între biții mesajului și cei ai cheii secrete, iar securitatea sa "
                "perfectă este garantată de trei condiții stricte: cheia să fie aleatoare, să aibă lungimea egală "
                "cu mesajul și să nu fie refolosită niciodată. Spre deosebire de algoritmii moderni precum AES "
                "sau DES, OTP nu poate fi spart nici cu resurse infinite, însă această proprietate vine cu un "
                "cost practic semnificativ — gestionarea unei chei imense pentru fiecare mesaj."
            )
        ]
    },

    "confuzie": {
        "roots": ["confuzie", "confuzia", "confuziei", "confzie", "confuize"],
        "text": [
            (
                "Confuzia este un principiu de criptare introdus de Claude Shannon, al cărui scop este să ascundă "
                "orice legătură dintre cheie și textul criptat. Practic, chiar dacă un atacator vede textul "
                "criptat, nu poate deduce nimic despre cheia folosită. În AES, confuzia se realizează prin "
                "S-boxes — tabele de substituție care înlocuiesc fiecare octet al mesajului cu un alt octet, "
                "făcând textul criptat imposibil de analizat. Fără confuzie, un atacator ar putea studia textul "
                "criptat și să deducă treptat cheia secretă."
            ),
            (
                "Imaginează-ți că vrei să ascunzi o cheie într-un mesaj criptat — confuzia este exact mecanismul "
                "care face asta imposibil de detectat. Introdusă de Claude Shannon, confuzia amestecă relația "
                "dintre cheie și textul criptat astfel încât nimeni din exterior să nu poată face legătura dintre "
                "ele. În AES, acest lucru se realizează prin S-boxes, care funcționează ca niște tabele de "
                "substituție — fiecare octet al mesajului este înlocuit cu altul după o regulă fixă, dar "
                "imposibil de ghicit fără cheie. Rolul confuziei este să blocheze atacurile analitice care "
                "încearcă să spargă cifrul studiind textul criptat."
            ),
            (
                "Confuzia, concept formulat de Claude Shannon, are un singur scop: să facă imposibilă orice "
                "legătură vizibilă între cheia secretă și textul criptat. Cu alte cuvinte, chiar dacă un atacator "
                "colectează sute de mesaje criptate, nu poate deduce nimic despre cheie. În practică, AES "
                "implementează confuzia prin stratul de S-boxes — un set de tabele care substituie fiecare octet "
                "al mesajului cu un altul. Această substituție este cea care protejează algoritmul împotriva "
                "atacurilor analitice, unde atacatorul încearcă să găsească tipare în textul criptat."
            )
        ]
    },

    "difuzie": {
        "roots": ["difuzie", "difuzia", "difuziei", "diffuzie", "difuize"],
        "text": [
            (
                "Difuzia este un concept fundamental introdus de Claude Shannon care are rolul de a împrăștia "
                "influența fiecărui bit din textul clar asupra cât mai multor biți din textul cifrat. Practic, "
                "dacă schimbăm o singură literă sau cifră în mesajul original, difuzia asigură că acest lucru "
                "provoacă schimbări imprevizibile în mai multe locuri ale mesajului criptat. În standardul modern "
                "AES, acest lucru se realizează prin operații precum ShiftRows, care mută rândurile tabelului, și "
                "MixColumns, care amestecă valorile pe coloane, acționând ca niște permutări complexe. Acest "
                "mecanism este esențial pentru a ascunde complet modelele statistice ale limbajului original, "
                "prevenind astfel atacurile de tip analiză a frecvenței literelor. De aceea, în algoritmii "
                "moderni, difuzia este întotdeauna folosită împreună cu confuzia pentru a garanta securitatea "
                "completă."
            ),
            (
                "În criptografie, difuzia este o tehnică menită să ascundă legătura directă dintre textul "
                "original și cel criptat prin răspândirea datelor. Gândită de Claude Shannon, difuzia forțează ca "
                "fiecare parte a textului cifrat să depindă de mai multe părți ale textului clar, transformând o "
                "mică modificare a mesajului inițial într-o schimbare majoră și aparent aleatorie în mesajul "
                "criptat. Implementarea practică în AES se face prin permutări, unde operațiile ShiftRows și "
                "MixColumns amestecă biții între ei pe parcursul mai multor runde de criptare. Importanța sa "
                "constă în eliminarea statisticilor previzibile, blocând eficient atacurile bazate pe "
                "recunoașterea frecvenței caracterelor sau a tiparelor lingvistice. De aceea, în algoritmii "
                "moderni, difuzia este întotdeauna folosită împreună cu confuzia pentru a garanta securitatea "
                "completă."
            ),
            (
                "Difuzia reprezintă strategia criptografică introdusă de Claude Shannon prin care o mică "
                "schimbare în textul original provoacă schimbări masive și imprevizibile în textul criptat. "
                "Practic, modificarea unui singur caracter din mesaj face ca rezultatul criptat să arate complet "
                "diferit, fără nicio legătură vizibilă cu varianta anterioară. În AES, acest efect este "
                "implementat prin permutări de date, utilizând pași precum ShiftRows și MixColumns, care "
                "rearanjează și combină biții de-a lungul rundelor de criptare. Difuzia este vitală deoarece "
                "previne atacurile de tip analiză a frecvenței, făcând imposibilă deducerea mesajului original "
                "prin observarea unor tipare repetitive. De aceea, în algoritmii moderni, difuzia este "
                "întotdeauna folosită împreună cu confuzia pentru a garanta securitatea completă."
            )
        ]
    },

    "confuzie și difuzie": {
        "roots": ["shannon", "claude shannon", "principiile shannon", "principii shannon", "mecanisme shannon", "doua principii", "doua mecanisme"],
        "text": [
            (
                "Confuzia și difuzia sunt cele două principii fundamentale ale criptografiei moderne, introduse "
                "de Claude Shannon. Deși lucrează împreună, au roluri distincte: confuzia ascunde relația dintre "
                "cheie și textul criptat, în timp ce difuzia împrăștie influența fiecărui bit din textul original "
                "asupra textului criptat. În AES, confuzia se realizează prin S-boxes — tabele de substituție — "
                "iar difuzia prin ShiftRows și MixColumns — operații de permutare. Confuzia blochează atacurile "
                "analitice, difuzia blochează analiza frecvenței. Niciuna nu este suficientă singură — doar "
                "combinația lor garantează securitatea completă."
            ),
            (
                "Confuzia și difuzia sunt complementare: confuzia protejează cheia, difuzia protejează mesajul. "
                "Introduse de Claude Shannon, cele două principii rezolvă probleme diferite — confuzia face "
                "imposibilă deducerea cheii din textul criptat, iar difuzia face imposibilă identificarea "
                "tiparelor din textul original. Practic, în AES: confuzia e implementată prin substituție cu "
                "S-boxes, difuzia prin permutări cu ShiftRows și MixColumns. Un cifru fără confuzie poate fi "
                "spart analizând relația cheie-ciphertext, unul fără difuzie poate fi spart prin analiza "
                "frecvenței caracterelor. De aceea algoritmii moderni le folosesc pe ambele simultan."
            ),
            (
                "Claude Shannon a identificat două mecanisme esențiale pentru un cifru puternic: confuzia și "
                "difuzia. Confuzia complică relația dintre cheie și textul criptat — implementată în AES prin "
                "S-boxes care substituie fiecare octet cu altul. Difuzia răspândește influența fiecărui bit din "
                "mesajul original în textul criptat — implementată în AES prin ShiftRows și MixColumns. Pe scurt: "
                "confuzia ascunde cheia, difuzia ascunde mesajul. Împreună, fac textul criptat imposibil de "
                "analizat."
            )
        ]
    },

    "rețea feistel": {
        "roots": ["feistel", "fesitel", "faistel", "rețele feistel", "retele feistel", "reteaua feistel"],
        "text": [
            (
                "Rețeaua Feistel este o structură de proiectare inteligentă, utilizată pentru a construi cifruri "
                "pe blocuri, cum este faimosul algoritm DES, concepută de Horst Feistel. Ideea centrală este să "
                "împărțim blocul de date în două jumătăți egale și să procesăm una dintre ele într-o serie de "
                "runde succesive, folosind funcții matematice și chei secundare. În fiecare rundă, jumătatea care "
                "nu este procesată trece direct la următoarea etapă, în timp ce cealaltă jumătate este amestecată "
                "cu rezultatul funcției aplicate primei jumătăți. Un avantaj major al acestei structuri este că "
                "procesul de decriptare folosește exact același circuit ca cel de criptare, pur și simplu "
                "aplicând subcheile în ordine inversă, ceea ce simplifică enorm construcția dispozitivelor "
                "hardware."
            ),
            (
                "O rețea Feistel reprezintă un model de cifrare pe blocuri, conceput de Horst Feistel, în care "
                "datele sunt divizate în două jumătăți ce „dansează” una în jurul celeilalte de-a lungul mai "
                "multor runde. În fiecare rundă, o jumătate este transformată printr-o funcție complexă, iar apoi "
                "rezultatul este combinat cu cealaltă jumătate prin operații de tip XOR. Această tehnică a fost "
                "baza standardului american DES și a inspirat numeroase alte cifruri moderne.Importanța ei "
                "practică este dată de simetria perfectă: deoarece structura este reversibilă prin design, pentru "
                "a decripta mesajul nu ai nevoie de un echipament diferit, ci doar de același algoritm rulat în "
                "ordine inversă a cheilor."
            ),
            (
                "Structura de rețea Feistel, concepută de Horst Feistel, este un șablon pentru algoritmii de "
                "criptare prin care un bloc de date este separat în două jumătăți egale. În fiecare rundă, una "
                "dintre jumătăți este transformată printr-o funcție matematică, iar rezultatul este combinat cu "
                "cealaltă jumătate prin operația XOR. Apoi cele două jumătăți sunt interschimbate pentru runda "
                "următoare — procesul repetându-se de mai multe ori. Această metodă stă la baza algoritmului DES "
                "și este extrem de valoroasă în practică deoarece decriptarea folosește același mecanism ca "
                "criptarea, inversând doar ordinea cheilor — ceea ce simplifică implementarea în hardware și "
                "software."
            )
        ]
    },

    "cbc": {
        "roots": ["cbc", "cipher block chaining", "block chaining"],
        "text": [
            (
                "Cipher Block Chaining (CBC) este o tehnică prin care fiecare bloc de date este înlănțuit de cel "
                "anterior în timpul procesului de criptare pentru a preveni recunoașterea tiparelor. Funcționarea "
                "sa implică combinarea fiecărui bloc de plaintext prin operația XOR cu rezultatul cifrat al "
                "blocului anterior, începând procesul cu un Vector de Inițializare (IV) unic pentru a asigura "
                "aleatoriul primei operații. Acest mod oferă un avantaj major prin eliminarea repetițiilor "
                "statistice prezente în mesajul original, însă limitează viteza procesării deoarece blocurile "
                "trebuie criptate secvențial, nu simultan. O limitare notabilă este sensibilitatea ridicată la "
                "erori, unde deteriorarea unui bloc de text cifrat afectează decriptarea blocului curent și a "
                "celui următor."
            ),
            (
                "În modul CBC, securitatea cifrării pe blocuri este îmbunătățită prin introducerea unei "
                "dependențe între blocurile de date succesive, utilizând un Vector de Inițializare (IV) pentru a "
                "personaliza prima operație. Fiecare bloc de text clar este supus unei operații XOR cu blocul "
                "cifrat anterior înainte de a fi transformat, transformând mesajul într-o succesiune de date "
                "aparent aleatorii. Principalul atu este rezistența la atacurile bazate pe analiză statistică, "
                "fiind mult mai sigur decât modurile simple de operare. Totuși, acest beneficiu vine cu prețul "
                "incapacității de a cripta blocurile în paralel, ceea ce poate reduce performanța în sisteme de "
                "mare viteză, și cu vulnerabilitatea propagării erorilor, unde coruperea unui singur bit poate "
                "distruge integritatea întregului bloc descifrat."
            ),
            (
                "Modul de operare CBC funcționează precum o reacție în lanț în care fiecare piesă a mesajului "
                "cifrat depinde de ecoul piesei anterioare. Mai exact, pentru a cripta un bloc de date, acesta "
                "este amestecat printr-o operație XOR cu rezultatul cifrării blocului dinainte, folosind un IV "
                "pentru a seta punctul de plecare pentru primul bloc. Această metodă este superioară deoarece "
                "împiedică un atacator să identifice secvențe repetitive în datele criptate, ceea ce ar fi "
                "posibil în alte moduri de operare. Totuși, metoda nu este perfectă: nu permite criptarea "
                "simultană a mai multor blocuri și, dacă un bloc de date cifrate este alterat, recuperarea "
                "informațiilor din blocurile adiacente devine problematică."
            )
        ]
    },

    "ecb": {
        "roots": ["ecb", "electronic codebook", "electronic code book"],
        "text": [
            (
                "Modul Electronic Codebook (ECB) este cea mai simplă metodă de utilizare a unui cifru pe blocuri, "
                "în care fiecare bloc de text clar este criptat complet independent, folosind aceeași cheie "
                "secretă. Această independență înseamnă că nu există nicio legătură între blocurile de date, ceea "
                "ce permite paralelizarea eficientă a procesului de criptare și decriptare. Totuși, ECB prezintă "
                "o vulnerabilitate critică majoră: deoarece blocurile identice de la intrare produc blocuri "
                "identice la ieșire, acesta conservă tiparele statistice ale mesajului original. Din această "
                "cauză, ECB este considerat nesigur pentru majoritatea aplicațiilor practice, deoarece un "
                "atacator poate deduce ușor structura sau conținutul datelor fără a avea nevoie de cheie."
            ),
            (
                "Electronic Codebook (ECB) reprezintă un mod de operare în care un mesaj este împărțit în blocuri "
                "fixe, fiecare fiind transformat în text cifrat izolat de celelalte. Această izolare oferă "
                "avantajul unei viteze mari de procesare prin paralelizare, însă constituie și principala sa "
                "slăbiciune de securitate. Problema fundamentală este că ECB nu maschează redundanța sau "
                "structura mesajului, permițând conservarea tiparelor din textul clar în textul cifrat. Din cauza "
                "acestei expuneri a caracteristicilor statistice, ECB nu este recomandat pentru criptarea "
                "mesajelor care conțin structuri previzibile, fiind vulnerabil la atacuri care exploatează "
                "observarea acestor tipare repetitive."
            ),
            (
                "În modul ECB (Electronic Codebook), fiecare bloc de date este tratat ca o entitate separată, "
                "fiind criptat direct cu algoritmul ales și aceeași cheie, fără nicio interdependență între ele. "
                "Deși acest design simplu este extrem de rapid și ușor de implementat hardware sau software, el "
                "eșuează în a oferi o securitate robustă deoarece nu introduce niciun element de aleatoriu între "
                "blocuri. Rezultatul direct este că informațiile structurate sau repetitive din textul original "
                "rămân vizibile în format cifrat sub formă de tipare statistice. Prin urmare, limitările sale "
                "practice sunt severe, fiind utilizat doar în scenarii foarte specifice, deoarece expune "
                "conținutul mesajului la analize ce pot dezvălui informații prețioase."
            )
        ]
    }
}

HASH_KB = {
    "proprietati_hash": {
        "roots": ["proprietati", "proprietăți", "proprietatile", "proprietățile", "caracteristici", "caracteristicile", "atribute", "atributele", "trasaturi", "trăsături", "trasaturile", "trăsăturile"],
        "text": [
            (
                "Funcțiile hash au următoarele proprietăți:\n"
                "1. Acceptă mesaje de dimensiune arbitrară – pot fi aplicate pe date de orice lungime.\n"
                "2. Au ieșire de lungime fixă – produc întotdeauna un hash de dimensiune constantă.\n"
                "3. Sunt eficiente – pot fi calculate relativ rapid.\n"
                "4. Rezistență la preimagine (preimage resistance) – este imposibil să găsești input-ul inițial "
                "dintr-un hash dat.\n"
                "5. Rezistență la a doua preimagine (second preimage resistance) – dat un input, este imposibil "
                "să găsești alt input cu același hash.\n"
                "6. Rezistență la coliziuni (collision resistance) – este imposibil să găsești două input-uri "
                "diferite care produc același hash.\n"
                "7. Efect avalanșă (avalanche effect) – o mică schimbare în input, chiar și de un singur bit, "
                "produce o schimbare semnificativă și impredictibilă în valoarea hash rezultată."
            ),
            (
                "O funcție hash bună respectă câteva reguli de bază:\n"
                "1. Poate primi orice mesaj, indiferent cât de lung sau scurt este.\n"
                "2. Rezultatul (hash-ul) are mereu aceeași lungime, oricât de mare ar fi mesajul inițial.\n"
                "3. Calculul se face rapid, fără resurse mari.\n"
                "4. Nu poți afla mesajul original doar uitându-te la hash – e un proces într-un singur sens.\n"
                "5. Dacă ai un mesaj și hash-ul lui, e practic imposibil să găsești un alt mesaj care să dea "
                "exact același hash.\n"
                "6. În general, e imposibil să găsești două mesaje diferite, oarecare, care produc același hash.\n"
                "7. Chiar și o singură literă schimbată în mesaj duce la un hash complet diferit, fără nicio "
                "asemănare cu cel inițial."
            ),
            (
                "Pe scurt, ce face o funcție hash sigură:\n"
                "1. Funcționează pe orice tip și mărime de date de la intrare.\n"
                "2. Returnează mereu un rezultat de aceeași dimensiune, indiferent de mărimea inputului.\n"
                "3. E rapidă – nu cere putere mare de procesare.\n"
                "4. Nu se poate \"inversa\" – din hash nu reconstruiești mesajul original.\n"
                "5. Pentru un mesaj dat, nu poți inventa un al doilea mesaj care să producă același hash.\n"
                "6. Nici la întâmplare nu poți găsi două mesaje cu hash identic – probabilitatea e practic zero.\n"
                "7. Orice modificare minimă a mesajului (un singur caracter) schimbă complet hash-ul rezultat, "
                "fără tipar vizibil."
            )
        ]
    },

    "aplicatii_hash": {
        "roots": ["aplicatii", "aplicații", "aplicatiile", "aplicațiile", "utilizare", "utilizat", "folosire", "folosesc", "folosim", "folosit", "unde se foloseste", "utilizeaza", "utilizează"],
        "text": [
            (
                "Funcțiile hash au numeroase aplicații practice în criptografie:\n"
                "1. Verificarea integrității mesajelor – ajută la detectarea oricărei schimbări într-un fișier "
                "sau mesaj. Dacă cineva modifică, șterge sau adaugă ceva la datele originale, hash-ul rezultat va "
                "fi diferit, semnalând că informația a fost alterată.\n"
                "2. Semnături digitale – în loc să cripteze întregul mesaj, sistemul criptează doar hash-ul "
                "acestuia cu cheia privată a expeditorului. Oricine are cheia publică poate verifica astfel că "
                "mesajul nu a fost modificat, fără ca un atacator să poată falsifica semnătura fără cheia "
                "privată.\n"
                "3. Stocarea parolelor – sistemele nu salvează parola în clar, ci doar hash-ul ei. Astfel, chiar "
                "dacă cineva fură baza de date cu parole, nu poate vedea parolele reale, ci doar versiunile lor "
                "criptate. La autentificare, parola introdusă este transformată din nou în hash și comparată cu "
                "cea stocată.\n"
                "4. Generarea de chei – funcțiile hash pot fi folosite și pentru a genera chei criptografice "
                "pornind de la o parolă sau alte date, fiind o metodă comună de a obține numere greu de ghicit, "
                "folosite ulterior în criptarea simetrică."
            ),
            (
                "Iată unde se folosesc în practică funcțiile hash:\n"
                "1. Verificarea că un fișier nu a fost modificat – la descărcarea unui fișier mare, poți compara "
                "hash-ul primit cu cel oficial; dacă diferă, înseamnă că fișierul a fost corupt sau alterat pe "
                "drum.\n"
                "2. Semnarea documentelor digitale – în loc să semnezi tot documentul (proces lent), semnezi doar "
                "hash-ul lui cu cheia ta privată. Oricine îți verifică semnătura cu cheia publică și e sigur că "
                "documentul vine de la tine și nu a fost schimbat.\n"
                "3. Protejarea parolelor utilizatorilor – un site nu reține parola ta exactă, ci doar hash-ul ei. "
                "Dacă baza de date e furată, atacatorul vede doar șiruri de caractere fără sens, nu parolele "
                "reale. Când te loghezi, parola scrisă de tine e transformată în hash și comparată cu cea "
                "salvată.\n"
                "4. Crearea de chei pentru criptare – pornind de la o parolă simplă, o funcție hash poate genera "
                "o cheie criptografică solidă, greu de ghicit, folosită apoi la criptarea efectivă a datelor."
            ),
            (
                "Funcțiile hash apar peste tot în securitatea informatică, de exemplu la:\n"
                "1. Detectarea modificărilor – orice schimbare, oricât de mică, într-un fișier sau mesaj duce la "
                "un hash complet diferit, ceea ce face ușoară depistarea alterărilor accidentale sau "
                "intenționate.\n"
                "2. Autentificarea documentelor prin semnătură digitală – se criptează hash-ul documentului, nu "
                "documentul întreg, ceea ce e mult mai rapid, iar verificarea cu cheia publică confirmă "
                "autenticitatea și integritatea.\n"
                "3. Salvarea sigură a parolelor – în loc de parola în clar, baza de date ține minte doar hash-ul "
                "acesteia, astfel încât o eventuală scurgere de date nu expune parolele reale ale utilizatorilor.\n"
                "4. Obținerea de chei criptografice din parole – funcțiile hash transformă o parolă ușor de "
                "reținut într-o cheie greu de ghicit, folosită mai departe la criptarea simetrică a datelor."
            )
        ]
    },

    "definitie_hash": {
        "roots": ["hash"],
        "text": [
            (
                "O funcție hash este o funcție criptografică fără cheie care transformă un mesaj de orice lungime "
                "într-un rezumat (digest) de lungime fixă, numit valoare hash. Această valoare poate fi "
                "considerată o amprentă unică a mesajului, motiv pentru care orice modificare a datelor "
                "originale, oricât de mică, produce o valoare hash complet diferită, permițând detectarea rapidă "
                "a alterărilor și verificarea integrității datelor."
            ),
            (
                "O funcție hash ia orice mesaj, indiferent cât de lung este, și îl transformă într-un șir de "
                "caractere de lungime fixă, numit hash sau digest. Practic, funcționează ca o amprentă digitală a "
                "mesajului: două mesaje diferite vor avea aproape sigur hash-uri diferite, iar orice schimbare în "
                "mesajul original, chiar și de un singur caracter, schimbă complet rezultatul hash-ului, ceea ce "
                "o face foarte utilă pentru a verifica dacă datele au fost modificate."
            ),
            (
                "Gândește-te la o funcție hash ca la un \"tocător\" de date: primește text de orice mărime și "
                "scoate mereu un rezultat de aceeași lungime, ca o etichetă scurtă atașată mesajului original. "
                "Această etichetă nu se poate \"inversa\" pentru a recupera mesajul inițial, dar e suficient de "
                "sensibilă încât cea mai mică modificare a textului de la intrare să producă o etichetă complet "
                "diferită la ieșire, ceea ce o face ideală pentru a verifica rapid dacă un fișier sau un mesaj a "
                "rămas neschimbat."
            )
        ]
    },

    "definitie_md5": {
        "roots": ["md5", "md 5", "md-5", "m d5", "m d 5", "message digest 5", "message digest algorithm 5", "mdcinci"],
        "text": [
            (
                "MD5 (Message Digest 5) a fost proiectat pentru a fi rapid, însă în prezent este considerat "
                "nesigur din cauza vulnerabilităților la coliziuni descoperite de-a lungul timpului.\n"
                "Algoritmul împarte mesajul în blocuri de 512 biți și îl procesează pas cu pas, până produce un "
                "rezultat final de 128 biți. Acest proces se repetă de 64 de ori, în 4 etape a câte 16 pași "
                "fiecare. La fiecare pas, MD5 amestecă datele folosind operații matematice simple (precum adunări "
                "și operații logice pe biți), combinând o parte din mesaj cu o valoare specială unică pentru acel "
                "pas. Prin repetarea acestor amestecuri de multe ori, rezultatul final devine practic imposibil "
                "de inversat înapoi la mesajul original."
            ),
            (
                "MD5 este un algoritm de hash creat să fie foarte rapid, dar astăzi e considerat depășit din "
                "punct de vedere al securității, deoarece s-a demonstrat că pot fi create intenționat două mesaje "
                "diferite cu același hash (așa-numitele coliziuni).\n"
                "Funcționează luând mesajul de la intrare și tăindu-l în bucăți de 512 biți, pe care le "
                "procesează una câte una, până ajunge la un rezultat final de doar 128 de biți. Întregul proces "
                "trece prin 64 de runde de amestecare, grupate în 4 etape de câte 16 pași. La fiecare pas, o "
                "bucată din mesaj este combinată, prin operații simple de adunare și operații pe biți, cu o "
                "constantă specifică acelui pas, iar repetarea de atâtea ori a acestor amestecuri face ca "
                "rezultatul final să nu mai poată fi \"dat înapoi\" la mesajul original."
            ),
            (
                "MD5 a fost gândit ca un algoritm de hash rapid și ușor de implementat, însă cu timpul s-au găsit "
                "metode prin care un atacator poate construi două mesaje diferite care produc exact același hash, "
                "motiv pentru care nu mai este recomandat pentru aplicații critice de securitate.\n"
                "Pe scurt, MD5 ia mesajul original, îl împarte în bucăți egale de 512 biți și le trece, pe rând, "
                "printr-un proces de 64 de pași (organizați în 4 runde de câte 16), la finalul căruia obține un "
                "rezultat fix de 128 de biți. La fiecare pas se aplică operații matematice simple, care amestecă "
                "datele mesajului cu o valoare prestabilită, iar acumularea acestor mici amestecuri repetate face "
                "ca hash-ul final să pară complet aleatoriu și imposibil de \"desfăcut\" înapoi spre mesajul de "
                "start."
            )
        ]
    },

    "definitie_sha256": {
        "roots": ["sha256"],
        "text": [
            (
                "SHA-256 face parte din familia SHA-2 și oferă un nivel de securitate mult mai ridicat decât MD5.\n"
                "Algoritmul împarte mesajul în blocuri de 512 biți și produce un rezultat final de 256 biți, "
                "parcurgând 64 de pași de procesare. Pe parcursul acestor pași, SHA-256 menține 8 valori interne "
                "(numite și stare), pe care le actualizează continuu folosind operații matematice simple, "
                "combinate cu o parte din mesaj și o valoare specială unică pentru fiecare pas. Acest proces "
                "repetat face ca rezultatul final să fie practic imposibil de inversat sau de prezis, oferind o "
                "protecție solidă împotriva atacurilor."
            ),
            (
                "SHA-256 este un algoritm din familia SHA-2, considerat mult mai sigur decât MD5 și folosit pe "
                "scară largă în aplicații moderne de securitate.\n"
                "Funcționează tăind mesajul de la intrare în blocuri de 512 biți, pe care le procesează succesiv, "
                "trecând prin 64 de pași, până obține un rezultat final de exact 256 de biți. Pe tot parcursul "
                "procesului, algoritmul ține minte 8 valori interne, care sunt modificate la fiecare pas printr-o "
                "combinație de operații matematice simple aplicate atât pe o bucată din mesaj, cât și pe o "
                "constantă specifică acelui pas. Datorită numărului mare de astfel de amestecuri, rezultatul "
                "final nu poate fi \"desfăcut\" pentru a afla mesajul inițial."
            ),
            (
                "SHA-256 face parte din familia de algoritmi SHA-2 și e considerat în prezent un standard solid "
                "de securitate, spre deosebire de MD5, care nu mai e sigur.\n"
                "Pe scurt, algoritmul ia mesajul, îl împarte în bucăți de 512 biți și le procesează pe rând, în "
                "64 de pași, până ajunge la un rezultat fix de 256 de biți. În timpul acestor pași, păstrează 8 "
                "valori interne pe care le actualizează constant, amestecând o parte din mesaj cu o valoare "
                "prestabilită pentru fiecare pas, folosind operații matematice simple. Tocmai pentru că acest "
                "amestec se repetă de atâtea ori, rezultatul final pare complet aleatoriu și e imposibil de "
                "inversat înapoi la mesajul original."
            )
        ]
    },

    "definitie_sha512": {
        "roots": ["sha512"],
        "text": [
            (
                "SHA-512 este optimizat pentru procesoarele moderne pe 64 de biți și oferă o securitate și mai "
                "ridicată decât SHA-256. Algoritmul împarte mesajul în blocuri de 1024 biți și produce un "
                "rezultat final de 512 biți, parcurgând 80 de pași de procesare. La fel ca SHA-256, menține 8 "
                "valori interne pe care le actualizează continuu, însă lucrează cu blocuri de date de 64 de biți "
                "în loc de 32 de biți, ceea ce îl face mai eficient pe calculatoarele și telefoanele actuale, "
                "construite pe arhitectură de 64 de biți. Prin folosirea unui digest mai mare și a mai multor "
                "pași de procesare, SHA-512 oferă o rezistență suplimentară împotriva încercărilor de a găsi două "
                "mesaje diferite cu același rezultat hash."
            ),
            (
                "SHA-512 este construit special pentru a profita de procesoarele moderne pe 64 de biți și oferă "
                "un nivel de securitate chiar mai ridicat decât SHA-256.\n"
                "Algoritmul taie mesajul în blocuri de 1024 de biți și îl procesează în 80 de pași succesivi, "
                "până obține un rezultat final de 512 biți. La fel ca la SHA-256, se mențin 8 valori interne care "
                "se actualizează pe parcurs, dar aici operațiile se fac pe bucăți de 64 de biți, nu de 32, ceea "
                "ce se potrivește mai bine cu modul în care funcționează calculatoarele și telefoanele de azi. "
                "Digest-ul mai mare și numărul mai mare de pași fac SHA-512 și mai rezistent la încercările de a "
                "găsi două mesaje diferite cu același hash."
            ),
            (
                "SHA-512 e gândit pentru arhitecturile pe 64 de biți, fiind chiar mai sigur decât SHA-256.\n"
                "Pe scurt, mesajul de la intrare este împărțit în blocuri de 1024 de biți, iar algoritmul îl "
                "procesează prin 80 de pași, până produce un rezultat final fix de 512 biți. La fel ca la "
                "SHA-256, se păstrează 8 valori interne, actualizate continuu, însă de data asta operațiile "
                "lucrează cu bucăți de 64 de biți, nu de 32, ceea ce îl face mai rapid pe procesoarele moderne. "
                "Combinația dintre un digest mai mare și mai mulți pași de amestecare oferă o protecție "
                "suplimentară împotriva găsirii a două mesaje diferite cu același hash."
            )
        ]
    },

    "proprietati_mac": {
        "roots": ["proprietati", "proprietăți", "caracteristici", "atribute", "trasaturi", "trăsături"],
        "text": [
            (
                "Pentru a fi considerat sigur, un algoritm MAC trebuie să îndeplinească următoarele proprietăți:\n"
                "1. Rezistență la falsificare – chiar dacă un atacator cunoaște una sau mai multe perechi "
                "mesaj-MAC, ar trebui să fie practic imposibil pentru el să calculeze valoarea MAC corectă pentru "
                "un mesaj diferit, fără a cunoaște cheia secretă.\n"
                "2. Distribuție uniformă – pentru orice mesaj de intrare, valoarea MAC rezultată ar trebui să "
                "aibă șanse egale de a fi oricare dintre valorile posibile, fără tipare previzibile.\n"
                "3. Dependență de toți biții mesajului – valoarea MAC trebuie să depindă în mod egal de fiecare "
                "bit al mesajului, astfel încât chiar și o schimbare minoră a mesajului original să producă o "
                "valoare MAC complet diferită."
            ),
            (
                "Un MAC sigur respectă, în general, câteva reguli esențiale:\n"
                "1. Nu poate fi falsificat – chiar dacă cineva vede mai multe perechi de mesaj și MAC-ul lui "
                "corespunzător, nu ar trebui să poată ghici sau calcula MAC-ul corect pentru un mesaj nou, atâta "
                "timp cât nu cunoaște cheia secretă folosită.\n"
                "2. Rezultate \"împrăștiate\" uniform – indiferent ce mesaj introduci, valoarea MAC obținută ar "
                "trebui să pară complet aleatorie, fără niciun model sau tipar pe care un atacator l-ar putea "
                "exploata.\n"
                "3. Sensibilitate la fiecare bit din mesaj – orice bit din mesaj contează la fel de mult în "
                "calculul MAC-ului, astfel încât chiar o modificare foarte mică a mesajului (un singur caracter, "
                "de exemplu) schimbă complet valoarea MAC rezultată."
            ),
            (
                "Ce trebuie să facă bine un algoritm MAC ca să fie considerat sigur:\n"
                "1. Să reziste la încercări de falsificare – chiar dacă un atacator are acces la mai multe "
                "exemple de mesaje și MAC-urile lor corecte, el tot nu ar trebui să poată produce un MAC valid "
                "pentru un mesaj nou, atâta vreme cât nu deține cheia secretă.\n"
                "2. Să producă valori distribuite uniform – toate rezultatele posibile pentru MAC ar trebui să "
                "aibă șanse egale de a apărea, fără ca unele combinații să fie mai \"probabile\" decât altele.\n"
                "3. Să depindă de tot conținutul mesajului – fiecare bit al mesajului trebuie să influențeze "
                "rezultatul final, astfel încât o schimbare minimă în mesaj să ducă la un MAC total diferit, fără "
                "nicio asemănare cu cel anterior."
            )
        ]
    },

    "definitie_hmac": {
        "roots": ["hmac"],
        "text": [
            (
                "HMAC (Hash-based Message Authentication Code) este o metodă de a construi un cod de "
                "autentificare folosind o funcție hash obișnuită combinată cu o cheie secretă. A fost dezvoltat "
                "deoarece funcțiile hash sunt rapide și ușor de implementat, fiind deja disponibile în "
                "majoritatea limbajelor de programare.\n"
                "Mecanismul HMAC aplică funcția hash de două ori, într-un proces în două etape. Mai întâi, cheia "
                "secretă este combinată cu mesajul și trecută prin funcția hash. Apoi, rezultatul obținut este "
                "combinat din nou cu cheia secretă și trecut a doua oară prin funcția hash, producând valoarea "
                "finală HMAC. Această dublă aplicare face rezultatul mult mai greu de falsificat, fiind protejat "
                "împotriva unor atacuri care ar putea afecta o construcție mai simplă, de tip hash (cheie + "
                "mesaj)."
            ),
            (
                "HMAC, prescurtare de la Hash-based Message Authentication Code, este o tehnică prin care un cod "
                "de autentificare se obține combinând o funcție hash deja cunoscută cu o cheie secretă. A apărut "
                "pentru că funcțiile hash sunt rapide și deja implementate peste tot, deci era mai simplu să se "
                "construiască ceva pe baza lor decât să se inventeze un algoritm complet nou.\n"
                "Pe scurt, HMAC trece datele prin funcția hash de două ori. La primul pas, cheia secretă se "
                "amestecă cu mesajul, iar rezultatul trece prin funcția hash. La al doilea pas, acel rezultat se "
                "amestecă din nou cu cheia secretă și e trecut încă o dată prin funcția hash, obținându-se "
                "valoarea finală. Tocmai pentru că procesul se repetă de două ori, HMAC este mult mai greu de "
                "falsificat decât o variantă simplă în care ai pune doar cheia și mesajul împreună într-un singur "
                "hash."
            ),
            (
                "HMAC este o modalitate de a folosi o funcție hash normală pentru a obține un cod de "
                "autentificare sigur, prin combinarea ei cu o cheie secretă. Ideea din spate este simplă: în loc "
                "să inventezi un algoritm nou de la zero, te folosești de o funcție hash deja existentă, rapidă "
                "și testată.\n"
                "Funcționarea lui HMAC implică două runde de hashing. În prima rundă, cheia secretă și mesajul "
                "sunt combinate și trecute prin funcția hash, obținând un rezultat intermediar. În a doua rundă, "
                "acel rezultat este combinat din nou cu cheia secretă și trecut încă o dată prin funcția hash, "
                "dând valoarea finală HMAC. Repetarea procesului de două ori îl face mult mai rezistent la "
                "falsificare decât o abordare simplă, care ar combina doar cheia cu mesajul într-un singur pas de "
                "hashing."
            )
        ]
    },

    "definitie_mac": {
        "roots": ["mac"],
        "text": [
            (
                "Un MAC (Message Authentication Code) este o funcție care primește ca date de intrare o cheie "
                "secretă și un mesaj, producând o valoare scurtă numită cod de autentificare. Această valoare "
                "este atașată mesajului înainte ca acesta să fie trimis. La primire, destinatarul, care deține "
                "aceeași cheie secretă, calculează din nou MAC-ul pe baza mesajului primit și îl compară cu cel "
                "atașat. Dacă cele două valori nu coincid, înseamnă că mesajul a fost modificat pe parcurs.\n"
                "Diferența esențială față de o funcție hash este utilizarea unei chei secrete. O funcție hash "
                "obișnuită nu folosește nicio cheie, ci doar transformă datele într-un rezultat de lungime fixă. "
                "Un MAC, în schimb, are nevoie de cheia secretă pentru a oferi nu doar verificarea integrității "
                "mesajului, ci și autenticitatea acestuia, confirmând că mesajul provine cu adevărat de la "
                "expeditorul declarat și nu a fost alterat."
            ),
            (
                "Un MAC (Message Authentication Code) ia două lucruri ca intrare – o cheie secretă și un mesaj – "
                "și scoate un cod scurt, atașat mesajului înainte de a fi trimis. Cel care primește mesajul, "
                "deținând aceeași cheie secretă, recalculează codul pe baza mesajului primit și îl compară cu cel "
                "trimis odată cu mesajul. Dacă cele două coduri nu se potrivesc, înseamnă că mesajul a fost "
                "modificat undeva pe drum.\n"
                "Ce îl deosebește clar de o funcție hash este tocmai cheia secretă. O funcție hash simplă "
                "transformă datele într-un rezultat de lungime fixă fără să folosească vreo cheie. Un MAC, în "
                "schimb, are nevoie de cheia secretă tocmai ca să poată garanta nu doar că mesajul nu a fost "
                "schimbat, ci și că a venit chiar de la persoana care pretinde că l-a trimis."
            ),
            (
                "Un MAC, sau Message Authentication Code, este practic un cod scurt obținut combinând un mesaj cu "
                "o cheie secretă. Expeditorul calculează acest cod și îl trimite atașat mesajului. Destinatarul, "
                "care are aceeași cheie secretă, face din nou calculul pe mesajul primit și verifică dacă "
                "rezultatul se potrivește cu codul primit. O nepotrivire arată clar că mesajul a fost alterat pe "
                "parcurs.\n"
                "Spre deosebire de o funcție hash obișnuită, care nu folosește deloc o cheie și doar comprimă "
                "datele într-un rezultat fix, MAC-ul depinde esențial de cheia secretă. Tocmai asta îi permite să "
                "ofere nu doar o verificare a integrității mesajului, ci și o confirmare a identității "
                "expeditorului – adică autenticitatea mesajului."
            )
        ]
    },

    "diferenta_hash_mac": {
        "roots": ["hash", "mac"],
        "text": [
            (
                "Diferența esențială dintre o funcție hash și un MAC este utilizarea unei chei secrete. O funcție "
                "hash nu folosește nicio cheie, ci doar transformă mesajul într-un rezultat de lungime fixă. Un "
                "MAC, în schimb, folosește o cheie secretă, cunoscută doar de expeditor și destinatar.\n"
                "Această diferență contează: o funcție hash poate verifica doar integritatea unui mesaj, dar "
                "oricine, inclusiv un atacator, poate recalcula hash-ul după ce modifică mesajul. Un MAC rezolvă "
                "această problemă, fiindcă necesită cheia secretă pentru a calcula valoarea corectă, oferind atât "
                "integritate, cât și autenticitate.\n"
                "Astfel, un hash simplu e suficient pentru verificarea integrității unui fișier descărcat, în "
                "timp ce un MAC e necesar atunci când trebuie confirmată și identitatea expeditorului."
            ),
            (
                "Ce deosebește o funcție hash de un MAC este, în primul rând, cheia secretă. Hash-ul nu are "
                "nevoie de nicio cheie – ia mesajul și îl transformă într-un rezultat de lungime fixă, atât. Un "
                "MAC, în schimb, se bazează pe o cheie secretă, cunoscută doar de cele două părți implicate, "
                "expeditor și destinatar.\n"
                "Asta face o diferență mare în practică: la o funcție hash simplă, oricine poate modifica mesajul "
                "și recalcula hash-ul corespunzător, fără ca nimeni să observe vreo problemă. La MAC, asta nu mai "
                "e posibil, fiindcă fără cheia secretă nu poți obține valoarea corectă, deci se garantează atât "
                "integritatea mesajului, cât și faptul că vine chiar de la expeditorul declarat.\n"
                "Practic, un hash simplu e suficient când vrei doar să verifici că un fișier descărcat nu s-a "
                "corupt, dar ai nevoie de un MAC atunci când trebuie să fii sigur și cine a trimis mesajul."
            ),
            (
                "Hash-ul și MAC-ul par asemănătoare la prima vedere, dar diferă printr-un singur lucru important: "
                "cheia secretă. O funcție hash transformă mesajul într-un rezultat de lungime fixă fără să "
                "implice vreo cheie. Un MAC face același lucru, dar folosind în plus o cheie secretă, știută doar "
                "de cei doi participanți la comunicare.\n"
                "Această cheie schimbă tot: la un hash simplu, un atacator poate schimba mesajul și pur și simplu "
                "recalcula hash-ul nou, fără ca nimeni să-și dea seama. La un MAC, asta nu mai funcționează, "
                "fiindcă fără cheia secretă nu poți produce valoarea corectă – ceea ce înseamnă că MAC-ul "
                "confirmă nu doar că mesajul nu a fost modificat, ci și că provine de la persoana care deține "
                "cheia.\n"
                "Pe scurt: pentru verificarea integrității unui fișier descărcat, un hash e de ajuns; când "
                "contează și cine a trimis mesajul, ai nevoie de un MAC."
            )
        ]
    }
}

ASYMMETRIC_KB = {
    "proprietati_rsa": {
        "roots": ["proprietati rsa", "proprietăți rsa", "proprietatile rsa", "proprietățile rsa", "caracteristici rsa", "caracteristicile rsa", "caracteristica rsa", "atribute rsa", "atributele rsa", "atribut rsa", "trasaturi rsa", "trăsături rsa", "trasaturile rsa", "trăsăturile rsa", "ce are rsa", "ce face rsa special", "ce il face pe rsa", "puncte tari rsa", "avantaje rsa", "dezavantaje rsa", "siguranta rsa", "siguranța rsa", "securitate rsa", "lungime cheie rsa", "lungimea cheii rsa", "dimensiune cheie rsa", "cat de sigur rsa", "cât de sigur rsa", "rsa sigur", "rsa caracteristici", "rsa proprietati", "rsa proprietăți", "rsa atribute", "rsa trasaturi", "rsa trăsături", "rsa avantaje", "rsa dezavantaje", "rsa puncte tari", "rsa securitate", "rsa siguranta", "rsa siguranță"],
        "text": [
            (
                "Securitatea RSA depinde direct de lungimea cheii utilizate: 1024 de biți sunt considerați "
                "depășiți, 2048 de biți reprezintă standardul actual, în timp ce 4096 de biți sunt rezervați "
                "pentru sisteme critice. Deși este un algoritm robust și rezistent la atacurile cunoscute, este "
                "mai lent decât metodele simetrice, motiv pentru care este folosit de obicei pentru a proteja "
                "chei mai mici, nu date masive."
            ),
            (
                "RSA acționează ca o funcție în sens unic, fiind sigur dacă se alege o lungime adecvată a cheii. "
                "În prezent, se recomandă folosirea a cel puțin 2048 de biți, în timp ce cheile de 1024 de biți "
                "nu mai sunt sigure. Chiar dacă nu oferă viteza algoritmilor simetrici, siguranța oferită "
                "împotriva atacurilor matematice îl face indispensabil."
            ),
            (
                "RSA se distinge prin rezistența sa dovedită la atacuri, dar necesită chei lungi, precum 2048 sau "
                "4096 de biți, pentru a rămâne sigur, cheile de 1024 de biți fiind acum considerate vulnerabile. "
                "O limitare a acestui algoritm este viteza de calcul mai redusă față de criptografia simetrică, "
                "fapt care influențează modul în care este aplicat în practică."
            )
        ]
    },

    "aplicatii_rsa": {
        "roots": ["aplicatii rsa", "aplicații rsa", "aplicatiile rsa", "aplicațiile rsa", "utilizare rsa", "utilizarea rsa", "utilizat rsa", "utilizeaza rsa", "utilizează rsa", "folosire rsa", "folosirea rsa", "folosesc rsa", "folosim rsa", "folosit rsa", "unde se foloseste rsa", "unde se folosește rsa", "unde apare rsa", "la ce e bun rsa", "la ce foloseste rsa", "la ce folosește rsa", "la ce ajuta rsa", "la ce ajută rsa", "la ce se foloseste rsa", "exemple rsa", "exemple de rsa", "domenii rsa", "rsa in practica", "rsa în practică", "rsa practic", "rsa aplicatii", "rsa aplicații", "rsa utilizare", "rsa folosire", "rsa exemple", "rsa domenii", "rsa https", "rsa tls", "rsa certificate", "rsa semnaturi", "rsa semnături", "unde intalnesc rsa", "unde întâlnesc rsa", "unde gasesc rsa", "unde găsesc rsa"],
        "text": [
            (
                "RSA este prezent în viața digitală mai des decât pare. Este utilizat pentru securizarea "
                "conexiunilor HTTPS prin protocolul TLS, pentru semnături digitale care confirmă identitatea și "
                "pentru criptarea cheilor de sesiune. De asemenea, stă la baza certificatelor X.509 și protejează "
                "conținutul emailurilor prin instrumente precum PGP."
            ),
            (
                "Aplicațiile RSA sunt diverse și esențiale: de la autentificarea utilizatorilor pe platforme "
                "online, până la semnăturile digitale care garantează autenticitatea documentelor. RSA joacă un "
                "rol cheie în protocoalele TLS, asigurând criptarea datelor transmise, și este fundamental în "
                "sistemele de email securizat, precum S/MIME."
            ),
            (
                "În practică, RSA este folosit pentru a cripta cheile simetrice utilizate în sesiunile web, "
                "asigurând că doar destinatarul poate citi mesajele. Totodată, este tehnologia din spatele "
                "certificatelor digitale X.509 care verifică identitatea site-urilor web și componenta centrală "
                "pentru semnătura digitală, garantând că un document nu a fost modificat după semnare."
            )
        ]
    },

    "proprietati_dsa": {
        "roots": ["proprietati dsa", "proprietăți dsa", "proprietatile dsa", "proprietățile dsa", "caracteristici dsa", "caracteristicile dsa", "caracteristica dsa", "atribute dsa", "atributele dsa", "atribut dsa", "trasaturi dsa", "trăsături dsa", "trasaturile dsa", "trăsăturile dsa", "ce are dsa", "ce face dsa special", "ce il face pe dsa", "puncte tari dsa", "avantaje dsa", "dezavantaje dsa", "siguranta dsa", "siguranța dsa", "securitate dsa", "lungime cheie dsa", "lungimea cheii dsa", "dimensiune cheie dsa", "cat de sigur dsa", "cât de sigur dsa", "dsa sigur", "dsa caracteristici", "dsa proprietati", "dsa proprietăți", "dsa atribute", "dsa trasaturi", "dsa trăsături", "dsa avantaje", "dsa dezavantaje", "dsa puncte tari", "dsa securitate", "dsa siguranta", "dsa siguranță", "dsa viteza", "dsa viteză", "dsa rapid", "dsa mai rapid"],
        "text": [
            (
                "DSA este cunoscut pentru viteza sa ridicată în procesul de creare a semnăturilor digitale, "
                "oferind o alternativă eficientă la RSA. Securitatea sa este construită pe dificultatea "
                "rezolvării problemei logaritmului discret, un concept matematic complex. O trăsătură critică de "
                "reținut este că DSA nu poate fi utilizat pentru criptarea datelor."
            ),
            (
                "Printre atributele cheie ale DSA se numără eficiența în generarea semnăturilor și utilizarea "
                "dimensiunilor de cheie standardizate. Baza securității sale este problema logaritmului discret, "
                "care este greu de rezolvat pentru un atacator. Este important de menționat că, spre deosebire de "
                "alți algoritmi, DSA este limitat strict la autentificare, nu la criptare."
            ),
            (
                "DSA se caracterizează printr-o viteză de semnare superioară, fiind util în aplicații care "
                "necesită autentificare rapidă. Securitatea algoritmului se sprijină pe complexitatea "
                "logaritmului discret. Deși este un instrument puternic, nu are nicio funcționalitate de "
                "criptare, fiind destinat exclusiv validării originii și integrității datelor."
            )
        ]
    },

    "definitie_cheie_publica": {
        "roots": ["cheie publică", "cheie publica", "public key", "cheia publică", "cheia publica", "cheii publice", "cheile publice", "chei publice"],
        "text": [
            (
                "Cheia publică este o componentă a criptografiei asimetrice pe care o poți distribui oricui, fără "
                "niciun risc. Scopul ei este să permită altora să cripteze mesaje pentru tine sau să verifice "
                "semnăturile tale digitale. Ea apare frecvent în certificatele digitale ale site-urilor HTTPS sau "
                "în cheile de email securizat (PGP)."
            ),
            (
                "Gândește-te la cheia publică ca la o adresă poștală: o poți afișa oriunde pentru ca alții să îți "
                "trimită date protejate. Ea este folosită pentru a cripta mesaje pe care doar tu le poți citi, cu "
                "ajutorul cheii tale private. Distribuirea ei nu compromite securitatea, fiind elementul prin "
                "care browser-ul tău verifică identitatea unui site HTTPS."
            ),
            (
                "Cheia publică este partea liber accesibilă a unei perechi de chei. O poți pune pe site sau în "
                "semnătura de email, deoarece servește doar la criptarea mesajelor trimise către tine sau la "
                "verificarea semnăturilor tale. Ea nu poate decripta ceea ce criptează, de aceea este perfect "
                "sigură pentru distribuție publică."
            )
        ]
    },

    "definitie_cheie_privata": {
        "roots": ["cheie privată", "cheie privata", "secret key", "cheia privată", "cheia privata", "cheii private", "cheile private", "chei private", "cheia secretă", "cheia secreta"],
        "text": [
            (
                "Cheia privată este perechea secretă a cheii publice și trebuie să rămână doar în posesia ta. Ea "
                "este folosită pentru a decripta mesajele primite și pentru a crea semnături digitale. Dacă "
                "cineva o află, securitatea întregului sistem este compromisă, de aceea se stochează în locuri "
                "securizate: dispozitive fizice (token), fișiere criptate sau module hardware."
            ),
            (
                "Cheia privată este secretul tău digital, pereche a cheii publice. Rolul ei este să descifreze "
                "mesajele criptate pentru tine și să semneze documente electronice. Dacă este furată, oricine se "
                "poate da drept tine sau îți poate intercepta corespondența, de aceea se păstrează protejată de o "
                "parolă sau pe dispozitive speciale."
            ),
            (
                "Cheia privată completează cheia publică și trebuie cunoscută doar de tine. Ea decriptează datele "
                "securizate pentru tine și dovedește că tu ești autorul unui document semnat electronic. O "
                "compromitere a ei înseamnă că mesajele tale pot fi interceptate și semnătura ta poate fi "
                "falsificată, de aceea se stochează într-o locație criptată sau pe hardware dedicat."
            )
        ]
    },

    "definitie_diffie_hellman": {
        "roots": ["diffie-hellman", "diffie hellman"],
        "text": [
            (
                "Diffie-Hellman este o metodă care permite ca două persoane să stabilească un secret comun pe un "
                "canal nesigur, fără să îl trimită direct. Funcționează ca mixarea culorilor: fiecare alege o "
                "culoare secretă, o amestecă cu una publică și schimbă rezultatul. La final, ambele părți ajung "
                "la același amestec final, pe care un interceptor nu îl poate reproduce. Este baza conexiunilor "
                "HTTPS moderne."
            ),
            (
                "Problema pe care o rezolvă Diffie-Hellman este cum să trimiți un secret fără ca acesta să fie "
                "interceptat. Prin analogia culorilor: fiecare parte combină secretul propriu cu o valoare "
                "publică și schimbă rezultatele. Deși schimbul e vizibil oricui, secretul partajat final poate fi "
                "calculat doar de cei doi participanți. Este esențial pentru TLS/HTTPS."
            ),
            (
                "Diffie-Hellman a eliminat necesitatea de a ne întâlni fizic pentru a stabili un secret comun. "
                "Intuitiv, fiecare parte amestecă secretul propriu cu o valoare publică, apoi schimbă rezultatul. "
                "Chiar dacă un atacator vede ce s-a schimbat, nu poate deduce secretul partajat final. Această "
                "metodă stă la baza securității pe web."
            )
        ]
    },

    "definitie_rsa": {
        "roots": ["rsa", "rivest shamir adleman", "rivest-shamir-adleman", "algoritmul rsa", "criptare rsa", "cheie rsa"],
        "text": [
            (
                "RSA, denumit după inventatorii săi Rivest, Shamir și Adleman, este unul dintre cei mai "
                "importanți algoritmi de criptografie asimetrică. Acesta folosește o pereche de chei pentru a "
                "securiza datele și se bazează pe dificultatea matematică de a descompune numerele foarte mari în "
                "factorii lor primi. Este esențial pentru că permite transmiterea informațiilor în siguranță "
                "chiar și peste rețele nesigure precum internetul."
            ),
            (
                "Creat de Ron Rivest, Adi Shamir și Leonard Adleman, RSA reprezintă un pilon al securității "
                "digitale. Conceptul său se bazează pe faptul că este ușor să înmulțești două numere prime mari, "
                "dar extrem de greu să refaci procesul invers. Această dificultate de factorizare protejează "
                "datele, fiind indispensabil pentru orice sistem modern care necesită confidențialitate."
            ),
            (
                "RSA este un algoritm de criptare cu cheie publică propus de Rivest, Shamir și Adleman, conceput "
                "pentru a asigura comunicarea protejată. Ideea principală este că securitatea depinde de "
                "imposibilitatea practică de a factoriza numere extrem de mari într-un timp rezonabil. Importanța "
                "sa rezidă în faptul că a pus bazele comunicării sigure în era digitală, fiind utilizat pe scară "
                "largă și astăzi."
            )
        ]
    },

    "definitie_dsa": {
        "roots": ["dsa", "digital signature algorithm", "algoritmul dsa", "semnatura dsa", "semnătură dsa", "standard dsa"],
        "text": [
            (
                "DSA, sau Digital Signature Algorithm, a fost lansat de NIST în 1994 ca standard federal pentru "
                "semnături digitale. Spre deosebire de RSA, care poate fi utilizat atât pentru criptare, cât și "
                "pentru semnături, DSA are un scop precis și limitat: este conceput exclusiv pentru a verifica "
                "autenticitatea și integritatea mesajelor."
            ),
            (
                "Standardizat de NIST în 1994, DSA reprezintă o metodă specializată de semnare digitală. Trebuie "
                "reținut că DSA nu are capacitatea de a cripta datele, funcția sa unică fiind aceea de a oferi o "
                "dovadă matematică a identității semnatarului și a integrității conținutului, diferind "
                "fundamental de abordarea versatilă a algoritmului RSA."
            ),
            (
                "Digital Signature Algorithm (DSA) este un standard creat de NIST în 1994, axat exclusiv pe "
                "autentificare. Spre deosebire de RSA, care acoperă mai multe funcții în criptografia asimetrică, "
                "DSA este dedicat exclusiv creării și verificării semnăturilor digitale, fără a oferi "
                "funcționalități pentru criptarea efectivă a conținutului mesajelor."
            )
        ]
    }
}

KNOWLEDGE_BASE = {
    **FOUNDATIONS_KB,
    **SYMMETRIC_KB,
    **HASH_KB,
    **ASYMMETRIC_KB
}

ALGORITHM_ATTRIBUTES = {
    "aes": {
        "name": "AES (Advanced Encryption Standard)",
        "block_size": "128 biți",
        "key_size": "128, 192, 256 biți",
        "speed": "Foarte mare (optimizat hardware)",
        "security": "Standard actual (extrem de sigur)"
    },
    "des": {
        "name": "DES (Data Encryption Standard)",
        "block_size": "64 biți",
        "key_size": "56 biți",
        "speed": "Ridicată (dar nesigur)",
        "security": "Vulnerabil (obsolet)"
    },
    "3des": {
        "name": "3DES (Triple DES)",
        "block_size": "64 biți",
        "key_size": "112 sau 168 biți",
        "speed": "Scăzută (procesare triplă)",
        "security": "Medie (legacy, de evitat)"
    }
}

HASH_ATTRIBUTES = {
    "md5": {
        "name": "MD5 (Message Digest 5)",
        "digest_size": "128 biți",
        "speed": "Foarte mare",
        "security": "Vulnerabil (coliziuni cunoscute, nesigur)"
    },
    "sha256": {
        "name": "SHA-256 (Secure Hash Algorithm 256)",
        "digest_size": "256 biți",
        "speed": "Mare",
        "security": "Sigur (standard actual)"
    },
    "sha512": {
        "name": "SHA-512 (Secure Hash Algorithm 512)",
        "digest_size": "512 biți",
        "speed": "Medie (optimizat pentru arhitecturi pe 64 biți)",
        "security": "Foarte sigur"
    }
}

RSA_KEY_ATTRIBUTES = {
    "rsa-1024": {
        "name": "RSA-1024",
        "key_size": "1024 biți",
        "security": "Depreciat (vulnerabil, nerecomandat)",
        "speed": "Mare"
    },
    "rsa-2048": {
        "name": "RSA-2048",
        "key_size": "2048 biți",
        "security": "Sigur (standard actual recomandat)",
        "speed": "Medie"
    },
    "rsa-4096": {
        "name": "RSA-4096",
        "key_size": "4096 biți",
        "security": "Foarte sigur (aplicații critice)",
        "speed": "Scăzută"
    }
}

RSA_DSA_ATTRIBUTES = {
    "rsa": {
        "name": "RSA",
        "scope": "Criptare și semnături digitale",
        "security": "Bazată pe dificultatea factorizării numerelor mari",
        "speed": "Mai lentă la semnare, mai rapidă la verificare",
        "usage": "TLS/HTTPS, certificate digitale, email securizat"
    },
    "dsa": {
        "name": "DSA",
        "scope": "Exclusiv semnături digitale (nu criptează)",
        "security": "Bazată pe problema logaritmului discret",
        "speed": "Mai rapidă la semnare, mai lentă la verificare",
        "usage": "Semnături digitale, autentificare"
    }
}