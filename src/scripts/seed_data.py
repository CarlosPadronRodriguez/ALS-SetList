from datetime import date

from app import app
from model import Artist, Concert, SetlistItem, SetlistLike, Song, User, UserSetlist, Venue
from storage import all_of, delete, find_first, save


TODAY = date(2026, 5, 25)
ADMIN_CREDENTIALS = ("Admin SetList", "admin@example.com", "admin123")

NORMAL_USERS = [
    ("Lucia Martin", "lucia.martin@example.com", "setlist123"),
    ("Daniel Garcia", "daniel.garcia@example.com", "setlist123"),
    ("Marta Lopez", "marta.lopez@example.com", "setlist123"),
    ("Javier Ruiz", "javier.ruiz@example.com", "setlist123"),
    ("Paula Sanchez", "paula.sanchez@example.com", "setlist123"),
    ("Sergio Romero", "sergio.romero@example.com", "setlist123"),
    ("Elena Navarro", "elena.navarro@example.com", "setlist123"),
    ("Alvaro Torres", "alvaro.torres@example.com", "setlist123"),
    ("Nerea Gil", "nerea.gil@example.com", "setlist123"),
    ("Hugo Moreno", "hugo.moreno@example.com", "setlist123"),
    ("Claudia Vega", "claudia.vega@example.com", "setlist123"),
    ("Mario Castillo", "mario.castillo@example.com", "setlist123"),
    ("Irene Ortega", "irene.ortega@example.com", "setlist123"),
    ("Diego Molina", "diego.molina@example.com", "setlist123"),
    ("Sara Ramos", "sara.ramos@example.com", "setlist123"),
    ("Adrian Flores", "adrian.flores@example.com", "setlist123"),
    ("Carmen Vidal", "carmen.vidal@example.com", "setlist123"),
    ("Raul Medina", "raul.medina@example.com", "setlist123"),
    ("Laura Campos", "laura.campos@example.com", "setlist123"),
    ("Pablo Herrera", "pablo.herrera@example.com", "setlist123"),
]

VENUES = [
    ("WiZink Center", "Madrid", "España", 17000),
    ("Palau Sant Jordi", "Barcelona", "España", 17500),
    ("Estadio La Cartuja", "Sevilla", "España", 60000),
    ("Estadio Metropolitano", "Madrid", "España", 70460),
    ("Bilbao Exhibition Centre", "Barakaldo", "España", 18000),
    ("Auditorio de Castrelos", "Vigo", "España", 15000),
    ("Coliseum A Coruña", "A Coruña", "España", 11000),
    ("Estadio River Plate", "Buenos Aires", "Argentina", 84000),
    ("Foro Sol", "Ciudad de México", "México", 65000),
    ("Estadio Nacional", "Santiago", "Chile", 48665),
    ("O2 Arena", "Londres", "Reino Unido", 20000),
    ("Accor Arena", "París", "Francia", 20300),
    ("Madison Square Garden", "Nueva York", "Estados Unidos", 19812),
]

