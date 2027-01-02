# Story ("timeline") order for franchises where it differs from release order.
# Each entry: (type, title, release year). Types: film, show, game, book, manga.
# Only titles whose place in the story is well established are listed; anything else
# from the franchise is shown after them, in release order, until it is placed here.
T = {}

T["Marvel Cinematic Universe"] = ("Disney's official timeline order", [
 ("film","Captain America: The First Avenger",2011),("show","Agent Carter",2015),("film","Captain Marvel",2019),
 ("film","Iron Man",2008),("film","Iron Man 2",2010),("film","The Incredible Hulk",2008),("film","Thor",2011),
 ("film","The Avengers",2012),("film","Iron Man 3",2013),("film","Thor: The Dark World",2013),
 ("film","Captain America: The Winter Soldier",2014),("film","Guardians of the Galaxy",2014),("film","Guardians of the Galaxy Vol. 2",2017),
 ("film","Avengers: Age of Ultron",2015),("film","Ant-Man",2015),("film","Captain America: Civil War",2016),("film","Black Widow",2021),
 ("film","Black Panther",2018),("film","Spider-Man: Homecoming",2017),("film","Doctor Strange",2016),("film","Thor: Ragnarok",2017),
 ("film","Ant-Man and the Wasp",2018),("film","Avengers: Infinity War",2018),("film","Avengers: Endgame",2019),
 ("show","Loki",2021),("show","What If...?",2021),("show","WandaVision",2021),("film","Shang-Chi and the Legend of the Ten Rings",2021),
 ("show","The Falcon and the Winter Soldier",2021),("film","Eternals",2021),("film","Spider-Man: Far From Home",2019),
 ("film","Spider-Man: No Way Home",2021),("film","Doctor Strange in the Multiverse of Madness",2022),("show","Hawkeye",2021),
 ("show","Moon Knight",2022),("film","Black Panther: Wakanda Forever",2022),("show","Echo",2024),("show","She-Hulk: Attorney at Law",2022),
 ("show","Ms. Marvel",2022),("film","Thor: Love and Thunder",2022),("film","Werewolf by Night",2022),
 ("film","The Guardians of the Galaxy Holiday Special",2022),("film","Ant-Man and the Wasp: Quantumania",2023),
 ("film","Guardians of the Galaxy Vol. 3",2023),("show","Secret Invasion",2023),("film","The Marvels",2023),
 ("film","Deadpool & Wolverine",2024),("show","Agatha All Along",2024),("film","Captain America: Brave New World",2025),
 ("show","Daredevil: Born Again",2025),("film","Thunderbolts*",2025),("show","Ironheart",2025),("show","Wonder Man",2026),
 ("film","The Fantastic Four: First Steps",2025),("film","Spider-Man: Brand New Day",2026),("film","Avengers: Doomsday",2026)])

T["Star Wars"] = ("In-universe order of the canon films, series and story games", [
 ("show","The Acolyte",2024),("film","Star Wars: Episode I – The Phantom Menace",1999),("film","Star Wars: Episode II – Attack of the Clones",2002),
 ("film","Star Wars: The Clone Wars",2008),("show","Star Wars: The Clone Wars",2008),("show","Tales of the Jedi",2022),
 ("film","Star Wars: Episode III – Revenge of the Sith",2005),("show","Star Wars: The Bad Batch",2021),("show","Tales of the Empire",2024),
 ("game","Star Wars Jedi: Fallen Order",2019),("film","Solo: A Star Wars Story",2018),("show","Obi-Wan Kenobi",2022),
 ("game","Star Wars Jedi: Survivor",2023),("show","Andor",2022),("show","Star Wars Rebels",2014),("film","Rogue One",2016),
 ("film","Star Wars",1977),("film","The Empire Strikes Back",1980),("game","Star Wars Outlaws",2024),("film","Return of the Jedi",1983),
 ("game","Star Wars: Squadrons",2020),("show","The Mandalorian",2019),("show","The Book of Boba Fett",2021),("show","Ahsoka",2023),
 ("show","Star Wars: Skeleton Crew",2024),("film","The Mandalorian and Grogu",2026),("show","Star Wars Resistance",2018),
 ("film","Star Wars: The Force Awakens",2015),("film","Star Wars: The Last Jedi",2017),("film","Star Wars: The Rise of Skywalker",2019)])