ARTISTS = [
    {
        "name": "Rosalia",
        "country": "España",
        "genre": "Pop flamenco",
        "description": "Artista catalana con una propuesta que mezcla flamenco, pop, urbano y electrónica.",
        "songs": [
            ("Malamente", "02:30", "El mal querer"),
            ("Pienso en tu mira", "03:13", "El mal querer"),
            ("Di mi nombre", "02:42", "El mal querer"),
            ("Bagdad", "03:02", "El mal querer"),
            ("Aute Cuture", "02:33", "Sencillos y colaboraciones"),
            ("Con altura", "02:41", "Sencillos y colaboraciones"),
            ("Yo x ti tu x mi", "03:22", "Sencillos y colaboraciones"),
            ("Juro que", "02:49", "Sencillos y colaboraciones"),
            ("Saoko", "02:17", "Motomami"),
            ("Candy", "03:13", "Motomami"),
            ("La fama", "03:08", "Motomami"),
            ("Bulerias", "02:35", "Motomami"),
            ("Hentai", "02:43", "Motomami"),
            ("Chicken Teriyaki", "02:02", "Motomami"),
            ("Bizcochito", "01:49", "Motomami"),
            ("Despecha", "02:37", "Motomami +"),
            ("Linda", "02:41", "Sencillos y colaboraciones"),
            ("Tuya", "02:34", "Sencillos y colaboraciones"),
            ("LLYLM", "02:54", "Sencillos y colaboraciones"),
            ("Dolerme", "02:24", "Sencillos y colaboraciones"),
        ],
    },
    {
        "name": "Bad Bunny",
        "country": "Puerto Rico",
        "genre": "Reggaeton",
        "description": "Uno de los artistas latinos más escuchados, con directos de estadio y repertorio urbano.",
        "songs": [
            ("Soy peor", "04:17", "Sencillos tempranos"),
            ("Tu no metes cabra", "02:50", "Sencillos tempranos"),
            ("Chambea", "03:12", "Sencillos tempranos"),
            ("Estamos bien", "03:28", "X 100pre"),
            ("MIA", "03:30", "X 100pre"),
            ("Caro", "03:49", "X 100pre"),
            ("Callaita", "04:10", "YHLQMDLG"),
            ("Vete", "03:12", "YHLQMDLG"),
            ("La dificil", "02:43", "YHLQMDLG"),
            ("Safaera", "04:55", "YHLQMDLG"),
            ("Yo perreo sola", "02:52", "YHLQMDLG"),
            ("La santa", "03:26", "YHLQMDLG"),
            ("Dakiti", "03:25", "El último tour del mundo"),
            ("Yonaguni", "03:26", "Un verano sin ti"),
            ("Moscow Mule", "04:06", "Un verano sin ti"),
            ("Titi me pregunto", "04:03", "Un verano sin ti"),
            ("Me porto bonito", "02:58", "Un verano sin ti"),
            ("Ojitos lindos", "04:18", "Un verano sin ti"),
            ("Neverita", "02:53", "Un verano sin ti"),
            ("Where She Goes", "03:51", "Nadie sabe lo que va a pasar mañana"),
        ],
    },
    {
        "name": "Quevedo",
        "country": "España",
        "genre": "Urbano pop",
        "description": "Artista canario de urbano y pop con un repertorio muy seguido por público joven.",
        "songs": [
            ("Quédate", "03:18", "Sencillos y colaboraciones"),
            ("Playa del Inglés", "03:58", "Donde quiero estar"),
            ("Vista al mar", "03:00", "Donde quiero estar"),
            ("Columbia", "03:06", "Sencillos y colaboraciones"),
            ("Punto G", "02:31", "Donde quiero estar"),
            ("Wanda", "02:40", "Donde quiero estar"),
            ("Lisboa", "03:04", "Donde quiero estar"),
            ("Ahora y siempre", "02:50", "Donde quiero estar"),
            ("Sin señal", "03:03", "Donde quiero estar"),
            ("Yankee", "02:48", "Donde quiero estar"),
            ("Muñeca", "03:09", "Sencillos y colaboraciones"),
            ("Buenas", "03:02", "Donde quiero estar"),
            ("Respuesta cero", "02:34", "Donde quiero estar"),
            ("Me falta algo", "02:57", "Donde quiero estar"),
            ("Nonstop", "02:28", "Sencillos y colaboraciones"),
            ("La última", "03:25", "Donde quiero estar"),
            ("Real G", "03:18", "Sencillos y colaboraciones"),
            ("Cayó la noche", "06:42", "Sencillos y colaboraciones"),
            ("No me digas nada", "03:15", "Sencillos y colaboraciones"),
            ("Gran vía", "02:42", "Sencillos y colaboraciones"),
            ("La 125", "03:12", "Sencillos y colaboraciones"),
            ("Buenas noches", "02:46", "Buenas noches"),
            ("Duro", "02:39", "Buenas noches"),
            ("El tonto", "03:11", "Sencillos y colaboraciones"),
            ("Kassandra", "02:55", "Buenas noches"),
        ],
    },
    {
        "name": "Taylor Swift",
        "country": "Estados Unidos",
        "genre": "Pop",
        "description": "Cantautora estadounidense con giras multitudinarias y un catálogo pop-country muy amplio.",
        "songs": [
            ("Love Story", "03:55", "Fearless"),
            ("You Belong With Me", "03:51", "Fearless"),
            ("Mine", "03:50", "Speak Now"),
            ("Enchanted", "05:52", "Speak Now"),
            ("We Are Never Ever Getting Back Together", "03:13", "Red"),
            ("I Knew You Were Trouble", "03:39", "Red"),
            ("All Too Well", "05:29", "Red"),
            ("Shake It Off", "03:39", "1989"),
            ("Blank Space", "03:51", "1989"),
            ("Style", "03:51", "1989"),
            ("Bad Blood", "03:31", "1989"),
            ("Look What You Made Me Do", "03:31", "Reputation"),
            ("Delicate", "03:52", "Reputation"),
            ("Lover", "03:41", "Lover"),
            ("Cruel Summer", "02:58", "Lover"),
            ("Cardigan", "03:59", "Folklore"),
            ("Exile", "04:45", "Folklore"),
            ("Willow", "03:34", "Evermore"),
            ("Anti-Hero", "03:21", "Midnights"),
            ("Karma", "03:24", "Midnights"),
        ],
    },
    {
        "name": "Coldplay",
        "country": "Reino Unido",
        "genre": "Pop rock",
        "description": "Banda británica conocida por sus grandes producciones en directo y canciones corales.",
        "songs": [
            ("Yellow", "04:29", "Parachutes"),
            ("Trouble", "04:30", "Parachutes"),
            ("In My Place", "03:48", "A Rush of Blood to the Head"),
            ("The Scientist", "05:09", "A Rush of Blood to the Head"),
            ("Clocks", "05:07", "A Rush of Blood to the Head"),
            ("Fix You", "04:55", "X&Y"),
            ("Speed of Sound", "04:48", "X&Y"),
            ("Viva la Vida", "04:02", "Viva la Vida or Death and All His Friends"),
            ("Paradise", "04:38", "Mylo Xyloto"),
            ("Every Teardrop Is a Waterfall", "04:00", "Mylo Xyloto"),
            ("A Sky Full of Stars", "04:28", "Ghost Stories"),
            ("Magic", "04:45", "Ghost Stories"),
            ("Adventure of a Lifetime", "04:23", "A Head Full of Dreams"),
            ("Hymn for the Weekend", "04:18", "A Head Full of Dreams"),
            ("Something Just Like This", "04:07", "Memories...Do Not Open"),
            ("Orphans", "03:17", "Everyday Life"),
            ("Higher Power", "03:31", "Music of the Spheres"),
            ("My Universe", "03:48", "Music of the Spheres"),
            ("Humankind", "04:26", "Music of the Spheres"),
            ("People of the Pride", "03:37", "Music of the Spheres"),
        ],
    },
    {
        "name": "Dua Lipa",
        "country": "Reino Unido",
        "genre": "Dance pop",
        "description": "Artista pop británica con himnos bailables y giras internacionales.",
        "songs": [
            ("New Rules", "03:29", "Dua Lipa"),
            ("IDGAF", "03:38", "Dua Lipa"),
            ("Be the One", "03:22", "Dua Lipa"),
            ("Hotter Than Hell", "03:08", "Dua Lipa"),
            ("Blow Your Mind", "02:58", "Dua Lipa"),
            ("One Kiss", "03:35", "Dua Lipa: Complete Edition"),
            ("Electricity", "03:58", "Dua Lipa: Complete Edition"),
            ("Don't Start Now", "03:03", "Future Nostalgia"),
            ("Physical", "03:13", "Future Nostalgia"),
            ("Break My Heart", "03:41", "Future Nostalgia"),
            ("Levitating", "03:23", "Future Nostalgia"),
            ("Hallucinate", "03:28", "Future Nostalgia"),
            ("Love Again", "04:18", "Future Nostalgia"),
            ("Fever", "02:36", "Future Nostalgia"),
            ("We're Good", "02:45", "Future Nostalgia"),
            ("Cold Heart", "03:22", "The Lockdown Sessions"),
            ("Sweetest Pie", "03:21", "Sencillos y colaboraciones"),
            ("Dance the Night", "02:56", "Barbie The Album"),
            ("Houdini", "03:06", "Radical Optimism"),
            ("Training Season", "03:29", "Radical Optimism"),
        ],
    },
    {
        "name": "The Weeknd",
        "country": "Canadá",
        "genre": "R&B pop",
        "description": "Cantante canadiense de R&B y pop con espectaculos visuales de gran formato.",
        "songs": [
            ("Wicked Games", "05:25", "Trilogy"),
            ("The Morning", "05:12", "Trilogy"),
            ("Twenty Eight", "04:18", "Trilogy"),
            ("Often", "04:09", "Beauty Behind the Madness"),
            ("The Hills", "04:02", "Beauty Behind the Madness"),
            ("Can't Feel My Face", "03:35", "Beauty Behind the Madness"),
            ("In the Night", "03:55", "Beauty Behind the Madness"),
            ("Starboy", "03:50", "Starboy"),
            ("I Feel It Coming", "04:29", "Starboy"),
            ("Party Monster", "04:09", "Starboy"),
            ("Die for You", "04:20", "Starboy"),
            ("Call Out My Name", "03:48", "My Dear Melancholy"),
            ("Blinding Lights", "03:20", "After Hours"),
            ("Heartless", "03:18", "After Hours"),
            ("Save Your Tears", "03:35", "After Hours"),
            ("In Your Eyes", "03:57", "After Hours"),
            ("Take My Breath", "05:39", "Dawn FM"),
            ("Sacrifice", "03:08", "Dawn FM"),
            ("Out of Time", "03:34", "Dawn FM"),
            ("Less Than Zero", "03:31", "Dawn FM"),
        ],
    },
    {
        "name": "Beyonce",
        "country": "Estados Unidos",
        "genre": "Pop R&B",
        "description": "Icono del pop y R&B con giras de gran escala y repertorio lleno de clásicos.",
        "songs": [
            ("Crazy in Love", "03:56", "Dangerously in Love"),
            ("Baby Boy", "04:04", "Dangerously in Love"),
            ("Naughty Girl", "03:28", "Dangerously in Love"),
            ("Check on It", "03:30", "#1's"),
            ("Deja Vu", "04:00", "B'Day"),
            ("Irreplaceable", "03:47", "B'Day"),
            ("Beautiful Liar", "03:21", "B'Day"),
            ("If I Were a Boy", "04:09", "I Am... Sasha Fierce"),
            ("Single Ladies", "03:13", "I Am... Sasha Fierce"),
            ("Halo", "04:21", "I Am... Sasha Fierce"),
            ("Run the World", "03:56", "4"),
            ("Love on Top", "04:27", "4"),
            ("Drunk in Love", "05:23", "Beyonce"),
            ("XO", "03:36", "Beyonce"),
            ("Formation", "03:26", "Lemonade"),
            ("Sorry", "03:53", "Lemonade"),
            ("Hold Up", "03:41", "Lemonade"),
            ("Break My Soul", "04:38", "Renaissance"),
            ("Cuff It", "03:45", "Renaissance"),
            ("Texas Hold 'Em", "03:53", "Cowboy Carter"),
        ],
    },
    {
        "name": "Vetusta Morla",
        "country": "España",
        "genre": "Rock alternativo",
        "description": "Grupo madrileño de rock alternativo, habitual en festivales y grandes recintos.",
        "songs": [
            ("Copenhague", "04:48", "Un día en el mundo"),
            ("Valiente", "03:35", "Un día en el mundo"),
            ("Saharabbey Road", "04:31", "Un día en el mundo"),
            ("Un día en el mundo", "04:14", "Un día en el mundo"),
            ("La cuadratura del circulo", "03:43", "Un día en el mundo"),
            ("Mapas", "04:24", "Mapas"),
            ("Lo que te hace grande", "04:20", "Mapas"),
            ("Maldita dulzura", "04:08", "Mapas"),
            ("Baldosas amarillas", "04:26", "Mapas"),
            ("Los días raros", "06:21", "Mapas"),
            ("Golpe maestro", "04:08", "La deriva"),
            ("La deriva", "03:38", "La deriva"),
            ("Fuego", "03:47", "Mismo sitio, distinto lugar"),
            ("Deseame suerte", "04:06", "Mismo sitio, distinto lugar"),
            ("23 de junio", "04:02", "Mismo sitio, distinto lugar"),
            ("Consejo de sabios", "03:27", "Mismo sitio, distinto lugar"),
            ("Finisterre", "04:22", "Cable a tierra"),
            ("La virgen de la humanidad", "04:09", "Cable a tierra"),
            ("Corazón de lava", "03:40", "Cable a tierra"),
            ("Puentes", "04:12", "Cable a tierra"),
        ],
    },
    {
        "name": "Viva Suecia",
        "country": "España",
        "genre": "Indie rock",
        "description": "Banda murciana de indie rock con una presencia muy sólida en festivales españoles.",
        "songs": [
            ("Bien por ti", "04:03", "Otros principios fundamentales"),
            ("Hemos ganado tiempo", "03:44", "Otros principios fundamentales"),
            ("La voz del presidente", "03:52", "El amor de la clase que sea"),
            ("A donde ir", "03:41", "El milagro"),
            ("Lo que te mereces", "03:42", "El milagro"),
            ("El nudo y la esperanza", "04:10", "El milagro"),
            ("Piedad", "03:28", "El milagro"),
            ("Justo cuando el mundo apriete", "03:55", "El milagro"),
            ("No hemos aprendido nada", "03:27", "El milagro"),
            ("Amar el conflicto", "03:37", "El milagro"),
            ("Casi todo", "03:25", "El milagro"),
            ("Algúnos tenemos fe", "04:07", "El amor de la clase que sea"),
            ("El bien", "03:47", "El amor de la clase que sea"),
            ("La orilla", "03:53", "El amor de la clase que sea"),
            ("Hablar de nada", "03:36", "El amor de la clase que sea"),
            ("Gracias", "03:42", "El amor de la clase que sea"),
            ("Parar la tierra", "03:44", "El amor de la clase que sea"),
            ("No hemos inventado nada", "03:38", "El amor de la clase que sea"),
            ("Sangre", "03:35", "El amor de la clase que sea"),
            ("La parte dificil", "03:31", "El amor de la clase que sea"),
        ],
    },
    {
        "name": "Arctic Monkeys",
        "country": "Reino Unido",
        "genre": "Indie rock",
        "description": "Banda británica de rock con una trayectoria de festivales, arenas y giras mundiales.",
        "songs": [
            ("I Bet You Look Good on the Dancefloor", "02:53", "Whatever People Say I Am, That's What I'm Not"),
            ("Fake Tales of San Francisco", "02:57", "Whatever People Say I Am, That's What I'm Not"),
            ("When the Sun Goes Down", "03:20", "Whatever People Say I Am, That's What I'm Not"),
            ("A Certain Romance", "05:31", "Whatever People Say I Am, That's What I'm Not"),
            ("Brianstorm", "02:50", "Favourite Worst Nightmare"),
            ("Teddy Picker", "02:45", "Favourite Worst Nightmare"),
            ("Fluorescent Adolescent", "03:03", "Favourite Worst Nightmare"),
            ("505", "04:13", "Favourite Worst Nightmare"),
            ("Crying Lightning", "03:43", "Humbug"),
            ("Cornerstone", "03:18", "Humbug"),
            ("The Hellcat Spangled Shalalala", "03:00", "Suck It and See"),
            ("Don't Sit Down 'Cause I've Moved Your Chair", "03:04", "Suck It and See"),
            ("R U Mine?", "03:21", "AM"),
            ("Do I Wanna Know?", "04:32", "AM"),
            ("Arabella", "03:27", "AM"),
            ("Why'd You Only Call Me When You're High?", "02:41", "AM"),
            ("Snap Out of It", "03:13", "AM"),
            ("Four Out of Five", "05:12", "Tranquility Base Hotel & Casino"),
            ("There'd Better Be a Mirrorball", "04:25", "The Car"),
            ("Body Paint", "04:50", "The Car"),
        ],
    },
]