T["X-Men"] = ("In-story order of the Fox X-Men films", [
 ("film","X-Men: First Class",2011),("film","X-Men Origins: Wolverine",2009),("film","X-Men: Days of Future Past",2014),
 ("film","X-Men: Apocalypse",2016),("film","Dark Phoenix",2019),("film","X-Men",2000),("film","X2",2003),
 ("film","X-Men: The Last Stand",2006),("film","The Wolverine",2013),("film","Deadpool",2016),("film","Deadpool 2",2018),
 ("film","The New Mutants",2020),("film","Logan",2017)])

T["Star Trek"] = ("In-universe order (each series placed where it starts)", [
 ("show","Star Trek: Enterprise",2001),("show","Star Trek: Discovery",2017),("show","Star Trek: Strange New Worlds",2022),
 ("show","Star Trek: The Original Series",1966),("film","Star Trek",2009),("film","Star Trek Into Darkness",2013),("film","Star Trek Beyond",2016),
 ("show","Star Trek: The Animated Series",1973),("film","Star Trek: The Motion Picture",1979),("film","Star Trek II: The Wrath of Khan",1982),
 ("film","Star Trek III: The Search for Spock",1984),("film","Star Trek IV: The Voyage Home",1986),("film","Star Trek V: The Final Frontier",1989),
 ("film","Star Trek VI: The Undiscovered Country",1991),("film","Star Trek: Section 31",2025),("show","Star Trek: The Next Generation",1987),("show","Star Trek: Deep Space Nine",1993),
 ("show","Star Trek: Voyager",1995),("film","Star Trek Generations",1994),("film","Star Trek: First Contact",1996),
 ("film","Star Trek: Insurrection",1998),("film","Star Trek: Nemesis",2002),("show","Star Trek: Lower Decks",2020),
 ("show","Star Trek: Prodigy",2021),("show","Star Trek: Picard",2020),
 ("show","Star Trek: Starfleet Academy",2026)])

T["Wizarding World"] = ("Story order of the books, films and games", [
 ("game","Hogwarts Legacy",2023),("film","Fantastic Beasts and Where to Find Them",2016),("film","Fantastic Beasts: The Crimes of Grindelwald",2018),
 ("film","Fantastic Beasts: The Secrets of Dumbledore",2022),
 ("book","Harry Potter and the Philosopher's Stone",1997),("film","Harry Potter and the Philosopher's Stone",2001),
 ("book","Harry Potter and the Chamber of Secrets",1998),("film","Harry Potter and the Chamber of Secrets",2002),
 ("book","Harry Potter and the Prisoner of Azkaban",1999),("film","Harry Potter and the Prisoner of Azkaban",2004),
 ("book","Harry Potter and the Goblet of Fire",2000),("film","Harry Potter and the Goblet of Fire",2005),
 ("book","Harry Potter and the Order of the Phoenix",2003),("film","Harry Potter and the Order of the Phoenix",2007),
 ("book","Harry Potter and the Half-Blood Prince",2005),("film","Harry Potter and the Half-Blood Prince",2009),
 ("book","Harry Potter and the Deathly Hallows",2007),("film","Harry Potter and the Deathly Hallows – Part 1",2010),
 ("film","Harry Potter and the Deathly Hallows – Part 2",2011),("book","Harry Potter and the Cursed Child",2016)])

T["Middle-earth"] = ("Story order, from the First Age to the end of the Third", [
 ("book","The Silmarillion",1977),("book","The Children of Húrin",2007),("show","The Lord of the Rings: The Rings of Power",2022),
 ("film","The Lord of the Rings: The War of the Rohirrim",2024),("book","The Hobbit",1937),
 ("film","The Hobbit: An Unexpected Journey",2012),("film","The Hobbit: The Desolation of Smaug",2013),("film","The Hobbit: The Battle of the Five Armies",2014),
 ("game","Middle-earth: Shadow of Mordor",2014),("game","Middle-earth: Shadow of War",2017),
 ("book","The Fellowship of the Ring",1954),("film","The Lord of the Rings: The Fellowship of the Ring",2001),
 ("book","The Two Towers",1954),("film","The Lord of the Rings: The Two Towers",2002),
 ("book","The Return of the King",1955),("film","The Lord of the Rings: The Return of the King",2003)])

T["Alien"] = ("In-universe order", [
 ("film","Prometheus",2012),("film","Alien: Covenant",2017),("show","Alien: Earth",2025),("film","Alien",1979),
 ("game","Alien: Isolation",2014),("film","Alien: Romulus",2024),("film","Aliens",1986),("film","Alien 3",1992),("film","Alien Resurrection",1997)])

T["Predator"] = ("In-universe order", [
 ("film","Predator: Killer of Killers",2025),("film","Prey",2022),("film","Predator",1987),("film","Predator 2",1990),
 ("film","Predators",2010),("film","The Predator",2018),("film","Predator: Badlands",2025)])

T["Monsterverse"] = ("In-universe order", [
 ("film","Kong: Skull Island",2017),("show","Monarch: Legacy of Monsters",2023),("film","Godzilla",2014),
 ("film","Godzilla: King of the Monsters",2019),("show","Skull Island",2023),("film","Godzilla vs. Kong",2021),
 ("film","Godzilla x Kong: The New Empire",2024)])

T["The Conjuring Universe"] = ("In-universe order", [
 ("film","The Nun",2018),("film","Annabelle: Creation",2017),("film","The Nun II",2023),("film","Annabelle",2014),
 ("film","The Conjuring",2013),("film","Annabelle Comes Home",2019),("film","The Curse of La Llorona",2019),
 ("film","The Conjuring 2",2016),("film","The Conjuring: The Devil Made Me Do It",2021),("film","The Conjuring: Last Rites",2025)])

T["DC Extended Universe"] = ("In-universe order", [
 ("film","Wonder Woman",2017),("film","Wonder Woman 1984",2020),("film","Man of Steel",2013),("film","Batman v Superman: Dawn of Justice",2016),
 ("film","Suicide Squad",2016),("film","Justice League",2017),("film","Zack Snyder's Justice League",2021),("film","Aquaman",2018),
 ("film","Shazam!",2019),("film","Birds of Prey",2020),("film","The Suicide Squad",2021),("show","Peacemaker",2022),
 ("film","Black Adam",2022),("film","Shazam! Fury of the Gods",2023),("film","The Flash",2023),("film","Blue Beetle",2023),
 ("film","Aquaman and the Lost Kingdom",2023)])

T["Breaking Bad"] = ("Story order", [
 ("show","Better Call Saul",2015),("show","Breaking Bad",2008),("film","El Camino: A Breaking Bad Movie",2019)])

T["A Song of Ice and Fire"] = ("Story order of the Westeros books and series", [
 ("book","Fire & Blood",2018),("show","House of the Dragon",2022),("book","A Knight of the Seven Kingdoms",2015),
 ("show","A Knight of the Seven Kingdoms",2026),("book","A Game of Thrones",1996),("show","Game of Thrones",2011),
 ("book","A Clash of Kings",1998),("book","A Storm of Swords",2000),("book","A Feast for Crows",2005),("book","A Dance with Dragons",2011)])

T["The Walking Dead"] = ("Story order of the TV universe (each series placed where it starts)", [
 ("show","Fear the Walking Dead",2015),("show","The Walking Dead",2010),("show","The Walking Dead: World Beyond",2020),
 ("show","Tales of the Walking Dead",2022),("show","The Walking Dead: Dead City",2023),("show","The Walking Dead: Daryl Dixon",2023),
 ("show","The Walking Dead: The Ones Who Live",2024)])

T["Dune"] = ("Story order", [
 ("show","Dune: Prophecy",2024),("book","Dune",1965),("film","Dune",1984),("film","Dune",2021),("film","Dune: Part Two",2024),
 ("book","Dune Messiah",1969),("film","Dune: Part Three",2026),("book","Children of Dune",1976),("book","God Emperor of Dune",1981),
 ("book","Heretics of Dune",1984),("book","Chapterhouse: Dune",1985)])

T["The Chronicles of Narnia"] = ("Story order", [
 ("book","The Magician's Nephew",1955),("book","The Lion, the Witch and the Wardrobe",1950),
 ("film","The Chronicles of Narnia: The Lion, the Witch and the Wardrobe",2005),("book","The Horse and His Boy",1954),
 ("book","Prince Caspian",1951),("film","The Chronicles of Narnia: Prince Caspian",2008),("book","The Voyage of the Dawn Treader",1952),
 ("film","The Chronicles of Narnia: The Voyage of the Dawn Treader",2010),("book","The Silver Chair",1953),("book","The Last Battle",1956)])

T["Avatar: The Last Airbender"] = ("Story order", [
 ("show","Avatar: The Last Airbender",2005),("film","The Last Airbender",2010),("show","Avatar: The Last Airbender",2024),
 ("show","The Legend of Korra",2012)])