CONCERT_PLANS = [
    ("Rosalia", "WiZink Center", "Rosalia en Madrid", date(2026, 4, 18), "Gira 2026", "Primera parada española con producción visual y tramo Motomami."),
    ("Rosalia", "Palau Sant Jordi", "Rosalia en Barcelona", date(2026, 4, 21), "Gira 2026", "Segunda noche de la gira, muy esperada por el público de casa."),
    ("Rosalia", "Foro Sol", "Rosalia en Ciudad de México", date(2026, 4, 28), "Gira 2026", "Salto latinoamericano con setlist pensado para estadio."),
    ("Bad Bunny", "Foro Sol", "Bad Bunny en Ciudad de México", date(2026, 5, 2), "Debí Tirar Más Fotos Tour", "Arranque latino con bloque de reggaeton y canciones recientes."),
    ("Bad Bunny", "Estadio River Plate", "Bad Bunny en Buenos Aires", date(2026, 5, 6), "Debí Tirar Más Fotos Tour", "Parada argentina de la misma gira con repertorio muy coreado."),
    ("Bad Bunny", "Estadio Nacional", "Bad Bunny en Santiago", date(2026, 5, 10), "Debí Tirar Más Fotos Tour", "Cierre del tramo sur con setlist de estadio."),
    ("Quevedo", "WiZink Center", "Quevedo en Madrid", date(2026, 5, 14), "Buenas Noches Tour", "Primera noche fuerte de la gira con público muy fan."),
    ("Quevedo", "Palau Sant Jordi", "Quevedo en Barcelona", date(2026, 5, 17), "Buenas Noches Tour", "Segunda parada seguida, pensada para cantar los singles grandes."),
    ("Quevedo", "Auditorio de Castrelos", "Quevedo en Vigo", date(2026, 5, 21), "Buenas Noches Tour", "Fecha al aire libre con setlist muy festivalero."),
    ("Quevedo", "Bilbao Exhibition Centre", "Quevedo en Bilbao", date(2026, 5, 24), "Buenas Noches Tour", "Tramo norte de la gira con bloque urbano y cierre emocional."),
    ("Quevedo", "Coliseum A Coruña", "El Baifo A Coruña", date(2026, 5, 27), "Buenas Noches Tour", "Fecha gallega de la gira, muy pensada para seguidores de sus temas más coreados."),
    ("Quevedo", "Foro Sol", "Quevedo en Ciudad de México", date(2026, 5, 31), "Buenas Noches Tour", "Primer gran concierto latinoamericano del tramo internacional."),
    ("Taylor Swift", "Estadio Metropolitano", "Taylor Swift en Madrid", date(2026, 6, 4), "The Eras Tour 2026", "Repaso completo por eras con setlist largo y muchos cambios de bloque."),
    ("Taylor Swift", "O2 Arena", "Taylor Swift en Londres", date(2026, 6, 8), "The Eras Tour 2026", "Parada europea muy seguida por fans internacionales."),
    ("Taylor Swift", "Madison Square Garden", "Taylor Swift en Nueva York", date(2026, 6, 14), "The Eras Tour 2026", "Concierto especial de la gira en Nueva York."),
    ("Coldplay", "Estadio La Cartuja", "Coldplay en Sevilla", date(2026, 6, 18), "Music of the Spheres World Tour", "Noche de pulseras, luces y coros masivos."),
    ("Coldplay", "Estadio Nacional", "Coldplay en Santiago", date(2026, 6, 22), "Music of the Spheres World Tour", "Parada muy cercana dentro del tramo internacional."),
    ("Coldplay", "O2 Arena", "Coldplay en Londres", date(2026, 6, 27), "Music of the Spheres World Tour", "Concierto de arena con repertorio de grandes himnos."),
    ("Dua Lipa", "Palau Sant Jordi", "Dua Lipa en Barcelona", date(2026, 7, 1), "Radical Optimism Tour", "Inicio español con pop bailable y producción elegante."),
    ("Dua Lipa", "WiZink Center", "Dua Lipa en Madrid", date(2026, 7, 4), "Radical Optimism Tour", "Segunda fecha española con bloque disco-pop muy marcado."),
    ("Dua Lipa", "Accor Arena", "Dua Lipa en París", date(2026, 7, 8), "Radical Optimism Tour", "Continuación europea de la gira con repertorio reciente."),
    ("The Weeknd", "Estadio Metropolitano", "The Weeknd en Madrid", date(2026, 7, 12), "After Hours Til Dawn Tour", "Directo nocturno con transiciones de R&B y pop oscuro."),
    ("The Weeknd", "Foro Sol", "The Weeknd en Ciudad de México", date(2026, 7, 17), "After Hours Til Dawn Tour", "Parada mexicana con escenografía de estadio."),
    ("The Weeknd", "Madison Square Garden", "The Weeknd en Nueva York", date(2026, 7, 22), "After Hours Til Dawn Tour", "Fecha estadounidense con muchos singles esperados."),
    ("Beyonce", "Estadio Metropolitano", "Beyonce en Madrid", date(2026, 7, 26), "Cowboy Carter & Renaissance Tour", "Concierto de gran producción con mezcla de country, pop y R&B."),
    ("Beyonce", "O2 Arena", "Beyonce en Londres", date(2026, 7, 30), "Cowboy Carter & Renaissance Tour", "Segunda parada europea con banda completa y coreografías."),
    ("Beyonce", "Madison Square Garden", "Beyonce en Nueva York", date(2026, 8, 4), "Cowboy Carter & Renaissance Tour", "Cierre de tramo con repertorio amplio."),
    ("Vetusta Morla", "WiZink Center", "Vetusta Morla en Madrid", date(2026, 8, 8), "Cable a Tierra 2026", "Rock alternativo con público fiel y cierre largo."),
    ("Vetusta Morla", "Auditorio de Castrelos", "Vetusta Morla en Vigo", date(2026, 8, 11), "Cable a Tierra 2026", "Fecha al aire libre dentro de la misma gira."),
    ("Vetusta Morla", "Bilbao Exhibition Centre", "Vetusta Morla en Bilbao", date(2026, 8, 15), "Cable a Tierra 2026", "Parada norte con repertorio de clásicos y disco reciente."),
    ("Viva Suecia", "WiZink Center", "Viva Suecia en Madrid", date(2026, 8, 19), "El Amor de la Clase que Sea Tour", "Concierto grande de indie rock con mucho público habitual."),
    ("Viva Suecia", "Auditorio de Castrelos", "Viva Suecia en Vigo", date(2026, 8, 22), "El Amor de la Clase que Sea Tour", "Fecha seguida con ambiente festivalero."),
    ("Viva Suecia", "Bilbao Exhibition Centre", "Viva Suecia en Bilbao", date(2026, 8, 26), "El Amor de la Clase que Sea Tour", "Tramo norte de la gira con repertorio intenso."),
    ("Arctic Monkeys", "Palau Sant Jordi", "Arctic Monkeys en Barcelona", date(2026, 8, 30), "The Car Tour 2026", "Rock britanico con setlist de varias etapas."),
    ("Arctic Monkeys", "O2 Arena", "Arctic Monkeys en Londres", date(2026, 9, 3), "The Car Tour 2026", "Parada de arena con clásicos de AM."),
    ("Arctic Monkeys", "Madison Square Garden", "Arctic Monkeys en Nueva York", date(2026, 9, 9), "The Car Tour 2026", "Cierre internacional con mezcla de temas antiguos y recientes."),
]