T["The Hunger Games"] = ("Story order of the books and films", [
 ("book","The Ballad of Songbirds and Snakes",2020),("film","The Hunger Games: The Ballad of Songbirds & Snakes",2023),
 ("book","Sunrise on the Reaping",2025),("film","The Hunger Games: Sunrise on the Reaping",2026),
 ("book","The Hunger Games",2008),("film","The Hunger Games",2012),("book","Catching Fire",2009),("film","The Hunger Games: Catching Fire",2013),
 ("book","Mockingjay",2010),("film","The Hunger Games: Mockingjay – Part 1",2014),("film","The Hunger Games: Mockingjay – Part 2",2015)])

T["The Maze Runner"] = ("Story order", [
 ("book","The Kill Order",2012),("book","The Fever Code",2016),("book","The Maze Runner",2009),("film","The Maze Runner",2014),
 ("book","The Scorch Trials",2010),("film","Maze Runner: The Scorch Trials",2015),("book","The Death Cure",2011),("film","Maze Runner: The Death Cure",2018)])

T["Indiana Jones"] = ("Story order", [
 ("show","The Young Indiana Jones Chronicles",1992),("film","Indiana Jones and the Temple of Doom",1984),("film","Raiders of the Lost Ark",1981),
 ("game","Indiana Jones and the Great Circle",2024),("film","Indiana Jones and the Last Crusade",1989),
 ("film","Indiana Jones and the Kingdom of the Crystal Skull",2008),("film","Indiana Jones and the Dial of Destiny",2023)])

T["Fast & Furious"] = ("Story order (Tokyo Drift happens after Fast & Furious 6)", [
 ("film","The Fast and the Furious",2001),("film","2 Fast 2 Furious",2003),("film","Fast & Furious",2009),("film","Fast Five",2011),
 ("film","Fast & Furious 6",2013),("film","The Fast and the Furious: Tokyo Drift",2006),("film","Furious 7",2015),
 ("film","The Fate of the Furious",2017),("film","Hobbs & Shaw",2019),("film","F9",2021),("film","Fast X",2023)])

T["Despicable Me"] = ("Story order", [
 ("film","Minions",2015),("film","Minions: The Rise of Gru",2022),("film","Despicable Me",2010),("film","Despicable Me 2",2013),
 ("film","Despicable Me 3",2017),("film","Despicable Me 4",2024)])

T["Insidious"] = ("Story order", [
 ("film","Insidious: Chapter 3",2015),("film","Insidious: The Last Key",2018),("film","Insidious",2010),
 ("film","Insidious: Chapter 2",2013),("film","Insidious: The Red Door",2023)])

T["Saw"] = ("Story order", [
 ("film","Saw",2004),("film","Saw X",2023),("film","Saw II",2005),("film","Saw III",2006),("film","Saw IV",2007),("film","Saw V",2008),
 ("film","Saw VI",2009),("film","Saw 3D",2010),("film","Jigsaw",2017),("film","Spiral",2021)])

T["John Wick"] = ("Story order", [
 ("show","The Continental",2023),("film","John Wick",2014),("film","John Wick: Chapter 2",2017),("film","John Wick: Chapter 3 – Parabellum",2019),
 ("film","Ballerina",2025),("film","John Wick: Chapter 4",2023)])

T["Transformers"] = ("Story order of the live-action films (and Transformers One)", [
 ("film","Transformers One",2024),("film","Bumblebee",2018),("film","Transformers: Rise of the Beasts",2023),("film","Transformers",2007),
 ("film","Transformers: Revenge of the Fallen",2009),("film","Transformers: Dark of the Moon",2011),("film","Transformers: Age of Extinction",2014),
 ("film","Transformers: The Last Knight",2017)])

T["Jurassic Park"] = ("Story order", [
 ("film","Jurassic Park",1993),("film","The Lost World: Jurassic Park",1997),("film","Jurassic Park III",2001),("film","Jurassic World",2015),
 ("show","Jurassic World: Camp Cretaceous",2020),("film","Jurassic World: Fallen Kingdom",2018),("show","Jurassic World: Chaos Theory",2024),
 ("film","Jurassic World Dominion",2022),("film","Jurassic World Rebirth",2025)])

T["Shrek"] = ("Story order", [
 ("film","Puss in Boots",2011),("film","Shrek",2001),("film","Shrek 2",2004),("film","Shrek the Third",2007),("film","Shrek Forever After",2010),
 ("film","Puss in Boots: The Last Wish",2022)])

T["Monsters, Inc."] = ("Story order", [
 ("film","Monsters University",2013),("film","Monsters, Inc.",2001),("show","Monsters at Work",2021)])

T["Kingsman"] = ("Story order", [
 ("film","The King's Man",2021),("film","Kingsman: The Secret Service",2014),("film","Kingsman: The Golden Circle",2017)])

T["Underworld"] = ("Story order", [
 ("film","Underworld: Rise of the Lycans",2009),("film","Underworld",2003),("film","Underworld: Evolution",2006),
 ("film","Underworld: Awakening",2012),("film","Underworld: Blood Wars",2016)])

T["Final Destination"] = ("Story order", [
 ("film","Final Destination 5",2011),("film","Final Destination",2000),("film","Final Destination 2",2003),("film","Final Destination 3",2006),
 ("film","The Final Destination",2009),("film","Final Destination Bloodlines",2025)])

T["The Purge"] = ("Story order", [
 ("film","The First Purge",2018),("film","The Purge",2013),("film","The Purge: Anarchy",2014),("film","The Purge: Election Year",2016),
 ("film","The Forever Purge",2021)])

T["Mad Max"] = ("Story order", [
 ("film","Mad Max",1979),("film","Mad Max 2",1981),("film","Mad Max Beyond Thunderdome",1985),("film","Furiosa: A Mad Max Saga",2024),
 ("film","Mad Max: Fury Road",2015)])

T["Tron"] = ("Story order", [
 ("film","Tron",1982),("show","Tron: Uprising",2012),("film","Tron: Legacy",2010),("film","Tron: Ares",2025)])

T["Dexter"] = ("Story order", [
 ("show","Dexter: Original Sin",2024),("show","Dexter",2006),("show","Dexter: New Blood",2021),("show","Dexter: Resurrection",2025)])

T["Sex and the City"] = ("Story order", [
 ("show","The Carrie Diaries",2013),("show","Sex and the City",1998),("film","Sex and the City",2008),("film","Sex and the City 2",2010),
 ("show","And Just Like That...",2021)])

T["Yellowstone"] = ("Story order", [
 ("show","1883",2021),("show","1923",2022),("show","Yellowstone",2018)])

T["Twin Peaks"] = ("Story order", [
 ("film","Twin Peaks: Fire Walk with Me",1992),("show","Twin Peaks",1990)])

T["Stranger Things"] = ("Story order", [
 ("show","Stranger Things",2016),("show","Stranger Things: Tales From '85",2026)])

T["Dragon Ball"] = ("Story order of the TV series", [
 ("show","Dragon Ball",1986),("show","Dragon Ball Z",1989),("show","Dragon Ball Z Kai",2009),("show","Dragon Ball Daima",2024),
 ("show","Dragon Ball Super",2015),("film","Dragon Ball Super: Broly",2018),("film","Dragon Ball Super: Super Hero",2022),("show","Dragon Ball GT",1996)])

T["Gundam"] = ("Universal Century timeline (the other Gundam series are separate universes)", [
 ("show","Mobile Suit Gundam: The Origin – Advent of the Red Comet",2019),("show","Mobile Suit Gundam",1979),
 ("show","Mobile Suit Gundam: The 08th MS Team",1996),("show","Mobile Suit Gundam 0080: War in the Pocket",1989),("show","Mobile Suit Gundam Thunderbolt",2015),
 ("show","Mobile Suit Gundam 0083: Stardust Memory",1991),("show","Mobile Suit Zeta Gundam",1985),("show","Mobile Suit Gundam ZZ",1986),
 ("film","Mobile Suit Gundam: Char's Counterattack",1988),("show","Mobile Suit Gundam Unicorn",2010),("film","Mobile Suit Gundam Narrative",2018),
 ("film","Mobile Suit Gundam: Hathaway",2021),("film","Mobile Suit Gundam F91",1991),("show","Mobile Suit Victory Gundam",1993)])