LEGACY_CONCERT_TITLES = {
    "Rosalia en Ciudad de Mexico",
    "Bad Bunny en Ciudad de Mexico",
    "Quevedo en Ciudad de Mexico",
    "The Weeknd en Ciudad de Mexico",
    "Dua Lipa en Paris",
}

LEGACY_VENUES = {
    ("Foro Sol", "Ciudad de Mexico", "Mexico"),
    ("Accor Arena", "Paris", "Francia"),
}

LEGACY_SONG_TITLES = {"Corazon de lava"}


def get_or_create(cls, predicate, factory):
    existing = find_first(cls, predicate)
    if existing:
        return existing
    return save(factory())


def seed():
    """Create a broad demo dataset for manual testing without duplicating records."""
    with app.app_context():
        admin_name, admin_email, admin_password = ADMIN_CREDENTIALS
        admin = get_or_create(
            User,
            lambda user: user.email == admin_email,
            lambda: User(admin_name, admin_email, admin_password, is_admin=True),
        )
        if not getattr(admin, "is_admin", False):
            admin.is_admin = True
            save(admin)

        users = {}
        for name, email, password in NORMAL_USERS:
            users[email] = get_or_create(
                User,
                lambda user, email=email: user.email == email,
                lambda name=name, email=email, password=password: User(name, email, password),
            )

        venues = {}
        for name, city, country, capacity in VENUES:
            venue = get_or_create(
                Venue,
                lambda venue, name=name, city=city: venue.name == name and venue.city == city,
                lambda name=name, city=city, country=country, capacity=capacity: Venue(name, city, country, capacity, admin.id),
            )
            if not getattr(venue, "owner_id", None):
                venue.owner_id = admin.id
            venue.country = country
            save(venue)
            venues[name] = venue

        artists = {}
        songs_by_artist = {}
        songs_by_title = {}
        for artist_data in ARTISTS:
            artist = get_or_create(
                Artist,
                lambda artist, artist_data=artist_data: artist.name == artist_data["name"],
                lambda artist_data=artist_data: Artist(
                    artist_data["name"],
                    artist_data["country"],
                    artist_data["genre"],
                    artist_data["description"],
                    admin.id,
                ),
            )
            if not getattr(artist, "owner_id", None):
                artist.owner_id = admin.id
            artist.country = artist_data["country"]
            artist.genre = artist_data["genre"]
            artist.description = artist_data["description"]
            save(artist)
            artists[artist.name] = artist
            songs_by_artist[artist.name] = []
            songs_by_title[artist.name] = {}

            for title, duration, album in artist_data["songs"]:
                song = get_or_create(
                    Song,
                    lambda song, title=title, artist=artist: song.title == title and song.artist_id == artist.id,
                    lambda title=title, duration=duration, album=album, artist=artist: Song(title, artist.id, duration, album, admin.id),
                )
                if not getattr(song, "owner_id", None):
                    song.owner_id = admin.id
                song.duration = duration
                song.album = album
                save(song)
                songs_by_artist[artist.name].append(song)
                songs_by_title[artist.name][title] = song

        concerts = []
        concerts_by_title = {}
        for artist_name, venue_name, title, concert_date, tour, notes in CONCERT_PLANS:
            artist = artists[artist_name]
            venue = venues[venue_name]
            concert = get_or_create(
                Concert,
                lambda concert, title=title: concert.title == title,
                lambda artist=artist, venue=venue, title=title, concert_date=concert_date, tour=tour, notes=notes: Concert(
                    title,
                    artist.id,
                    venue.id,
                    concert_date,
                    tour,
                    notes,
                    admin.id,
                ),
            )
            if not getattr(concert, "owner_id", None):
                concert.owner_id = admin.id
            concert.artist_id = artist.id
            concert.venue_id = venue.id
            concert.concert_date = concert_date
            concert.tour = tour
            concert.notes = notes
            save(concert)
            concerts.append(concert)
            concerts_by_title[title] = concert

        for like in all_of(SetlistLike):
            delete(like)
        for item in all_of(SetlistItem):
            delete(item)
        for user_setlist in all_of(UserSetlist):
            delete(user_setlist)
        for concert in all_of(Concert):
            if concert.title in LEGACY_CONCERT_TITLES:
                delete(concert)
        for venue in all_of(Venue):
            if (venue.name, venue.city, venue.country) in LEGACY_VENUES:
                delete(venue)
        for song in all_of(Song):
            if song.title in LEGACY_SONG_TITLES:
                delete(song)

        setlist_specs = [
            ("lucia.martin@example.com", "Rosalia en Madrid", "Motomami desde pista", ["Saoko", "Candy", "La fama", "Bulerias", "Hentai", "Chicken Teriyaki", "Bizcochito", "Despecha", "Con altura", "Malamente", "Pienso en tu mira", "Di mi nombre"]),
            ("daniel.garcia@example.com", "Rosalia en Barcelona", "Rosalia en casa", ["Malamente", "Aute Cuture", "Con altura", "Yo x ti tu x mi", "Juro que", "Saoko", "Candy", "La fama", "Tuya", "LLYLM", "Despecha"]),
            ("marta.lopez@example.com", "Bad Bunny en Ciudad de México", "Perreo en Foro Sol", ["Moscow Mule", "Titi me pregunto", "Me porto bonito", "Ojitos lindos", "Neverita", "Callaita", "Safaera", "Yo perreo sola", "Dakiti", "Yonaguni", "Where She Goes"]),
            ("javier.ruiz@example.com", "Bad Bunny en Buenos Aires", "Un verano en River", ["Estamos bien", "MIA", "Caro", "Callaita", "Vete", "La dificil", "Safaera", "La santa", "Titi me pregunto", "Me porto bonito", "Neverita"]),
            ("paula.sanchez@example.com", "Taylor Swift en Madrid", "Eras desde Madrid", ["Love Story", "You Belong With Me", "Enchanted", "All Too Well", "Shake It Off", "Blank Space", "Style", "Delicate", "Lover", "Cruel Summer", "Anti-Hero", "Karma"]),
            ("sergio.romero@example.com", "Taylor Swift en Londres", "Reputation memories", ["Look What You Made Me Do", "Delicate", "Bad Blood", "Style", "Blank Space", "Shake It Off", "I Knew You Were Trouble", "All Too Well", "Love Story", "Enchanted"]),
            ("elena.navarro@example.com", "Coldplay en Sevilla", "Pulseras en La Cartuja", ["Higher Power", "Humankind", "Paradise", "The Scientist", "Viva la Vida", "Hymn for the Weekend", "A Sky Full of Stars", "Yellow", "Clocks", "Fix You", "My Universe"]),
            ("alvaro.torres@example.com", "Coldplay en Santiago", "Cielo lleno de estrellas", ["Yellow", "In My Place", "The Scientist", "Clocks", "Fix You", "Viva la Vida", "Paradise", "Adventure of a Lifetime", "A Sky Full of Stars", "My Universe"]),
            ("nerea.gil@example.com", "Dua Lipa en Barcelona", "Future Nostalgia BCN", ["Don't Start Now", "Physical", "Break My Heart", "Levitating", "Hallucinate", "Love Again", "Fever", "New Rules", "IDGAF", "Dance the Night", "Houdini"]),
            ("hugo.moreno@example.com", "Dua Lipa en Madrid", "Noche disco pop", ["New Rules", "One Kiss", "Electricity", "Don't Start Now", "Physical", "Break My Heart", "Levitating", "Cold Heart", "Dance the Night", "Training Season"]),
            ("claudia.vega@example.com", "The Weeknd en Madrid", "After Hours Madrid", ["Take My Breath", "Sacrifice", "Heartless", "Can't Feel My Face", "The Hills", "Often", "Starboy", "I Feel It Coming", "Blinding Lights", "Save Your Tears", "Less Than Zero"]),
            ("mario.castillo@example.com", "The Weeknd en Ciudad de México", "Luces rojas en Foro Sol", ["Wicked Games", "The Morning", "Often", "The Hills", "Can't Feel My Face", "Starboy", "Die for You", "Call Out My Name", "Blinding Lights", "Out of Time"]),
            ("irene.ortega@example.com", "Beyonce en Madrid", "Renaissance club", ["Break My Soul", "Cuff It", "Crazy in Love", "Deja Vu", "Run the World", "Love on Top", "Drunk in Love", "Formation", "Halo", "Texas Hold 'Em"]),
            ("diego.molina@example.com", "Beyonce en Londres", "Queen B en Londres", ["Crazy in Love", "Baby Boy", "Irreplaceable", "Single Ladies", "Halo", "Run the World", "Love on Top", "Drunk in Love", "Formation", "Sorry", "Hold Up"]),
            ("sara.ramos@example.com", "Vetusta Morla en Madrid", "Cable a Tierra Madrid", ["Finisterre", "La virgen de la humanidad", "Corazón de lava", "Puentes", "Copenhague", "Valiente", "Mapas", "Maldita dulzura", "Golpe maestro", "23 de junio", "Los días raros"]),
            ("adrian.flores@example.com", "Vetusta Morla en Vigo", "Castrelos alternativo", ["Valiente", "Copenhague", "Saharabbey Road", "Un día en el mundo", "Mapas", "Lo que te hace grande", "La deriva", "Fuego", "23 de junio", "Finisterre"]),
            ("carmen.vidal@example.com", "Viva Suecia en Madrid", "Viva Suecia desde el centro", ["La voz del presidente", "Bien por ti", "A donde ir", "Lo que te mereces", "El nudo y la esperanza", "Piedad", "Justo cuando el mundo apriete", "No hemos aprendido nada", "Amar el conflicto", "Gracias"]),
            ("raul.medina@example.com", "Viva Suecia en Vigo", "Indie en Castrelos", ["Bien por ti", "Hemos ganado tiempo", "La voz del presidente", "A donde ir", "El bien", "La orilla", "Hablar de nada", "Parar la tierra", "Sangre", "La parte dificil"]),
            ("laura.campos@example.com", "Arctic Monkeys en Barcelona", "The Car Barcelona", ["There'd Better Be a Mirrorball", "Body Paint", "Do I Wanna Know?", "R U Mine?", "Arabella", "Why'd You Only Call Me When You're High?", "505", "Fluorescent Adolescent", "Brianstorm", "I Bet You Look Good on the Dancefloor"]),
            ("pablo.herrera@example.com", "Arctic Monkeys en Londres", "AM classics", ["I Bet You Look Good on the Dancefloor", "When the Sun Goes Down", "Brianstorm", "Fluorescent Adolescent", "505", "Crying Lightning", "Cornerstone", "R U Mine?", "Do I Wanna Know?", "Snap Out of It", "Body Paint"]),
        ]

        setlist_titles = [
            "Setlist completa",
            "Setlist de pista",
            "Orden del concierto",
            "Repertorio principal",
            "Lista del directo",
        ]
        setlist_notes = [
            "Aportación de usuario con el orden de canciones del concierto.",
            "Lista creada para dejar registrado el repertorio de esta fecha.",
            "Setlist colaborativa con los temas principales del directo.",
            "Registro de canciones asociado a este concierto y a la gira.",
            "Repertorio ordenado para consultar esta fecha dentro del archivo.",
        ]
        all_user_emails = list(users.keys())
        plan_by_title = {
            title: (artist_name, venue_name, concert_date)
            for artist_name, venue_name, title, concert_date, *_ in CONCERT_PLANS
        }
        for plan_index, (artist_name, venue_name, concert_title, concert_date, *_rest) in enumerate(CONCERT_PLANS):
            artist_songs = songs_by_artist[artist_name]
            extra_count = 3 if artist_name == "Quevedo" else 2
            for variant in range(extra_count):
                start = (plan_index * 3 + variant * 5) % len(artist_songs)
                rotated_songs = artist_songs[start:] + artist_songs[:start]
                selected_titles = [song.title for song in rotated_songs[:12]]
                email = all_user_emails[(plan_index + variant * 7) % len(all_user_emails)]
                title = f"{setlist_titles[(plan_index + variant) % len(setlist_titles)]} - {venue_name}"
                notes = setlist_notes[(plan_index + variant) % len(setlist_notes)]
                setlist_specs.append((email, concert_title, title, notes, selected_titles))

        created_setlists = []
        for spec in setlist_specs:
            if len(spec) == 4:
                email, concert_title, setlist_title, song_titles = spec
                artist_name, venue_name, _concert_date = plan_by_title.get(concert_title, ("este artista", "este recinto", TODAY))
                notes = f"Setlist aportada por usuarios para documentar el repertorio de {artist_name} en {venue_name}."
            else:
                email, concert_title, setlist_title, notes, song_titles = spec
            user = users[email]
            concert = concerts_by_title[concert_title]
            artist = next(artist for artist in artists.values() if artist.id == concert.artist_id)
            user_setlist = get_or_create(
                UserSetlist,
                lambda item, concert=concert, user=user, setlist_title=setlist_title: (
                    item.concert_id == concert.id and item.user_id == user.id and item.title == setlist_title
                ),
                lambda concert=concert, user=user, setlist_title=setlist_title: UserSetlist(
                    concert.id,
                    user.id,
                    setlist_title,
                    notes,
                ),
            )
            user_setlist.notes = notes
            save(user_setlist)
            created_setlists.append((user_setlist, user))
            for position, song_title in enumerate(song_titles, start=1):
                song = songs_by_title[artist.name].get(song_title)
                if song is None:
                    continue
                item = get_or_create(
                    SetlistItem,
                    lambda item, user_setlist=user_setlist, song=song: (
                        getattr(item, "user_setlist_id", None) == user_setlist.id and item.song_id == song.id
                    ),
                    lambda user_setlist=user_setlist, song=song, position=position: SetlistItem(
                        user_setlist.id,
                        song.id,
                        position,
                        "Principal",
                        "",
                    ),
                )
                item.position = position
                save(item)

        user_values = list(users.values())
        for index, (user_setlist, owner) in enumerate(created_setlists):
            likes_to_create = 3 + (index % 8)
            for offset in range(likes_to_create):
                user = user_values[(index + 2 + offset * 3) % len(user_values)]
                if user.id == owner.id:
                    user = user_values[(index + 3 + offset * 3) % len(user_values)]
                get_or_create(
                    SetlistLike,
                    lambda item, user_setlist=user_setlist, user=user: (
                        item.user_setlist_id == user_setlist.id and item.user_id == user.id
                    ),
                    lambda user_setlist=user_setlist, user=user: SetlistLike(
                        user_setlist.id,
                        user.id,
                    ),
                )


def print_credentials():
    print("Credenciales disponibles para entrar en la aplicación:")
    print()
    print("ADMIN")
    print(f"- {ADMIN_CREDENTIALS[0]} | {ADMIN_CREDENTIALS[1]} | {ADMIN_CREDENTIALS[2]}")
    print()
    print("USUARIOS")
    for name, email, password in NORMAL_USERS:
        print(f"- {name} | {email} | {password}")


if __name__ == "__main__":
    seed()
    print("Base de datos musical ampliada y actualizada.")
    print_credentials()