T["The Legend of Zelda"] = ("Nintendo's official timeline (after Ocarina of Time it splits three ways: the Child, Adult and Downfall timelines)", [
 ("game","The Legend of Zelda: Skyward Sword",2011),("game","The Legend of Zelda: The Minish Cap",2004),("game","The Legend of Zelda: Four Swords",2002),
 ("game","The Legend of Zelda: Ocarina of Time",1998),
 ("game","The Legend of Zelda: Majora's Mask",2000),("game","The Legend of Zelda: Twilight Princess",2006),("game","The Legend of Zelda: Four Swords Adventures",2004),
 ("game","The Legend of Zelda: The Wind Waker",2002),("game","The Legend of Zelda: Phantom Hourglass",2007),("game","The Legend of Zelda: Spirit Tracks",2009),
 ("game","The Legend of Zelda: A Link to the Past",1991),("game","The Legend of Zelda: Oracle of Seasons",2001),
 ("game","The Legend of Zelda: Oracle of Ages",2001),("game","The Legend of Zelda: Link's Awakening",1993),
 ("game","The Legend of Zelda: A Link Between Worlds",2013),("game","The Legend of Zelda: Tri Force Heroes",2015),
 ("game","The Legend of Zelda",1986),("game","Zelda II: The Adventure of Link",1987),
 ("game","Hyrule Warriors: Age of Calamity",2020),("game","The Legend of Zelda: Breath of the Wild",2017),("game","The Legend of Zelda: Tears of the Kingdom",2023)])

T["Metal Gear"] = ("Story order", [
 ("game","Metal Gear Solid 3: Snake Eater",2004),("game","Metal Gear Solid Delta: Snake Eater",2025),("game","Metal Gear Solid: Portable Ops",2006),
 ("game","Metal Gear Solid: Peace Walker",2010),("game","Metal Gear Solid V: Ground Zeroes",2014),("game","Metal Gear Solid V: The Phantom Pain",2015),
 ("game","Metal Gear",1987),("game","Metal Gear 2: Solid Snake",1990),("game","Metal Gear Solid",1998),("game","Metal Gear Solid: The Twin Snakes",2004),
 ("game","Metal Gear Solid 2: Sons of Liberty",2001),("game","Metal Gear Solid 4: Guns of the Patriots",2008),("game","Metal Gear Rising: Revengeance",2013)])

T["Halo"] = ("Story order of the games", [
 ("game","Halo Wars",2009),("game","Halo: Reach",2010),("game","Halo: Combat Evolved",2001),("game","Halo 2",2004),("game","Halo 3: ODST",2009),
 ("game","Halo 3",2007),("game","Halo 4",2012),("game","Halo 5: Guardians",2015),("game","Halo Wars 2",2017),("game","Halo Infinite",2021)])

T["Resident Evil"] = ("Story order of the main games", [
 ("game","Resident Evil 0",2002),("game","Resident Evil",1996),("game","Resident Evil",2002),("game","Resident Evil 2",1998),("game","Resident Evil 2",2019),
 ("game","Resident Evil 3: Nemesis",1999),("game","Resident Evil 3",2020),("game","Resident Evil – Code: Veronica",2000),("game","Resident Evil 4",2005),
 ("game","Resident Evil 4",2023),("game","Resident Evil: Revelations",2012),("game","Resident Evil 5",2009),("game","Resident Evil: Revelations 2",2015),
 ("game","Resident Evil 6",2012),("game","Resident Evil 7: Biohazard",2017),("game","Resident Evil Village",2021),("game","Resident Evil Requiem",2026)])

T["Assassin's Creed"] = ("Historical order of the main games", [
 ("game","Assassin's Creed Odyssey",2018),("game","Assassin's Creed Origins",2017),("game","Assassin's Creed Mirage",2023),
 ("game","Assassin's Creed Valhalla",2020),("game","Assassin's Creed",2007),("game","Assassin's Creed II",2009),
 ("game","Assassin's Creed: Brotherhood",2010),("game","Assassin's Creed: Revelations",2011),("game","Assassin's Creed Shadows",2025),
 ("game","Assassin's Creed IV: Black Flag",2013),("game","Assassin's Creed Black Flag Resynced",2026),("game","Assassin's Creed Rogue",2014),
 ("game","Assassin's Creed III",2012),("game","Assassin's Creed III: Liberation",2012),("game","Assassin's Creed Unity",2014),
 ("game","Assassin's Creed Syndicate",2015)])

T["Mass Effect"] = ("Story order", [
 ("game","Mass Effect",2007),("game","Mass Effect 2",2010),("game","Mass Effect 3",2012),("game","Mass Effect: Andromeda",2017)])

T["Fallout"] = ("In-universe order", [
 ("game","Fallout 76",2018),("game","Fallout",1997),("game","Fallout 2",1998),("game","Fallout 3",2008),("game","Fallout: New Vegas",2010),
 ("game","Fallout 4",2015),("show","Fallout",2024)])

T["The Elder Scrolls"] = ("In-universe order", [
 ("game","The Elder Scrolls Online",2014),("game","The Elder Scrolls: Arena",1994),("game","The Elder Scrolls II: Daggerfall",1996),
 ("game","The Elder Scrolls III: Morrowind",2002),("game","The Elder Scrolls IV: Oblivion",2006),("game","The Elder Scrolls IV: Oblivion Remastered",2025),
 ("game","The Elder Scrolls V: Skyrim",2011)])

T["Gears of War"] = ("Story order", [
 ("game","Gears of War: E-Day",2026),("game","Gears of War: Judgment",2013),("game","Gears Tactics",2020),("game","Gears of War",2006),
 ("game","Gears of War 2",2008),("game","Gears of War 3",2011),("game","Gears of War 4",2016),("game","Gears 5",2019)])

T["Kingdom Hearts"] = ("Story order of the main games", [
 ("game","Kingdom Hearts Birth by Sleep",2010),("game","Kingdom Hearts",2002),("game","Kingdom Hearts: Chain of Memories",2004),
 ("game","Kingdom Hearts 358/2 Days",2009),("game","Kingdom Hearts II",2005),("game","Kingdom Hearts coded",2008),
 ("game","Kingdom Hearts 3D: Dream Drop Distance",2012),("game","Kingdom Hearts III",2019),("game","Kingdom Hearts: Melody of Memory",2020)])

T["Metroid"] = ("Story order", [
 ("game","Metroid",1986),("game","Metroid: Zero Mission",2004),("game","Metroid Prime",2002),("game","Metroid Prime Hunters",2006),
 ("game","Metroid Prime 2: Echoes",2004),("game","Metroid Prime 3: Corruption",2007),("game","Metroid Prime 4: Beyond",2025),
 ("game","Metroid II: Return of Samus",1991),("game","Metroid: Samus Returns",2017),("game","Super Metroid",1994),("game","Metroid: Other M",2010),
 ("game","Metroid Fusion",2002),("game","Metroid Dread",2021)])

T["God of War"] = ("Story order", [
 ("game","God of War: Ascension",2013),("game","God of War: Chains of Olympus",2008),("game","God of War",2005),("game","God of War: Ghost of Sparta",2010),
 ("game","God of War II",2007),("game","God of War III",2010),("game","God of War",2018),("game","God of War Ragnarök",2022)])

T["Devil May Cry"] = ("Story order", [
 ("game","Devil May Cry 3: Dante's Awakening",2005),("game","Devil May Cry",2001),("game","Devil May Cry 4",2008),("game","Devil May Cry 2",2003),
 ("game","Devil May Cry 5",2019)])

T["Like a Dragon"] = ("Story order", [
 ("game","Yakuza 0",2015),("game","Yakuza",2005),("game","Yakuza Kiwami",2016),("game","Yakuza 2",2006),("game","Yakuza Kiwami 2",2017),
 ("game","Yakuza 3",2009),("game","Yakuza 4",2010),("game","Yakuza 5",2012),("game","Yakuza 6: The Song of Life",2016),
 ("game","Yakuza: Like a Dragon",2020),("game","Like a Dragon Gaiden: The Man Who Erased His Name",2023),("game","Like a Dragon: Infinite Wealth",2024)])

T["Final Fantasy VII"] = ("Story order of the Compilation of Final Fantasy VII", [
 ("game","Crisis Core: Final Fantasy VII",2007),("game","Crisis Core: Final Fantasy VII Reunion",2022),("game","Final Fantasy VII",1997),
 ("game","Final Fantasy VII Remake",2020),("game","Final Fantasy VII Rebirth",2024),("film","Final Fantasy VII: Advent Children",2005),
 ("game","Dirge of Cerberus: Final Fantasy VII",2006)])

T["BioShock"] = ("Story order", [
 ("game","BioShock Infinite",2013),("game","BioShock",2007),("game","BioShock 2",2010)])

T["Half-Life"] = ("Story order (Portal happens between Half-Life and Half-Life 2)", [
 ("game","Half-Life",1998),("game","Half-Life: Opposing Force",1999),("game","Half-Life: Blue Shift",2001),("game","Portal",2007),
 ("game","Half-Life: Alyx",2020),("game","Half-Life 2",2004),("game","Half-Life 2: Episode One",2006),("game","Half-Life 2: Episode Two",2007),
 ("game","Portal 2",2011)])

T["Diablo"] = ("Story order", [
 ("game","Diablo",1996),("game","Diablo II",2000),("game","Diablo Immortal",2022),("game","Diablo III",2012),("game","Diablo IV",2023)])

T["Dead Space"] = ("Story order", [
 ("game","Dead Space: Extraction",2009),("game","Dead Space",2008),("game","Dead Space",2023),("game","Dead Space 2",2011),("game","Dead Space 3",2013)])

T["Ace Attorney"] = ("Story order", [
 ("game","The Great Ace Attorney: Adventures",2015),("game","The Great Ace Attorney 2: Resolve",2017),("game","Phoenix Wright: Ace Attorney",2001),
 ("game","Phoenix Wright: Ace Attorney − Justice for All",2002),("game","Phoenix Wright: Ace Attorney − Trials and Tribulations",2004),
 ("game","Ace Attorney Investigations: Miles Edgeworth",2009),("game","Ace Attorney Investigations 2: Prosecutor's Gambit",2011),
 ("game","Apollo Justice: Ace Attorney",2007),("game","Phoenix Wright: Ace Attorney − Dual Destinies",2013),("game","Phoenix Wright: Ace Attorney − Spirit of Justice",2016)])

T["Professor Layton"] = ("Story order", [
 ("game","Professor Layton and the Last Specter",2009),("game","Professor Layton and the Miracle Mask",2011),("game","Professor Layton and the Azran Legacy",2013),
 ("game","Professor Layton and the Curious Village",2007),("game","Professor Layton and the Diabolical Box",2007),("game","Professor Layton and the Unwound Future",2008),
 ("game","Professor Layton and the New World of Steam",2026),("game","Layton's Mystery Journey",2017)])

T["Dragon Quest"] = ("Story order of the connected games (the Erdrick trilogy and its prequel)", [
 ("game","Dragon Quest XI",2017),("game","Dragon Quest III",1988),("game","Dragon Quest III HD-2D Remake",2024),("game","Dragon Quest",1986),
 ("game","Dragon Quest II",1987),("game","Dragon Quest I & II HD-2D Remake",2025)])

T["Street Fighter"] = ("Story order", [
 ("game","Street Fighter",1987),("game","Street Fighter Alpha",1995),("game","Street Fighter Alpha 2",1996),("game","Street Fighter Alpha 3",1998),
 ("game","Street Fighter II",1991),("game","Street Fighter IV",2008),("game","Street Fighter V",2016),("game","Street Fighter III",1997),
 ("game","Street Fighter 6",2023)])

T["Borderlands"] = ("Story order", [
 ("game","Borderlands",2009),("game","Borderlands: The Pre-Sequel",2014),("game","Borderlands 2",2012),("game","Tales from the Borderlands",2014),
 ("game","Borderlands 3",2019),("game","New Tales from the Borderlands",2022),("game","Borderlands 4",2025)])

T["Prince of Persia"] = ("Story order of the Sands of Time games", [
 ("game","Prince of Persia: The Sands of Time",2003),("game","Prince of Persia: The Forgotten Sands",2010),("game","Prince of Persia: Warrior Within",2004),
 ("game","Prince of Persia: The Two Thrones",2005)])

T["Deus Ex"] = ("Story order", [
 ("game","Deus Ex: Human Revolution",2011),("game","Deus Ex: Mankind Divided",2016),("game","Deus Ex",2000),("game","Deus Ex: Invisible War",2003)])

T["Doom"] = ("Story order of the modern games", [
 ("game","Doom: The Dark Ages",2025),("game","Doom",2016),("game","Doom Eternal",2020)])

T["Red Dead"] = ("Story order", [
 ("game","Red Dead Redemption 2",2018),("game","Red Dead Redemption",2010)])

T["Nier"] = ("Story order of Drakengard and Nier", [
 ("game","Drakengard 3",2013),("game","Drakengard",2003),("game","Drakengard 2",2005),("game","Nier",2010),
 ("game","Nier Replicant ver.1.22474487139...",2021),("game","Nier: Automata",2017)])

T["Bayonetta"] = ("Story order", [
 ("game","Bayonetta Origins: Cereza and the Lost Demon",2023),("game","Bayonetta",2009),("game","Bayonetta 2",2014),("game","Bayonetta 3",2022)])
